# software-mansion/starknet.py #1737 — PR #1761

Issue: https://github.com/software-mansion/starknet.py/issues/1737
PR: https://github.com/software-mansion/starknet.py/pull/1761
State 2026-11-26: PR OPEN, MERGEABLE, head `3630689`, base `development`, fork
`stussysenik/starknet.py`, branch `ci/stale-prs`. Issue has an empty body;
only the title "Setup stale bot for PRs" is a spec. Clone `~/Desktop/starknet-py`.
Conventions mined 2026-11-26: `docs/starknet-py-pr-conventions.md`.

## Fix

- `.github/workflows/stale.yml`: `actions/stale@v11` daily at 03:17 UTC.
- PRs: stale after 60 idle days, close after 14 more. Draft PRs and `pinned`
  PRs are exempt. The existing lowercase `stale` label is reused.
- Issues untouched: `days-before-issue-stale` and `-close` are -1.
- `.github/workflows/actions.lock` regenerated for the new action.
Two files, +41.

## Verification 2026-11-26

- `verify-starknet-py-1737.py`: exit 1 without the pinned workflow, exit 0 on
  this tree (schedule, action, PR-only settings, lock entry).
- `gh actions-lock --no-fix`: "All 7 workflows valid", exit 0.
- Ruby `YAML.load_file`: exit 0.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `3630689`.
- No competing open PR for #1737 at publish time.

## Gates not run

No live scheduled run — the workflow only runs on GitHub after merge. No Python
test suite: the change touches CI config only.
