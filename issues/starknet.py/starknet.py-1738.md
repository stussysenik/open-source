# software-mansion/starknet.py #1738 — Setup typo checks for CI

Status: PR open 2026-11-20 — https://github.com/software-mansion/starknet.py/pull/1756
against `development`, head `stussysenik:ci/typo-checks`, commit
`892bf089d72e49ea7135721236f25bf3d42c6974`. OPEN, base `development` (not
`main`), head SHA read back via `gh pr view` and `git ls-remote origin`. No
review replies. Clone: `/Users/senik/Desktop/starknet.py` (shallow, fork as `origin`).

## Issue

Maintainer-opened issue #1738, "Setup typo checks for CI". Historical context:
a 2023 community typo PR (#1229) was refused with "we don't want to include this
into our workflow", but the maintainers themselves opened #1738, so the check
is now wanted. Scope: a CI typo check plus fixing what it surfaces.

## Change

Four files, +34/−2:

- `.github/workflows/typos.yml` (new) — `Typos` workflow running
  `codespell-project/actions-codespell@v2.4.3` on PRs and pushes to
  `development`, with `skip: ./.git,poetry.lock`
- `.github/workflows/actions.lock` — regenerated so the new action is pinned
  and verified (`gh actions-lock` convention)
- `starknet_py/tests/e2e/mock/contracts_v1/src/balance.cairo` — `becaouse`,
  `additonal` → `because`, `additional`
- `docs/migration_guide.rst:875` — `propery` → `property`

## Evidence

- `uvx codespell --skip='./.git,poetry.lock' .` exit 0 (fresh run this session)
- `gh actions-lock --verify` → "All 7 workflows valid", exit 0; notes only the
  standard unpinned-base-image warnings for the new codespell action
- Commit `892bf08`; worktree clean afterwards
- Global pre-commit hook false-positived on a pre-existing line
  (`docs/migration_guide.rst:1186` `KeyPair.from_private_key` read as a secret).
  Verified my staged diff only touches the typo lines and that line 1186 is
  unchanged from HEAD; used the hook's documented `.skip-global-hooks` bypass,
  removed the marker immediately. `balance.cairo:4` trailing whitespace is also
  pre-existing, untouched by my diff.
- PR body uses the repo's `.github/pull_request_template.md` (`Closes #1738`,
  `## Introduced changes`, breaking-changes checkbox), names the action pin and
  states that local codespell was run, not the full CI matrix.

## Conventions

`docs/starknet-pr-conventions.md`, mined 2026-11-20: base `development`, squash
merge, `Closes #<n>`, all workflows pinned via `gh actions-lock` after any
workflow edit, CI green (ruff/black, mypy, pytest, docs), minimal diffs.
Median merge ~6.4d, recent ~3.0d.

## Links

- Issue: https://github.com/software-mansion/starknet.py/issues/1738
- PR: https://github.com/software-mansion/starknet.py/pull/1756
- Commit: https://github.com/stussysenik/starknet.py/commit/892bf089d72e49ea7135721236f25bf3d42c6974
