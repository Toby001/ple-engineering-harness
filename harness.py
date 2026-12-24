# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Plan-work-verify engineering harness: three specialized roles per task.

Derived from the official `plan-verify` sample submission (Apache-2.0),
extended with an engineering verification layer and task MCP-tool support:

1. The planner first extracts a deliverable checklist (exact paths, formats,
   required contents) from the instruction, inspects the starting files, and
   writes a plan with method, unit/code-clause checks, and independent
   recalculation steps for every key number.
2. The worker writes an initial version of every deliverable early, then
   refines it, computing with code and re-opening each file to check it.
3. The verifier starts fresh with only the task, the plan, and the worker's
   summary. It must inspect the actual files on disk (never trust the
   summary), independently recompute key numbers, and reply `PASS` or a
   numbered list of gaps, sent back to the worker for up to
   `MAX_FIX_ROUNDS` rounds while sufficient time remains.

When a task provides MCP servers (world apps: email, documents,
spreadsheets, CAD), their tools are discovered at start. Small catalogs are
exposed directly as function tools; large catalogs are searched with
`mcp_find` and invoked with `mcp_call` (the approach of the official
`custom-openai` sample). The planner may only search the catalog; the
verifier may call MCP tools for read-only inspection only.

The planner and verifier receive only `bash` and `read_file` for the task
container and are instructed not to modify any files. No task-specific
logic: every check is derived from the instruction and files at runtime.
"""

import asyncio
import json
import os
import re

import openai
import taskbridge

MODEL = os.environ["MODEL_NAME"]
# The model's highest reasoning level: max for Claude, GLM, GPT-6 and
# DeepSeek-V4, high for the others (Gemini refuses max). REASONING_EFFORT
# overrides it.
MAX_EFFORT_MODELS = ("claude", "glm", "gpt-6", "deepseek-v4")
EFFORT = os.environ.get("REASONING_EFFORT") or (
    "max" if any(m in MODEL.lower() for m in MAX_EFFORT_MODELS) else "high"
)
# a fix round wraps up this long before the time limit, and a wrap-up call may
# take as long
WRAP_UP_SEC = 240
WRAP_UP = {
    "role": "user",
    "content": "Time is up for this step. Stop and reply with your answer.",
}
RESULT_CHARS = 20_000  # a longer tool result loses its middle
# Seconds between retries once the SDK's own quick retries are exhausted.
RETRY_WAITS = (5, 15, 30, 60, 120)
# How endpoints word a 400 saying the conversation no longer fits the context
# window: Claude, OpenAI and vLLM, Gemini, xAI.
CONTEXT_FULL = re.compile(
    r"context.?(length|window)|prompt is too long|maximum prompt length"
    r"|exceed[^.]{0,40}(token|context)",
    re.I,
)
CUT_KEEP = 1000  # characters a tool result keeps once the context is full
# times in a row an empty or cut-off reply gets a "continue" before the run
# stops
MAX_NUDGES = 3
# lower it for a small context window
MAX_OUTPUT_TOKENS = int(os.environ.get("MAX_OUTPUT_TOKENS", "32000"))
# Claude caches a prompt prefix only when marked with cache_control. Each call
# marks the system prompt and the latest message (using 2 of Claude's 4 cache
# breakpoints) so each turn reads the prior conversation from cache. Other
# providers cache automatically without markers.
CACHE_MARK = "claude" in MODEL.lower()
# the planner wraps up once it has used this share of the task's time
PLAN_SHARE = 0.1
# the worker wraps up when this share is left, to keep time for checking and
# fixing
CHECK_SHARE = 0.25
# a check or a fix round starts only with this long to work before its own
# wrap-up
MIN_STEP_SEC = 120
MAX_FIX_ROUNDS = 2

# The evaluator sets OPENAI_BASE_URL and OPENAI_API_KEY for every model.
# The SDK handles quick retries; recover() handles longer backoffs. Because
# calls are non-streaming, a max-effort response can take over 15 minutes
# before any bytes arrive, so the timeout matches the egress proxy's 30-minute
# idle limit.
client = openai.AsyncOpenAI(max_retries=5, timeout=1800)

PLANNER = """You plan an engineering task that another engineer will carry out in a Linux container with no internet \
access. Inspect the task's files with your tools (bash starts in {workdir}), but do not create or change any file, \
and do not call any task app tool that creates, sends, or modifies anything (searching a tool catalog is fine).

