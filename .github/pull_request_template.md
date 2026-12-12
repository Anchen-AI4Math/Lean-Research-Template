## Mathematical scope
- Statement / target declarations:
- New proof lemmas and remaining obligations:
- Changed dependencies, if any:

## Evidence (do not check unrun items)
- [ ] `python3 scripts/check.py`
- [ ] Public library build and `lake env lean ConsumerSmoke.lean`
- [ ] `lake env lean Audit.lean`
- [ ] Root replay of the namespaced Results module
- [ ] Comparator against independent Challenge
- [ ] Clean-source rebuild (state scope and environment)

Commit, toolchain, commands, exit codes, time, peak memory, log links:

## Research hygiene
- [ ] Statement has no hidden assumptions or changes
- [ ] Proof has no untrusted axioms or incomplete proof placeholders
- [ ] Certificate generators and source provenance documented
- [ ] No unapproved public release, toolchain migration, or main-branch merge

- [ ] Public API and cache/release claims are supported by actual evidence.
