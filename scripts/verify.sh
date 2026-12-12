#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p logs
log="logs/verify-$(date -u +%Y%m%dT%H%M%SZ).log"
exec > >(tee "$log") 2>&1
trap 'rc=$?; echo "Verification exit code: $rc"; exit "$rc"' EXIT
printf 'Commit: '; git rev-parse HEAD || true
lean --version
python3 scripts/check.py
lake exe cache get
lake build Solution
lake env lean Audit.lean
lake env leanchecker Solution
bash scripts/verify-comparator.sh
# Final root replay is not by itself a replay of the entire dependency closure.
echo 'Build, root replay and Comparator commands exited successfully.'
echo 'For a cold reproduction, repeat on a fresh checkout without project build artifacts.'
