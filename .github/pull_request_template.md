## Mathematical scope
- Statement / target declarations:
- New proof lemmas and remaining obligations:
- Changed dependencies, if any:

## Evidence (do not check unrun items)
- [ ] `python3 scripts/check.py`
- [ ] `lake build Solution`
- [ ] `lake env lean Audit.lean`
- [ ] `lake env leanchecker Solution` (root replay)
- [ ] Comparator against independent Challenge
- [ ] Clean-source rebuild (state scope and environment)

Commit, toolchain, commands, exit codes, time, peak memory, log links:

## Research hygiene
- [ ] Statement has no hidden assumptions or changes
- [ ] Proof has no untrusted axioms or incomplete proof placeholders
- [ ] Certificate generators and source provenance documented
- [ ] No unapproved public release, toolchain migration, or main-branch merge
