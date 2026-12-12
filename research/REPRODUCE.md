# Reproduction record

Default stack: Lean v4.36.0; Mathlib v4.36.0 at fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The lockfile records all transitive package commits from the Mathlib release manifest. Do not regenerate it silently.

Linux/WSL2: install Git, Python >=3.11, elan, and bubblewrap. From the repository root run `bash scripts/verify.sh`. The first run downloads Mathlib's official dependency cache. For a cold source replay, clone the exact commit into a new directory, install only external dependency cache and run `bash scripts/verify.sh --cold` (clears root build outputs and disables Lake cloud/shared caches; allows official Mathlib cache). Do not copy project oleans or old log files. Record host, commit, dependency lock, commands, exit codes, elapsed time and peak RSS. A clean build of the namespaced Results import closure is distinct from full dependency kernel replay. Comparator compares the independent challenge with the proof, checks allowed axioms and invokes bundled additional kernels; consult the current tool's output for exact scope.

The default CI uses a small GitHub-hosted runner; large proof developments may need manual resource-aware scheduling and separate independent verification. Keep runner and time limits explicit. Never expose a private project to a third-party runner or service without permission.

No actual Lean build has been recorded for the distributed starter bundle. Source hygiene and configuration tests are not proof certification.

For a full dependency-source rebuild, use a separately provisioned fresh environment, omit Mathlib cache retrieval and disable cloud/shared caches. This is not what the default --cold mode claims. The release workflow uses --cold --pack, packs before Comparator can build Challenge, and uploads only on successful verification. Preserve actual logs, checksum and source commit. See [REUSE.md](REUSE.md).
