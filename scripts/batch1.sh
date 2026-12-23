#!/usr/bin/env bash
# Batch 1: one checks task on single Flash-Lite, measure calls/tokens/time.
set -u
cd "$(dirname "$0")/.."
ENTRY="$PWD"
export PATH="$HOME/.local/bin:$PATH"
echo "batch1 start: $(date -u +%FT%TZ)"
for v in GEMINI_API_KEY HF_TOKEN; do
  if [ -z "${!v:-}" ]; then echo "MISSING SECRET: $v"; exit 2; fi
  echo "secret present: $v"
done
if [ ! -d /tmp/ple-kit ]; then
  git clone --depth 1 https://github.com/google-research/ple.git /tmp/ple-kit || exit 1
fi
uv tool install harbor==0.20.0 --with websockets >/dev/null 2>&1
printf 'GEMINI_API_KEY=%s\nHF_TOKEN=%s\n' "$GEMINI_API_KEY" "$HF_TOKEN" > /tmp/local.env
chmod 600 /tmp/local.env
cd /tmp/ple-kit
time uv run python eval/run.py "$ENTRY" --env-file /tmp/local.env \
  --tasks wind-diaphragm-shear --trials 1 --attempts 1 \
  --out /tmp/batch1-run
echo "eval exit: $?"
echo "=== results.json ==="
cat /tmp/batch1-run/results.json 2>/dev/null || echo "no results.json"
df -h /tmp "$ENTRY" | tail -3
