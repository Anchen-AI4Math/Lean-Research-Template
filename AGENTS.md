# Anchen-AI4Math research agent protocol

## Objective
Prove the exact mathematical claim with a reproducible Lean proof. The checked-in example is not a research result. Begin by reading Challenge.lean, research/BOARD.md and research/PROVENANCE.md. Clarify the statement before proof search. Do not weaken it or add assumptions silently.

## Trust boundary
- Challenge.lean is the independent statement; import only canonical Mathlib. Its intentional statement placeholders are isolated. The namespaced Results module and Solution compatibility shim MUST NOT import Challenge.lean, directly or indirectly. Keep names and types identical; use Comparator to enforce matching.
- Lean proofs may rely only on the three permitted axioms listed in comparator.json. Never use sorry/admit/native_decide or additional axioms in the solution's transitive dependency closure. The static source guard is just a heuristic; Comparator and actual kernel checks decide.
- External Python, SAT, LP, SMT, search and code generators are for discovery. Store exact certificates and prove checker soundness and exhaustive coverage in Lean. A solver verdict, numerical tolerance or generator hash is not a proof.
- Use module headers, explicit imports and small lemmas. Aim for <=2,000 lines per file; never exceed 10,000. Challenge <=1,000 lines. Split generated certificates by stable IDs.
- Pin toolchain, Mathlib and all dependencies. New projects should recheck the latest mutually compatible stable releases and target platform requirements, but do not change an ongoing project's toolchain without authorization. Test upgrades in a separate branch with fresh outputs.

## Workflow and parallelism
- Create a focused branch from a recorded base; use git worktrees for parallel agents. Avoid overlapping paths. Maintain the DAG, dependencies and owner in research/BOARD.md. Commit and push validated changes; integrate via PR. Do not merge main, change visibility, submit to a registry or publish without explicit authorization.
- Explore mathematical reductions first; prefer reusable lemmas to unstructured enumeration. For expensive proofs record case counts, certificate sizes and observed resources. Bound parallel jobs by measured peak RAM and available CPU; timeouts are not proof failures.
- Keep local build artifacts out of Git. For a cold replay use a fresh checkout, pinned dependency cache, no project oleans. Resume checkpoints only if source/closure hashes, toolchain and artifact provenance agree; rerun ambiguous caches. Root leanchecker is not the same as a full closure replay.
- Run bash scripts/verify.sh for the public library build, API smoke test, axiom audit, root replay and Comparator. For independent reproduction run bash scripts/verify.sh --cold on a fresh checkout. For large projects add a resource-aware scheduler and record precise scope. Never state a check passed if it was not run or exited nonzero.
- Update Audit.lean, comparator.json and formalization.yaml together with theorem changes. Independently compare the expanded claim against original literature/platform statement. Check #print axioms for every main result; judge the closure with Comparator.
- Status labels: OPEN (not solved), CONDITIONAL (hypotheses remain), COMPUTED (external search only), KERNEL (Lean accepted under specified environment), REPLAY (clean-source build and audit passed), INDEPENDENT (independent verification ran), ATTESTED (actual accepted external attestation), BLOCKED (documented obstacle). Never conflate these.
- Report command, exit code, elapsed time, RAM where measured, commit, verified scope and next task. Document the model/tools, sources, attribution and human decisions; no fabricated citations or endorsement.

## Release
Freeze a verified commit. Run the release metadata gate, clean replay and independent verification. Check current Palomar and Leaps in Bounds rules; external attestation can avoid arbitrary direct submission size limits. Never claim registration or platform verification before acceptance. Keep DOI, citation, license and author metadata truthful. Preserve the known-good version even if a migration or certificate compression is needed.

## Public API and cache policy
- Give each new repository a unique Lake package/library/root module and namespace. Define stable public theorems in <Package>.Results and re-export them from <Package>.lean. Privately import supporting lemmas, proof search and certificates unless needed in the public statement. Never import Challenge in the proof or public API.
- Pin the upstream source tag/commit and the exact compatible Lean/Mathlib/transitive dependencies. Do not move release tags or silently resolve conflicts. Review imported theorem statements and their transitive axioms.
- Incremental CI caches and downloaded binaries improve speed but are not independent proof evidence. Lake's experimental shared local artifact cache is opt-in with LAKE_ARTIFACT_CACHE=true. Disable it for cold and release builds.
- Only a human-authorized published GitHub Release triggers automatic archive upload. The default release job uses Linux x86_64, no restored project artifacts, packs before Comparator can build Challenge, and uploads only after independent checks succeed. Never overwrite assets, claim a cache hit without evidence, or publish without authorization.
- Preserve the private proof artifacts for later audits, not just public oleans. Large projects may require a suitably provisioned trusted runner; record actual resource constraints.

## Toolchain updates
- Scheduled migration is restricted to Anchen-AI4Math/Lean-Research-Template. Stable matching official Lean and Mathlib releases only; no RC/nightly, downgrades, floating tags or proof-source edits.
- The updater proposes a PR only after a clean project-source verification with all official Mathlib transitive pins checked. It never merges, overwrites branches, edits existing research repositories or changes published releases. If verification fails, keep the old toolchain and inspect the real Actions log. For non-template projects, migrations remain explicitly authorized, resource-aware work.
