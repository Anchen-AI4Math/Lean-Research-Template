#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cold=0
pack=0
for arg in "$@"; do
  case "$arg" in
    --cold) cold=1 ;;
    --pack) pack=1 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done
if (( pack && ! cold )); then echo '--pack requires --cold' >&2; exit 2; fi
mkdir -p logs
log="logs/verify-$(date -u +%Y%m%dT%H%M%SZ).log"
exec > >(tee "$log") 2>&1
trap 'rc=$?; echo "Verification exit code: $rc"; exit "$rc"' EXIT
printf 'Commit: '; git rev-parse HEAD
lean --version
python3 scripts/check.py
if (( pack )); then python3 scripts/check.py --release; fi
if (( cold )); then
  export LAKE_NO_CACHE=1 LAKE_ARTIFACT_CACHE=false LAKE_CACHE_DIR=
  rm -rf .lake/build
fi
# Official Mathlib dependency cache is permitted; this is a project-source cold replay.
lake exe cache get
package=$(python3 -c 'import tomllib; print(tomllib.load(open("lakefile.toml","rb"))["name"])')
solution=$(python3 -c 'import json; print(json.load(open("comparator.json"))["solution_module"])')
lake build "$package"
lake env lean ConsumerSmoke.lean
lake env lean Audit.lean
lake env leanchecker "$solution"
if (( pack )); then
  # Pack before Comparator can build the statement-only Challenge.
  if [[ -n "$(find .lake/build -type f -name 'Challenge.*' -print -quit)" ]]; then
    echo 'Refusing to pack statement-only Challenge artifacts.' >&2; exit 1
  fi
  lake pack
fi
bash scripts/verify-comparator.sh
echo 'Public API, build, root replay and Comparator commands exited successfully.'
if (( cold )); then
  echo 'Project-source cold replay completed; official Mathlib dependency cache may have been used.'
else
  echo 'Incremental replay; use --cold on a fresh checkout for independent source reproduction.'
fi
