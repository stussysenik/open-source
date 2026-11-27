# software-mansion/starknet-jvm #648 — PR #661

Issue: https://github.com/software-mansion/starknet-jvm/issues/648
PR: https://github.com/software-mansion/starknet-jvm/pull/661
State 2026-11-26: PR OPEN, MERGEABLE, head `5dc14ef`, base `main`, fork
`stussysenik/starknet-jvm`, branch `ci/typos-check`. Issue has an empty body;
only the title "Setup typo checks in CI" is a spec. Clone `~/Desktop/starknet-jvm`.
Conventions mined 2026-11-26: `docs/starknet-jvm-pr-conventions.md`.

## Fix

- `.github/workflows/typos.yml`: codespell on PRs and pushes to `main`, skipping
  vendored crypto, Sage scripts and Gradle build output; `OptIn` / `AfterAll`
  are API identifiers and are ignored.
- Three owned typos fixed: `Currenty`, `precendece`, `platfrom`.
- `.github/workflows/actions.lock` regenerated for both new `uses:` entries.
Four files, +37/−3.

## Verification 2026-11-26

- `verify-starknet-jvm-648.sh` runs codespell with the workflow's exact skip and
  ignore lists: exit 65 on the base README, exit 0 on the patched tree.
- `gh actions-lock --no-fix`: "All 6 workflows valid", exit 0.
- No Gradle build or tests: the change is CI config plus three strings.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `5dc14ef`.
- No competing open PR for #648 at publish time.

## Gates not run

No live GitHub Actions run — the workflow executes only after merge. The repo's
`verify-lockfile.yml` gate was reproduced locally with `gh actions-lock`.
