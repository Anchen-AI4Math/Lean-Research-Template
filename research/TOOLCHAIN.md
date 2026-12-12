# Stable toolchain maintenance

The scheduled workflow is enabled only for Anchen-AI4Math/Lean-Research-Template on its default branch. Research repositories created from the template do not auto-upgrade and retain their pinned toolchain.

- Every Monday at 02:17 UTC (10:17 Beijing/Singapore), subject to GitHub Actions scheduling delays.
- Manual run: Actions → Update stable Lean toolchain → Run workflow on the default branch. Select check_only to check availability only.
- Only official published non-prerelease tags matching vMAJOR.MINOR.PATCH in both Lean and Mathlib are eligible. The actual Mathlib lean-toolchain must match exactly. Versions are compared numerically; no downgrades or repeat upgrades.
- The newest compatible stable candidate is pinned to an exact Mathlib commit; Lake regenerates the manifest and the updater checks every resolved package against that release's official lockfile. The workflow refuses additional direct dependencies rather than silently changing them.
- No candidate: report status and skip installing Lean or running proof checks. Candidate: cold project-source replay, consumer smoke test, axiom audit, root checker and Comparator; official Mathlib cache is allowed. On any error, no PR is created and the old version remains unchanged. A failed candidate needs manual investigation; do not weaken the mathematics to force migration.
- A separate write-capable job receives only the verified dependency patch, checks that the default branch has not changed, and opens an upgrade PR. No force push, no automatic merge, no release publication, no changes to proof sources. Repeated runs reuse an open upgrade PR.
- Old commits, tags, published binaries and historical proof environments remain available. Use the exact historical toolchain for reproducing old results.

## Required repository settings

GitHub Actions must be enabled. In Settings → Actions → General → Workflow permissions, permit GitHub Actions to create pull requests (organization policy may override repository settings). The publishing job requests contents:write and pull-requests:write; the build job is read-only. If the repository disallows bot PR creation, the run reports the error and does not merge anything; an authorized maintainer can open the PR from the verified upgrade branch. Depending on GitHub's token-trigger policy, a bot-created PR workflow may require human approval or may not trigger automatically. The candidate is independently verified before PR creation; reviewers should check those logs and run the normal PR CI if needed.

Scheduled workflows only become active after this workflow file is merged to the default branch. GitHub may disable inactive public repository schedules; use manual dispatch or re-enable Actions if necessary.

## Local inspection

```bash
gh auth login
python3 -m unittest discover -s scripts -p 'test_toolchain_update.py'
python3 scripts/update_toolchain.py check-only
```

For a manually authorized migration in a fresh worktree, use prepare, install the newly selected toolchain, remove the old manifest, run lake --keep-toolchain update, then run check-lock and bash scripts/verify.sh --cold. Review all three files before committing. This automation supports only the template's single Mathlib dependency.