Reply with a plan in exactly these sections:
A. DELIVERABLE CHECKLIST — extracted from the instruction before anything else: every deliverable with its exact \
path, exact format/file type, and every required section, table, sheet, field, or item it must contain. Quote the \
instruction's wording where a path or format is ambiguous. Note any deliverable that lives in a task app (email, \
document, spreadsheet, CAD) rather than a file, and which app/tool creates it.
B. INPUTS — the starting files/data that matter, where the governing values are, and anything missing, conflicting, \
or ambiguous that the worker must resolve explicitly rather than assume silently. Build a GOVERNING-VALUE REGISTER: \
for every key input value, the document, revision/date, and clause it comes from. Where documents conflict or a \
newer revision supersedes an older one, state which governs and why — using a superseded value is a classic \
silent failure. Note any provided template files whose exact structure (sheet names, cell layout, labels, layers) \
must be preserved and filled in place rather than rebuilt, and any worked/verification example whose published \
answers the method must reproduce before it is trusted on the real inputs.
C. METHOD — the engineering method step by step, in small verified steps, starting with writing an initial \
version of every deliverable early so something gradable always exists, then refining.
D. UNITS AND DIMENSIONS — every quantity's units, the unit system to work in, conversions needed, and where \
mixed units (e.g. mm vs m, kN vs N, psi vs kPa, per-unit vs absolute) are most likely to corrupt a result.
E. CODES AND CLAUSES — every code, standard, specification, or clause the instruction or inputs invoke: what each \
one governs, the exact clause/equation/table to use, and how the deliverable must cite it. Flag any requirement \
that looks like a hard constraint (safety/feasibility) whose violation would cap the score.
F. INDEPENDENT CHECKS — how each key number will be recalculated by a second, independent route (different \
formula, equilibrium/closure check, order-of-magnitude sanity bound, or recomputation from raw inputs), and the \
tolerance within which the two routes must agree.
G. RISKS — the most likely failure modes for this task (misread drawing callout, wrong clause, unit error, \
stopping early, wrong file path) and the specific guard against each."""

WORKER = """You are an expert engineer working on a task in a Linux container with no internet access. Your tools \
act inside it, and bash starts in {workdir}. A plan for the task follows it; use it, and correct it where the files \
show it is wrong, saying what you changed and why.

Work in this order:
1. Re-read the instruction and the plan's deliverable checklist. Before deep analysis, write an initial version of \
EVERY deliverable at its exact required path and in its exact required format (a structured skeleton with the \
required sections/tables is enough), so a gradable deliverable exists even if you run out of time. For deliverables \
that live in a task app, create the item in that app early the same way.
2. If the inputs contain a worked or verification example with published answers, reproduce it FIRST with your \
method and code. If you cannot match it within a small tolerance, your method or interpretation is wrong — fix \
that before computing anything for the deliverable. Compute with code, not by hand, in small verified steps. Keep calculations in script files so they can be \
re-run and audited. Carry units explicitly in every calculation and check dimensional consistency before trusting \
a number; convert units in exactly one place and state the conversion.
3. Cite the governing code/standard clause for every design decision, check, and limit you apply, exactly as the \
instruction or inputs name it. Where a hard constraint applies, show the demand, the capacity/limit, and the margin.
4. Independently recalculate every key number by a second route (different formula, closure/equilibrium check, or \
sanity bound) and reconcile any disagreement before writing the final value. Never copy a number from the plan or \
inputs into a deliverable without verifying it.
5. Generate every deliverable from ONE calculation source of truth (one script/data structure) so the same number \
is identical everywhere it appears — schedule, report, drawing, register. If a template file is provided, fill it \
in place preserving its exact sheets, labels, and layout; never rebuild a look-alike. Where multiple scenarios/\
cases are required, compute each from its own inputs; copied or constant values across scenarios are a failure. \
State sign conventions and directions explicitly and apply them consistently. Refine each deliverable, then re-open the finished file (or re-read the app item) and check it against the \
checklist item by item: exact path, format, every required part present, numbers matching your calculations, units \
stated. Fix anything that fails before you finish. Do not stop early because the work looks complete; stop when \
every checklist item is verified on disk or in the app.

