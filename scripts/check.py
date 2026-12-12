#!/usr/bin/env python3
"""Fast source/lockfile hygiene check. NOT a proof checker."""
import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {"propext", "Quot.sound", "Classical.choice"}
SKIP = {".git", ".lake", ".cache", "logs", "artifacts", ".venv"}


def lean_code(text):
    # Remove nested block comments, line comments and ordinary quoted strings.
    # This lexical heuristic is intentionally NOT a trusted proof audit.
    out = []
    i = 0
    depth = 0
    string = False
    while i < len(text):
        if depth:
            if text.startswith('/-', i):
                depth += 1; i += 2
            elif text.startswith('-/', i):
                depth -= 1; i += 2
            else:
                out.append('\n' if text[i] == '\n' else ' '); i += 1
        elif string:
            if text[i] == '\\' and i + 1 < len(text):
                i += 2
            elif text[i] == '"':
                string = False; i += 1
            else:
                out.append('\n' if text[i] == '\n' else ' '); i += 1
        elif text.startswith('/-', i):
            out.append(' '); depth = 1; i += 2
        elif text.startswith('--', i):
            end = text.find('\n', i)
            i = len(text) if end < 0 else end
        elif text[i] == '"':
            out.append(' '); string = True; i += 1
        else:
            out.append(text[i]); i += 1
    return ''.join(out)


def check(release=False):
    errors = []
    warnings = []
    cfg = json.loads((ROOT/'comparator.json').read_text(encoding='utf-8'))
    lake = tomllib.loads((ROOT/'lakefile.toml').read_text(encoding='utf-8'))
    manifest = json.loads((ROOT/'lake-manifest.json').read_text(encoding='utf-8'))
    toolchain = (ROOT/'lean-toolchain').read_text().strip()
    if not re.fullmatch(r'leanprover/lean4:v\d+\.\d+\.\d+', toolchain):
        errors.append('Use a pinned stable Lean release (not a floating version or RC).')
    if lake['name'] != manifest['name']:
        errors.append('Lake package name differs from lockfile.')
    req = next((x for x in lake.get('require', []) if x['name']=='mathlib'), {})
    lock = next((x for x in manifest['packages'] if x['name']=='mathlib'), {})
    if not req.get('rev') or req['rev'] != lock.get('rev'):
        errors.append('Pin Mathlib to the same exact commit in Lake and the lockfile.')
    for pkg in manifest['packages']:
        if not re.fullmatch(r'[0-9a-f]{40}', pkg.get('rev','')):
            errors.append('Unpinned manifest package: '+pkg['name'])
    if set(cfg.get('permitted_axioms', [])) != ALLOWED:
        errors.append('Unexpected Comparator axiom allowlist.')
    if 'external_kernels' in cfg or not cfg.get('theorem_names') or cfg.get('definition_names') != []:
        errors.append('Invalid template Comparator scope; use explicit theorems and no definition holes.')
    expected_solution = lake['name'] + '.Results'
    if cfg.get('challenge_module') != 'Challenge' or cfg.get('solution_module') != expected_solution:
        errors.append('Comparator must use Challenge and the namespaced Results module.')
    solution_path = ROOT / (expected_solution.replace('.', '/') + '.lean')
    if not solution_path.is_file():
        errors.append('Missing namespaced Results source.')
    if lake.get('preferReleaseBuild') is not True:
        errors.append('Enable Lake release builds for downstream reuse.')
    if lake.get('enableArtifactCache') is True:
        errors.append('Keep experimental artifact caching opt-in; release packing needs materialized files.')
    for path in sorted(ROOT.rglob('*.lean')):
        rel = path.relative_to(ROOT)
        if any(x in SKIP for x in rel.parts):
            continue
        if path.is_symlink():
            errors.append(f'{rel}: symlink not permitted')
            continue
        src = path.read_text(encoding='utf-8')
        lines = len(src.splitlines())
        if lines > 10000 or (rel.as_posix()=='Challenge.lean' and lines > 1000):
            errors.append(f'{rel}: too many physical lines ({lines})')
        elif lines > 2000:
            warnings.append(f'{rel}: {lines} lines; consider splitting')
        code = lean_code(src)
        if path.name!='lakefile.lean' and not re.match(r'\s*module\b',code):
            errors.append(f'{rel}: missing module header')
        pattern = r'\b(admit|native_decide|axiom|sorryAx)\b' if rel.as_posix()=='Challenge.lean' else r'\b(sorry|admit|native_decide|axiom|sorryAx)\b'
        for token in sorted(set(re.findall(pattern,code))):
            errors.append(f'{rel}: suspicious token {token}')
        for name in re.findall(r'^\s*(?:public\s+)?import\s+([^\n]+)', code, flags=re.M):
            imports=[m for m in name.split() if m != 'all']
            if rel.as_posix()=='Challenge.lean' and any(not (m=='Mathlib' or m.startswith('Mathlib.')) for m in imports):
                errors.append(f'{rel}: non-Mathlib import {name}')
            if rel.as_posix()!='Challenge.lean' and any(m == 'Challenge' or m.startswith('Challenge.') for m in imports):
                errors.append(f'{rel}: imports statement-only Challenge')
    for theorem in cfg.get('theorem_names', []):
        if theorem not in (ROOT/'Challenge.lean').read_text(encoding='utf-8') or not solution_path.is_file() or theorem not in solution_path.read_text(encoding='utf-8'):
            warnings.append(f'{theorem}: declaration not textually found in both files; Comparator must decide')
    if release:
        metadata=(ROOT/'formalization.yaml').read_text(encoding='utf-8')
        if 'TEMPLATE:' in metadata:
            errors.append('Unfilled formalization.yaml metadata.')
        if 'AnchenResearch.main_result' in cfg.get('theorem_names', []):
            errors.append('Replace the template example theorem before publishing a research result.')
    for w in warnings: print('WARN:',w)
    for e in errors: print('ERROR:',e,file=sys.stderr)
    print(f'Source hygiene: {len(errors)} error(s), {len(warnings)} warning(s). Not kernel verification.')
    return int(bool(errors))

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release',action='store_true',help='reject unfilled research metadata/example')
    raise SystemExit(check(parser.parse_args().release))
