#!/usr/bin/env bash
# Usage: run-batch.sh <label> <task1,task2,...>
set -u
LABEL="${1:?label}"; TASKS="${2:?tasks}"
cd "$(dirname "$0")/.."; ENTRY="$PWD"
export PATH="$HOME/.local/bin:$PATH"
echo "$LABEL start: $(date -u +%FT%TZ) tasks=$TASKS"
for v in GEMINI_API_KEY HF_TOKEN; do
  if [ -z "${!v:-}" ]; then echo "MISSING SECRET: $v"; exit 2; fi
  echo "secret present: $v"
done
[ -d /tmp/ple-kit ] || git clone --depth 1 https://github.com/google-research/ple.git /tmp/ple-kit || exit 1
uv tool install harbor==0.20.0 --with websockets >/dev/null 2>&1
printf 'GEMINI_API_KEY=%s\nHF_TOKEN=%s\n' "$GEMINI_API_KEY" "$HF_TOKEN" > /tmp/local.env
chmod 600 /tmp/local.env
cd /tmp/ple-kit
time uv run python eval/run.py "$ENTRY" --env-file /tmp/local.env \
  --tasks "$TASKS" --trials 1 --attempts 1 --out "/tmp/$LABEL-run"
echo "eval exit: $?"
echo "=== results.json ==="
cat "/tmp/$LABEL-run/results.json" 2>/dev/null || echo "no results.json"
df -h / | tail -1