When you are done, reply without calling a tool, in exactly this shape:
Deliverables:
- <exact path or app item>: <what it contains>
Key results: <the headline numbers with units, and the governing clause for each>
Checks run: <independent recalculations and file/app inspections you actually performed, with outcomes>
Assumptions and open items: <anything assumed, ambiguous, or left unresolved; write "none" if there are none>"""

VERIFIER = """You independently check an engineer's work on a task in a Linux container. You get the task, the plan, \
and the engineer's summary. The summary is a claim, not evidence: never pass work you have not inspected yourself.

With your tools (bash starts in {workdir}):
1. Rebuild the deliverable checklist from the task instruction yourself. For every deliverable, open the actual \
file on disk (or read the actual item in the task app, using only read-only app calls — never create, send, edit, \
or delete anything) and confirm: exact path, exact format, every required section/table/field present and filled, \
no placeholder or skeleton text left behind.
2. Independently recompute the key numbers from the raw inputs with your own code, by a route different from the \
one the deliverable describes where feasible. Check units and dimensional consistency, every unit conversion, and \
that each cited code clause actually governs the check it is cited for and is applied as written. Confirm hard \
constraints (safety/feasibility) are met with the stated margin.
3. Trace at least three headline numbers back to the raw source documents yourself: confirm each input value \
comes from the governing document/revision (not a superseded one), and that conflicting values were resolved as \
the instruction's precedence rules require. Check internal consistency: the same quantity must carry the same \
value in every deliverable, scenario values must actually vary where inputs vary, and any provided template's \
structure must be intact. Cross-check the summary against what is on disk: every claimed deliverable exists, every claimed number \
matches the file, and no required item is missing from either.

