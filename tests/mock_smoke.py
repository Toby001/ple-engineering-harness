"""Offline smoke test: fake model + fake session, no credentials/Docker.

Run: python3 tests/mock_smoke.py
Stubs `openai` and `taskbridge` before importing `harness`, then drives
planner -> worker (write_file) -> verifier (read_file, PASS) and checks the
MCP registry's find/call/tool exposure with a fake MCP client.
"""

import asyncio
import json
import os
import sys
import types

os.environ.setdefault("MODEL_NAME", "claude-opus-5-5")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


class APIError(Exception):
  status_code = None


openai_stub = types.ModuleType("openai")
openai_stub.APIError = APIError
openai_stub.AsyncOpenAI = lambda **kw: None
sys.modules["openai"] = openai_stub


class TaskError(Exception):
  pass


class MCPError(RuntimeError):
  pass


taskbridge_stub = types.ModuleType("taskbridge")
taskbridge_stub.TaskError = TaskError
taskbridge_stub.MCPError = MCPError
taskbridge_stub.MCPClient = object
taskbridge_stub.run = lambda handler: None
sys.modules["taskbridge"] = taskbridge_stub

import harness  # noqa: E402


class FakeMessage:
  def __init__(self, content=None, tool_calls=None):
    self.content = content
    self.tool_calls = tool_calls

  def model_dump(self, exclude_none=True):
    out = {"role": "assistant", "content": self.content}
    if self.tool_calls:
      out["tool_calls"] = self.tool_calls
    return out


def reply(content=None, tool_calls=None):
  usage = types.SimpleNamespace(
      prompt_tokens=10,
      completion_tokens=5,
      prompt_tokens_details=types.SimpleNamespace(cached_tokens=0),
  )
  choice = types.SimpleNamespace(
      message=FakeMessage(content, tool_calls), finish_reason="stop"
  )
  return types.SimpleNamespace(choices=[choice], usage=usage)


def tool_call(name, args, call_id="1"):
  return [{
      "id": call_id,
      "type": "function",
      "function": {"name": name, "arguments": json.dumps(args)},
  }]


class FakeCompletions:
  def __init__(self, script):
    self.script = list(script)
    self.calls = []

  async def create(self, **kwargs):
    self.calls.append(kwargs)
    assert self.script, "model called more times than scripted"
    return self.script.pop(0)


class FakeSession:
  def __init__(self):
    self.instruction = "Write /app/out.md with the answer 42 kN."
    self.workdir = "/app"
    self.mcp_servers = []
    self.final_message = ""
    self.files = {}
    self.logs = []

  def time_left(self):
    return 21600.0

  async def exec(self, command, timeout_sec=120):
    return {"exit_code": 0, "output": "ok"}

  async def read_file(self, path):
    if path not in self.files:
      raise TaskError(f"no such file {path}")
    return self.files[path].encode()

  async def write_file(self, path, content):
    self.files[path] = content
    return len(content.encode())

  async def log(self, text):
    self.logs.append(text)

  async def usage(self, *args):
    pass


async def main():
  session = FakeSession()
  script = [
      reply("A. DELIVERABLE CHECKLIST\n- /app/out.md ..."),  # planner
      reply(tool_calls=tool_call(
          "write_file",
          {"path": "/app/out.md", "content": "Capacity: 42 kN\n"},
      )),  # worker writes early
      reply(
          "Deliverables:\n- /app/out.md: capacity memo\n"
          "Key results: 42 kN\nChecks run: reopened file\n"
          "Assumptions and open items: none"
      ),  # worker summary
      reply(tool_calls=tool_call(
          "read_file", {"path": "/app/out.md"}
      )),  # verifier inspects disk
      reply("PASS"),  # verifier verdict
  ]
  fake = types.SimpleNamespace(
      chat=types.SimpleNamespace(completions=FakeCompletions(script))
  )
  harness.client = fake

  summary = await harness.solve(session)
  assert session.files["/app/out.md"] == "Capacity: 42 kN\n", session.files
  assert "Deliverables:" in summary, summary
  assert not fake.chat.completions.script, "unused scripted replies"
  # Claude cache marks were applied to the system prompt.
  first = fake.chat.completions.calls[0]["messages"][0]["content"]
  assert isinstance(first, list) and first[0]["cache_control"], first
  print("solve loop: planner/worker/verifier PASS, file written, cache marked")

  # edit_file exact-once semantics.
  out = await harness.run_tool(session, {
      "name": "edit_file",
      "arguments": json.dumps({
          "path": "/app/out.md",
          "old_text": "42 kN",
          "new_text": "43 kN",
      }),
  })
  assert "edited" in out and "43 kN" in session.files["/app/out.md"], out
  out = await harness.run_tool(session, {
      "name": "edit_file",
      "arguments": json.dumps({
          "path": "/app/out.md",
          "old_text": "missing",
          "new_text": "x",
      }),
  })
  assert out.startswith("error:"), out
  print("edit_file: exact-once replace + error on missing text")

  # MCP registry with a fake client: find, call, per-role exposure.
  class FakeMCPClient:
    async def call_tool(self, name, arguments):
      assert name == "send_email"
      return {"content": [{"type": "text", "text": f"sent {arguments}"}]}

  registry = harness.MCPRegistry()
  registry.tools["apps__send_email"] = (
      FakeMCPClient(),
      "send_email",
      {
          "name": "send_email",
          "description": "Send an email",
          "inputSchema": {"type": "object", "properties": {}},
      },
  )
  registry.direct = True
  assert "apps__send_email" in registry.find("email")
  assert "sent" in await registry.call("apps__send_email", {"to": "a@b.c"})
  planner_tools = [t["function"]["name"] for t in registry.tools_for("planner")]
  worker_tools = [t["function"]["name"] for t in registry.tools_for("worker")]
  assert planner_tools == ["mcp_find"], planner_tools  # planner cannot mutate
  assert worker_tools == ["apps__send_email"], worker_tools
  assert "apps__send_email" in registry.catalog_text()
  print("mcp registry: find/call OK, planner search-only, worker direct")

  # Empty verifier verdict must not be treated as PASS (anti-early-stop):
  # scripted verifier returns "" then worker confirms, verifier PASSes.
  session2 = FakeSession()
  script2 = [
      reply("plan"),
      reply("Deliverables:\n- /app/out.md: x"),
      reply(""), reply(""), reply(""), reply(""),  # verifier: no verdict
      # (initial reply plus MAX_NUDGES continuations, all empty)
      reply("Deliverables:\n- /app/out.md: confirmed on disk"),
      reply("PASS"),
  ]
  harness.client = types.SimpleNamespace(
      chat=types.SimpleNamespace(completions=FakeCompletions(script2))
  )
  summary2 = await harness.solve(session2)
  assert "confirmed on disk" in summary2, summary2
  print("anti-early-stop: empty verdict triggered a confirmation round")

  print("ALL MOCK SMOKE TESTS PASSED")


if __name__ == "__main__":
  asyncio.run(main())
