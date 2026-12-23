#!/usr/bin/env bash
# Auto-run on codespace start (SSH tunnel from Muse VM is blocked).
# Smoke first; if secrets present, Batch 1. Logs + artifacts pushed to branch.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
if ! docker info >/dev/null 2>&1; then
  # cgroup v2 nesting (moby hack/dind): move procs to /init, enable controllers
  sudo bash -c '
    if [ -f /sys/fs/cgroup/cgroup.controllers ]; then
      mkdir -p /sys/fs/cgroup/init
      xargs -rn1 < /sys/fs/cgroup/cgroup.procs > /sys/fs/cgroup/init/cgroup.procs || true
      sed -e "s/ / +/g" -e "s/^/+/" < /sys/fs/cgroup/cgroup.controllers \
        > /sys/fs/cgroup/cgroup.subtree_control || true
    fi
    mount --make-rshared / || true
  '
  sudo dockerd --storage-driver=fuse-overlayfs --data-root=/tmp/docker-data --exec-opt native.cgroupdriver=cgroupfs --dns 8.8.8.8 --dns 1.1.1.1 --dns-search . --dns-opt ndots:0 --dns-opt timeout:5 --dns-opt attempts:2 --seccomp-profile unconfined > /tmp/dockerd.log 2>&1 &
  for i in $(seq 1 30); do sudo docker info >/dev/null 2>&1 && break; sleep 2; done
  sudo chmod 666 /var/run/docker.sock || true
fi
{
  echo "job run: $(date -u +%FT%TZ) host=$(hostname) user=$(whoami)"
  bash scripts/codespaces-smoke.sh
  echo "smoke exit: $?"
} > smoke-log.txt 2>&1
if [ -n "${GEMINI_API_KEY:-}" ] && [ -n "${HF_TOKEN:-}" ]; then
  bash scripts/batch1.sh > batch1-log.txt 2>&1
  echo "batch1 exit: $?" >> batch1-log.txt
else
  echo "secrets absent, batch1 skipped $(date -u +%FT%TZ)" > batch1-log.txt
fi
git config user.name "Muse (codespace job)"
git config user.email "Toby001@users.noreply.github.com"
git add smoke-log.txt batch1-log.txt artifacts 2>/dev/null || git add smoke-log.txt batch1-log.txt
if git diff --cached --quiet; then
  echo "nothing to push"
else
  git commit -m "Codespace job log $(date -u +%FT%TZ)" && git push origin HEAD:codespaces-smoke
fi