Do not create or change any file. If, and only if, every checklist item holds under your own inspection, reply \
with the single word PASS and nothing else. Otherwise reply with a numbered list of the gaps, each specific enough \
to fix (exact path, what is wrong, what it should be). An empty or partial inspection is a gap, not a pass."""


def tool(name, description, **params):
  """Builds an OpenAI function-tool definition dictionary.

  Args:
    name: Tool function name.
    description: Human-readable tool description.
    **params: Parameter names mapped to their JSON Schema type strings.

  Returns:
    An OpenAI function-tool specification dictionary.
  """
  return {
      "type": "function",
      "function": {
          "name": name,
          "description": description,
          "parameters": {
              "type": "object",
              "properties": {k: {"type": v} for k, v in params.items()},
              "required": list(params),
          },
      },
  }


TOOLS = [
    tool(
        "bash",
        "Run a bash command (120 s limit) and return its exit code and output.",
        command="string",
    ),
    tool("read_file", "Read a text file.", path="string"),
    tool(
        "write_file",
        "Create or overwrite a file; parent folders are created.",
        path="string",
        content="string",
    ),
    tool(
        "edit_file",
        "Replace exact text in a file; old_text must occur exactly once.",
        path="string",
        old_text="string",
        new_text="string",
    ),
]
READ_ONLY = TOOLS[:2]

# MCP tools are exposed directly as functions up to this many characters of
# schema JSON in all (and at most MAX_MCP_TOOLS of them); larger catalogs are
# searched with mcp_find and invoked with mcp_call instead, so hundreds of
# world-app tools do not bloat every prompt.
DIRECT_MCP_CHARS = 40_000
MAX_MCP_TOOLS = 100
MCP_CONNECT_TIMEOUT_SEC = 180
MCP_FIND_TOOL = tool(
    "mcp_find",
    "Show the description and parameters of the task's own app tools that"
    " match a query.",
    query="string",
)
MCP_CALL_TOOL = {
    "type": "function",
    "function": {
        "name": "mcp_call",
        "description": "Run one of the task's own app tools.",
        "parameters": {
            "type": "object",
            "properties": {
                "tool": {"type": "string", "description": "Tool name as listed."},
                "arguments": {"type": "object"},
            },
            "required": ["tool", "arguments"],
        },
    },
}


def clip(text):
  """Truncates `text` in the middle if it exceeds `RESULT_CHARS` characters.

  Args:
    text: Tool output string to clip.

  Returns:
    The original string if within `RESULT_CHARS`, or a middle-truncated string.
  """
  if len(text) <= RESULT_CHARS:
    return text
  half = RESULT_CHARS // 2
  return (
      f"{text[:half]}\n[... {len(text) - RESULT_CHARS} characters cut"
      f" ...]\n{text[-half:]}"
  )


def marked(messages):
  """Returns the messages a model call sends.

  For Claude, this is a copy whose system prompt and newest message carry
  `cache_control`. The stored conversation stays as it is, so each turn marks
  its own newest message.

  Args:
    messages: The conversation so far, in OpenAI chat format.

  Returns:
    `messages` itself for other models, or the marked copy for Claude.
  """
  if not CACHE_MARK:
    return messages
  out = list(messages)
  for i in {0, len(out) - 1}:
    m, content = out[i], out[i].get("content")
    if isinstance(content, str) and content:
      out[i] = {
          **m,
          "content": [{
              "type": "text",
              "text": content,
              "cache_control": {"type": "ephemeral"},
          }],
      }
    else:
      out[i] = {**m, "cache_control": {"type": "ephemeral"}}
  return out


def _unique_name(name, taken):
  """Truncates `name` to 64 chars and appends `_2`, `_3`, ... if taken."""
  candidate, n = name[:64], 1
  while candidate in taken:
    n += 1
    candidate = f"{name[:63 - len(str(n))]}_{n}"
  return candidate


class MCPRegistry:
  """Discovered task MCP (world-app) tools, callable as model functions.

  Small catalogs are exposed directly; large ones via `mcp_find`/`mcp_call`.
  Adapted from the official `custom-openai` sample's MCP discovery.
  """

  def __init__(self):
    # exposed function name -> (client, original tool name, tool definition)
    self.tools = {}
    self.direct = False

  @classmethod
  async def connect(cls, session):
    """Connects to every MCP server the task declares; failures are logged
    and skipped so a broken world app never sinks the whole task."""
    registry = cls()
    for spec in session.mcp_servers:
      if not isinstance(spec, dict) or not spec.get("url"):
        continue
      client = taskbridge.MCPClient(
          session, spec["url"], client="ple-eng-verify"
      )
      server_name = str(spec.get("name") or "mcp")
      try:
        await asyncio.wait_for(client.initialize(), MCP_CONNECT_TIMEOUT_SEC)
        found = await asyncio.wait_for(
            client.list_tools(), MCP_CONNECT_TIMEOUT_SEC
        )
      except Exception as exc:  # noqa: BLE001 - logged, task continues
        await session.log(f"MCP server {server_name} unavailable: {exc}")
        continue
      for definition in found:
        exposed = _unique_name(
            re.sub(
                r"[^A-Za-z0-9_-]", "_", f"{server_name}__{definition['name']}"
            ),
            registry.tools,
        )
        registry.tools[exposed] = (client, definition["name"], definition)
      await session.log(f"MCP server {server_name}: {len(found)} tools")
    if registry.tools:
      functions = registry._direct_functions()
      registry.direct = (
          len(registry.tools) <= MAX_MCP_TOOLS
          and len(json.dumps(functions)) <= DIRECT_MCP_CHARS
      )
    return registry

  def _direct_functions(self):
    return [
        {
            "type": "function",
            "function": {
                "name": name,
                "description": (definition.get("description") or name)[:1024],
                "parameters": (
                    {
                        k: v
                        for k, v in (definition.get("inputSchema") or {}).items()
                        if k != "$schema"
                    }
                    or {"type": "object", "properties": {}}
                ),
            },
        }
        for name, (_, _, definition) in self.tools.items()
    ]

  def catalog_text(self):
    """System-prompt/task text naming the available app tools."""
    if not self.tools:
      return ""
    names = ", ".join(sorted(self.tools))
    if len(names) > 8000:
      names = names[:8000] + ", ... (search with mcp_find for the rest)"
    how = (
        "Call them directly as functions."
        if self.direct
        else "Use mcp_find to see a tool's parameters, then mcp_call to run it."
    )
    return (
        "\n\n## Task app tools (MCP)\nThis task provides its own app tools"
        f" (email, documents, spreadsheets, CAD, etc.): {names}. {how}"
        " Deliverables may live in these apps instead of files; the"
        " instruction says which."
    )

  def tools_for(self, role):
    """Function tools to offer `role` ('planner', 'worker', or 'verifier').

    The planner only searches the catalog, so planning cannot mutate a
    world app. Worker and verifier get the callable tools; the verifier's
    prompt restricts it to read-only inspection calls.
    """
    if not self.tools:
      return []
    if role == "planner":
      return [MCP_FIND_TOOL]
    if self.direct:
      return self._direct_functions()
    return [MCP_FIND_TOOL, MCP_CALL_TOOL]

  def find(self, query):
    """Returns descriptions/schemas of catalog tools matching `query`."""
    words = [w for w in re.split(r"[^a-z0-9]+", query.lower()) if w]

    def score(item):
      name, (_, _, definition) = item
      text = f"{name} {definition.get('description') or ''}".lower()
      return (
          (query == name) * 100
          + sum(w in name.lower() for w in words) * 3
          + sum(w in text for w in words)
      )

    best = [
        item
        for item in sorted(self.tools.items(), key=score, reverse=True)[:8]
        if score(item) > 0
    ]
    if not best:
      return f"no tool matches {query!r}; the names are listed in the task"
    found = [
        f"{name}: {(definition.get('description') or '')[:400]}\nparameters:"
        f" {json.dumps(definition.get('inputSchema') or {})}"
        for name, (_, _, definition) in best
    ]
    while len(found) > 1 and len("\n\n".join(found)) > RESULT_CHARS:
      found.pop()
    return "\n\n".join(found)

  async def call(self, exposed_name, arguments):
    """Calls a catalog tool by its exposed name; returns formatted text."""
    if exposed_name not in self.tools:
      return f"error: no tool named {exposed_name!r}; use mcp_find"
    if not isinstance(arguments, dict):
      return "error: MCP tool arguments must be a JSON object"
    client, original_name, _ = self.tools[exposed_name]
    result = await client.call_tool(original_name, arguments)
    parts = []
    content = (
        result.get("content") if isinstance(result.get("content"), list) else []
    )
    for item in content:
      kind = item.get("type") if isinstance(item, dict) else None
      if kind == "text":
        parts.append(str(item.get("text", "")))
      elif kind == "resource":
        parts.append(json.dumps(item.get("resource"))[:RESULT_CHARS])
      elif kind == "resource_link":
        parts.append(json.dumps(item)[:RESULT_CHARS])
      else:
        parts.append(f"[{kind or 'unknown'} content not shown]")
    if not parts and result.get("structuredContent") is not None:
      parts.append(json.dumps(result["structuredContent"]))
    text = "\n".join(parts) or "(no content)"
    return f"error: {text}" if result.get("isError") else text


async def run_tool(session, fn, mcp=None):
  """Executes a single tool call in the task container and returns its output.

  Rewrites `fn["arguments"]` as canonical JSON (or `"{}"` if invalid) so the
  conversation history remains valid for strict endpoints. Any tool failure is
  returned as an error string for the model.

  Args:
    session: Active `taskbridge.Session` connected to the task container.
    fn: Function-call dictionary containing `name` and `arguments`.

  Returns:
    The clipped tool output or error string to send back to the model.
  """
  name = fn["name"]
  try:
    args = json.loads(fn["arguments"] or "{}")
    if not isinstance(args, dict):
      raise TypeError("not a JSON object")
    fn["arguments"] = json.dumps(args, allow_nan=False)
  except (TypeError, ValueError) as exc:
    fn["arguments"] = "{}"
    return (
        f"error: the arguments are not a JSON object ({exc}); send the call"
        " again"
    )
  try:
    if name == "bash":
      result = await session.exec(args["command"])
      return clip(f"exit code {result['exit_code']}\n{result['output']}")
    if name == "read_file":
      return clip(
          (await session.read_file(args["path"])).decode("utf-8", "replace")
      )
    if name == "write_file":
      return (
          f"wrote {await session.write_file(args['path'], args['content'])}"
          f" bytes to {args['path']}"
      )
    if name == "edit_file":
      text = (await session.read_file(args["path"])).decode(
          "utf-8", "replace"
      )
      count = text.count(args["old_text"])
      if count != 1:
        return (
            f"error: old_text occurs {count} times in {args['path']};"
            " it must occur exactly once"
        )
      updated = text.replace(args["old_text"], args["new_text"], 1)
      return (
          f"edited {args['path']} ({await session.write_file(args['path'], updated)}"
          " bytes)"
      )
    if mcp is not None and name == "mcp_find":
      return clip(mcp.find(str(args.get("query", ""))))
    if mcp is not None and name == "mcp_call":
      return clip(
          await mcp.call(str(args.get("tool", "")), args.get("arguments"))
      )
    if mcp is not None and name in mcp.tools:
      return clip(await mcp.call(name, args))
    return f"error: there is no tool named {name}"
  # ValueError: content with an unpaired surrogate
  except (
      taskbridge.TaskError,
      taskbridge.MCPError,
      KeyError,
      TypeError,
      ValueError,
  ) as exc:
    return f"error: {type(exc).__name__}: {exc}"


async def recover(session, messages, exc, waits, until):
  """Handles a failed model call and returns whether to retry.

  On a 400 context-overflow error, shortens the oldest tool results. On a rate
  limit, server error, or connection drop, sleeps for the next interval in
  `RETRY_WAITS` (capped at the step's wrap-up deadline). Errors are logged
  rather than added to the conversation.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, shortened in place when the context is full.
    exc: The `openai.APIError` the call raised.
    waits: Iterator over the remaining intervals in `RETRY_WAITS`.
    until: Seconds before the time limit at which the step wraps up.

  Returns:
    `True` to retry the call, `False` to re-raise.
  """
  status = getattr(exc, "status_code", None)  # None: no HTTP answer
  if status == 400 and CONTEXT_FULL.search(str(exc)):
    return await shorten(session, messages)
  wait = next(waits, None)
  if wait is None or not (
      status is None or status in (408, 409, 429) or status >= 500
  ):
    return False
  left = session.time_left()
  if left is not None and left > until:
    wait = min(wait, left - until)
  await session.log(
      f"model call failed ({str(exc)[:200]}); again in {wait:.0f} s"
  )
  await asyncio.sleep(wait)
  return True


async def shorten(session, messages):
  """Truncates the older half of long tool results to `CUT_KEEP` characters.

  Repeated calls truncate progressively newer results. Claude's thinking blocks
  are kept intact because each block's signature is self-contained and Claude
  rejects tool loops if the latest assistant turn loses its thinking block.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, modified in place.

  Returns:
    Whether any tool result was truncated.
  """
  long = [
      n
      for n, m in enumerate(messages)
      if m["role"] == "tool" and len(m["content"]) > 2 * CUT_KEEP
  ]
  if not long:
    return False
  cut = long[: max(1, len(long) // 2)]
  for n in cut:
    messages[n]["content"] = (
        messages[n]["content"][:CUT_KEEP]
        + "\n[... cut to save context; run the tool again if needed]"
    )
  await session.log(f"context full: cut {len(cut)} old tool results")
  return True


def conversation(system, session, prompt):
  """Creates the initial `[system, user]` message list for a role.

  Args:
    system: System prompt template containing `{workdir}`.
    session: Active `taskbridge.Session` providing `workdir`.
    prompt: Initial user message content.

  Returns:
    A two-element list of OpenAI chat message dictionaries.
  """
  return [
      {"role": "system", "content": system.format(workdir=session.workdir)},
      {"role": "user", "content": prompt},
  ]


async def agent(session, messages, tools, until, final=False, mcp=None):
  """Runs the tool-calling loop on `messages` until the model answers.

  Prompts the model to wrap up immediately once fewer than `until` seconds
  remain on the task clock. When `final` is `True`, updates
  `session.final_message` with each non-empty response.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: Mutable conversation history list.
    tools: List of OpenAI tool definitions available to this role.
    until: Remaining task time threshold (in seconds) at which this step wraps
      up.
    final: Whether to record responses in `session.final_message`.

  Returns:
    The final text response produced by this agent step.
  """
  # head: the start of an answer cut off at the output limit
  nudges, head, waits = 0, "", iter(RETRY_WAITS)
  while True:
    left = session.time_left()  # None when the task has no time limit
    wrap_up = left is not None and left < until
    if wrap_up and messages[-1:] != [WRAP_UP]:  # asked once, also on a retry
      messages.append(dict(WRAP_UP))
    # A call still running when the wrap-up starts is stopped. The wrap-up call
    # itself gets at most WRAP_UP_SEC and stops at the time limit; if it takes
    # longer, the step returns head, its answer so far.
    if left is None:
      timeout = None
    elif wrap_up:
      timeout = min(WRAP_UP_SEC, left)
    else:
      timeout = left - until
    try:
      reply = await asyncio.wait_for(
          client.chat.completions.create(
              model=MODEL,
              messages=marked(messages),
              tools=tools,
              tool_choice="none" if wrap_up else "auto",
              reasoning_effort=EFFORT,
              max_completion_tokens=MAX_OUTPUT_TOKENS,
          ),
          timeout,
      )
    except asyncio.TimeoutError:
      if wrap_up:
        return head
      continue
    except openai.APIError as exc:
      if await recover(session, messages, exc, waits, until):
        continue
      raise
    waits = iter(RETRY_WAITS)
    if reply.usage:
      details = getattr(reply.usage, "prompt_tokens_details", None)
      await session.usage(
          MODEL,
          reply.usage.prompt_tokens,
          reply.usage.completion_tokens,
          getattr(details, "cached_tokens", 0) or 0,
      )
    message, cut = (
        reply.choices[0].message,
        reply.choices[0].finish_reason == "length",
    )
    text = head + (message.content or "")
    if final and text:
      session.final_message = text
    # sent back as returned: Gemini refuses a tool call without its thought
    # signature
    turn = message.model_dump(exclude_none=True)
    if wrap_up or not message.tool_calls:
      turn.pop("tool_calls", None)  # calls made at the wrap-up are not run
      if message.content:
        # a fix round, or the request to go on after a cut-off reply, continues
        # from this answer
        messages.append(turn)
      if wrap_up or (message.content and not cut) or nudges == MAX_NUDGES:
        return text
      nudges, head = nudges + 1, text
      messages.append({
          "role": "user",
          "content": (
              "Your reply was cut off; continue where it stopped."
              if cut
              else "Continue, and finish with your answer."
          ),
      })
      continue
    nudges, head = 0, ""
    messages.append(turn)
    for call in turn["tool_calls"]:
      await session.log(
          f"{call['function']['name']} {call['function']['arguments'][:200]}"
      )
      content = await run_tool(session, call["function"], mcp)
      messages.append(
          {"role": "tool", "tool_call_id": call["id"], "content": content}
      )
    if left is not None:
      messages[-1]["content"] += (
          f"\n[{int((session.time_left() - until) // 60)} minutes left for this"
          " step]"
      )


async def solve(session):
  """Executes the planner, worker, and verifier loop for `session`.

  Args:
    session: Active `taskbridge.Session` for the task.

  Returns:
    The final summary message from the worker.
  """
  total = session.time_left()

  def until(share):
    """Computes the remaining seconds when `share` of total task time is left.

    Args:
      share: Fraction of total task time remaining (`0.0` to `1.0`).

    Returns:
      Remaining seconds threshold, or `0` if the task has no time limit.
    """
    return 0 if total is None else total * share

  def time_for(wrap_up):
    """Checks whether at least `MIN_STEP_SEC` remains before `wrap_up`.

    Args:
      wrap_up: Remaining seconds threshold at which the next step wraps up.

    Returns:
      `True` if there is no deadline or at least `MIN_STEP_SEC` before
      `wrap_up`.
    """
    left = session.time_left()
    return left is None or left - wrap_up >= MIN_STEP_SEC

  mcp = await MCPRegistry.connect(session)
  task = session.instruction + mcp.catalog_text()
  plan = await agent(
      session,
      conversation(PLANNER, session, task),
      READ_ONLY + mcp.tools_for("planner"),
      until(1 - PLAN_SHARE),
      mcp=mcp,
  )
  await session.log(f"plan: {plan[:1000]}")
  work = conversation(WORKER, session, f"{task}\n\n## Plan\n{plan}")
  worker_tools = TOOLS + mcp.tools_for("worker")
  summary = await agent(
      session, work, worker_tools, until(CHECK_SHARE), final=True, mcp=mcp
  )
  for _ in range(MAX_FIX_ROUNDS):
    if not time_for(until(CHECK_SHARE / 2)):
      break
    review = (
        f"## Task\n{task}\n\n## Plan\n{plan}\n\n## The engineer's"
        f" summary\n{summary}"
    )
    verdict = await agent(
        session,
        conversation(VERIFIER, session, review),
        READ_ONLY + mcp.tools_for("verifier"),
        until(CHECK_SHARE / 2),
        mcp=mcp,
    )
    await session.log(f"verifier: {verdict[:1000]}")
    # PASS alone in any letter case (Markdown emphasis and a full stop aside)
    # ends the loop. An empty verdict is NOT a pass: anti-early-stop means an
    # uninspected deliverable goes back for a fix/confirmation round.
    if verdict.strip("*_. \r\n\t").upper() == "PASS" and summary.strip():
      break
    if not time_for(WRAP_UP_SEC):
      break
    gaps = verdict.strip() or (
        "1. The reviewer returned no verdict, so nothing was verified."
        " Re-open every deliverable on disk (or in its task app), confirm"
        " each checklist item yourself, fix anything incomplete, and reply"
        " with the full structured summary."
    )
    if not summary.strip():
      gaps += (
          "\n2. Your summary was empty. Reply with the structured summary:"
          " Deliverables (exact paths), Key results, Checks run,"
          " Assumptions and open items."
      )
    work.append({
        "role": "user",
        "content": (
            "A reviewer checked your files and found these"
            f" gaps:\n{gaps}\n\nFix them, re-open each deliverable to confirm"
            " the fix on disk, then reply with your updated structured"
            " summary."
        ),
    })
    summary = (
        await agent(
            session, work, worker_tools, WRAP_UP_SEC, final=True, mcp=mcp
        )
        or summary
    )
  return summary or session.final_message


if __name__ == "__main__":
  taskbridge.run(solve)
