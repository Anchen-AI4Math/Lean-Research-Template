#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# The configuration below follows PalomarTemplate's use of toolchain-bundled kernels.
# Do not add external_kernels to the checked-in submission configuration.
for cmd in bwrap lake lean python3; do command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }; done
prefix=$(lean --print-prefix)
for tool in leanexport leanchecker nanoda_bin con-ron; do
  test -x "$prefix/bin/$tool" || { echo "Missing toolchain executable $tool" >&2; exit 1; }
done
config=$(mktemp)
trap 'rm -f "$config"' EXIT
python3 - "$config" "$prefix" <<'PYCODE'
import json, pathlib, sys
cfg=json.loads(pathlib.Path('comparator.json').read_text())
if 'external_kernels' in cfg:
    raise SystemExit('external_kernels is not a submitter field')
cfg.pop('enable_nanoda',None)
cfg['external_kernels']={'nanoda':[sys.argv[2]+'/bin/nanoda_bin'],'con-ron':[sys.argv[2]+'/bin/con-ron']}
pathlib.Path(sys.argv[1]).write_text(json.dumps(cfg,indent=2)+'\n')
PYCODE
# Requires external Mathlib cache/network on first use. No trusted verdict from a solver.
lake exe cache get
lake comparator --config "$config"
