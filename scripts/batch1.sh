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
# Compose build network has no DNS in nested Docker: pre-build task images
# with host networking so layer cache serves the compose build, then rerun.
if grep -q '"measured": false' /tmp/batch1-run/results.json 2>/dev/null; then
  echo "=== patching task Dockerfiles (hosts entry for apt) ==="
  rm -rf /tmp/tasks-patched && cp -r /tmp/batch1-run/tasks /tmp/tasks-patched
  for f in /tmp/tasks-patched/*/environment/Dockerfile; do
    [ -f "$f" ] || continue
    sed -i 's|apt-get update|echo "151.101.2.132 deb.debian.org" >> /etc/hosts \&\& apt-get -o Acquire::ForceIPv4=true update|g' "$f"
    grep -n "deb.debian" "$f" | head -2
  done
  echo "=== rerun with patched tasks-dir ==="
  time uv run python eval/run.py "$ENTRY" --env-file /tmp/local.env \
    --tasks wind-diaphragm-shear --trials 1 --attempts 1 \
    --tasks-dir /tmp/tasks-patched \
    --out /tmp/batch1-run2
  echo "rerun exit: $?"
  cp /tmp/batch1-run2/results.json /tmp/batch1-run/results.json 2>/dev/null || true
  cp /tmp/batch1-run2/attempt1/harbor.log /tmp/batch1-run/attempt1/harbor.log 2>/dev/null || true
fi
echo "=== build logs ==="
find ~/.cache/plebench /tmp -name build.log -mmin -30 2>/dev/null | while read -r f; do echo "--- $f"; tail -30 "$f"; done
echo "=== harbor log tail ==="
tail -60 /tmp/batch1-run/attempt1/harbor.log 2>/dev/null || echo none
echo "=== job exception files ==="
find /tmp/batch1-run -name "*.txt" -o -name "*exception*" 2>/dev/null | head -20
grep -rl "RuntimeError" /tmp/batch1-run/attempt1/jobs 2>/dev/null | head -5 | while read -r f; do echo "--- $f"; tail -40 "$f"; done
echo "=== network probe ==="
cat /etc/resolv.conf; env | grep -i proxy | sed 's/=.*/=set/'
docker run --rm alpine sh -c 'cat /etc/resolv.conf; nslookup deb.debian.org; ping -c1 -W2 8.8.8.8' || true
docker run --rm --network host alpine sh -c 'cat /etc/resolv.conf; nslookup deb.debian.org' || true
docker run --rm python:3.12-slim sh -c 'env | grep -i proxy; cat /etc/nsswitch.conf 2>/dev/null | grep hosts; ls -l /etc/hosts /etc/resolv.conf; echo "151.101.2.132 deb.debian.org" >> /etc/hosts && echo hosts-write-ok; cat /etc/hosts; getent hosts deb.debian.org; apt-get update; echo APT:$?' 2>&1 | tail -25 || true
iptables -L -n 2>/dev/null | head -20; sudo iptables -t nat -L -n 2>/dev/null | head -20
echo "=== docker run probe ==="
docker run --rm --cpus 4 --memory 17179869184 --pids-limit 4096 --ulimit fsize=8589934592 -v "$ENTRY:/mnt/src:ro,z" alpine ls /mnt/src || true
echo "=== results.json ==="
cat /tmp/batch1-run/results.json 2>/dev/null || echo "no results.json"
df -h /tmp "$ENTRY" | tail -3
