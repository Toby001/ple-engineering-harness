#!/usr/bin/env bash
# Auto-run on codespace start (SSH tunnel from Muse VM is blocked).
# Runs the smoke test, commits the log to this branch, pushes.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
LOG="smoke-log.txt"
if ! docker info >/dev/null 2>&1; then
  sudo dockerd --storage-driver=fuse-overlayfs --data-root=/tmp/docker-data > /tmp/dockerd.log 2>&1 &
  for i in $(seq 1 30); do sudo docker info >/dev/null 2>&1 && break; sleep 2; done
  sudo chmod 666 /var/run/docker.sock || true
fi
{
  echo "job run: $(date -u +%FT%TZ) host=$(hostname) user=$(whoami)"
  bash scripts/codespaces-smoke.sh
  echo "smoke exit: $?"
} > "$LOG" 2>&1
git config user.name "Muse (codespace job)"
git config user.email "Toby001@users.noreply.github.com"
git add "$LOG"
if git diff --cached --quiet; then
  echo "log unchanged, nothing to push"
else
  git commit -m "Codespace smoke log $(date -u +%FT%TZ)" && git push origin HEAD:codespaces-smoke
fi
