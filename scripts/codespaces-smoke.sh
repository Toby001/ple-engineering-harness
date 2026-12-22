#!/usr/bin/env bash
# Codespaces venue smoke test for the PLE dev run.
# Proves: machine size, Docker daemon, bind mounts, kit clone, Harbor install.
# Does not need any API key or Hugging Face access.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"

echo "=== specs ==="
nproc
free -h
df -h . /tmp

echo "=== docker daemon ==="
docker version --format 'client {{.Client.Version}} server {{.Server.Version}}' || {
  echo "FAIL: docker daemon not reachable"; exit 1; }

echo "=== bind mount write from container ==="
mkdir -p /tmp/ple-bind-test
docker run --rm -v /tmp/ple-bind-test:/mnt alpine sh -c 'echo bind-ok > /mnt/probe.txt' \
  && cat /tmp/ple-bind-test/probe.txt \
  || { echo "FAIL: bind mount"; exit 1; }

echo "=== container resources ==="
docker run --rm alpine sh -c 'nproc; grep MemTotal /proc/meminfo'

echo "=== kit clone + harbor ==="
if [ ! -d /tmp/ple-kit ]; then
  git clone --depth 1 https://github.com/google-research/ple.git /tmp/ple-kit || exit 1
fi
uv tool install harbor==0.20.0 --with websockets || exit 1
harbor --version || true

echo "=== kit validate (no docker needed) ==="
cd /tmp/ple-kit && uv run python -m kit validate "$OLDPWD" || true

echo "=== disk audit ==="
df -h .
sudo du -sh /var/lib/docker /usr/local/lib /usr/lib /opt /home/* /workspaces/* 2>/dev/null | sort -h
docker system df || true

echo "SMOKE DONE: docker, bind mounts and harbor work in this codespace."
echo "Next stage needs HF_TOKEN + GEMINI_API_KEY in an env file outside the repo."
