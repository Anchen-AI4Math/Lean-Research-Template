# Reusing formally proved results

## Public API
Rename AnchenResearch consistently for each new project: package/library, module path, namespace, manifest name, comparator config, Audit, ConsumerSmoke and metadata. Use unique library names; rename or remove the optional generic Solution shim/library when combining multiple projects. Challenge is independent and never imported from proof code.

```text
<Project>.lean          public API
<Project>/Results.lean public theorem declarations
<Project>/Basic.lean   supporting lemmas
<Project>/Internal/    checkers, case splits, certificates
Challenge.lean          independent statement
Audit.lean              axiom audit
ConsumerSmoke.lean      example using only the API
```

Use public imports for statement dependencies and ordinary imports for proof-only modules. Lean's module system keeps theorem proof bodies private, reducing downstream loading; source builds and independent audits still require their dependency closure.

## Caches and verification
- Normal Lake builds are incremental. CI caches project outputs by runner OS, architecture, toolchain, lockfile, configuration and commit; Lake checks traces.
- Mathlib's official `lake exe cache get` caches Mathlib, not the research project.
- Optional experimental local cross-workspace cache: Bash `LAKE_ARTIFACT_CACHE=true lake build`; PowerShell `$env:LAKE_ARTIFACT_CACHE = "true"; lake build`. Compatible workspaces may reuse outputs. Do not enable for release packing or cold replay.
- `preferReleaseBuild = true` lets Lake fetch a provider's platform-specific GitHub Release archive. Use Lake's default archive filename. Never move tags.
- A cache hit is not a fresh kernel check. `bash scripts/verify.sh --cold` in a fresh checkout rebuilds the project source and runs audit, root replay and Comparator; official Mathlib cache remains allowed. Full dependency-source replay is a distinct, more expensive task.

## Release
Fill the actual metadata and replace the example. Run `python3 scripts/check.py --release` and `bash scripts/verify.sh --cold`. When authorized, publish an immutable GitHub Release tag. The workflow cold-builds on Linux x86_64, packages with `lake pack` before Comparator may build Challenge, then uploads the archive, SHA-256 and provenance only if independent verification succeeds. It does not create a release or overwrite an asset. Verify real workflow output before claiming availability. Other platforms need their own archives or source fallback; WSL2 on compatible x86_64 Linux may use the Linux archive. Large projects may need a trusted larger runner.

## Consume a released package
Replace placeholders below with a real published provider, unique package and tag. Match the exact lean-toolchain and Mathlib/transitive commits.

```toml
[[require]]
name = "AnchenResearch"
git = "https://github.com/OWNER/RESEARCH-PROJECT.git"
rev = "v1.0.0"
```

```bash
lake --keep-toolchain update
lake exe cache get
lake build
```

Review and commit the resolved manifest. For explicit fetch, try `lake build @AnchenResearch:release` and inspect output. A normal build can fall back to source if the archive is absent/incompatible; do not mistake fallback success for a cache hit.

```lean
module
import AnchenResearch

example (n : ℕ) : n + n = 2 * n :=
  AnchenResearch.main_result n
```

Verify checksums for integrity and independently audit the exact source/statement before trusting third-party artifacts. Never substitute an axiom or statement-only Challenge for the proof.

References: [Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/), [Lean module system](https://leanprover-community.github.io/extras/module-system-quickstart.html).
