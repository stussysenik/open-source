# starknet.py — PR conventions

Dated mine: 2026-11-20. Source: recent merged community PRs, 5–10 review
threads verbatim, `.github/PULL_REQUEST_TEMPLATE.md`, CONTRIBUTING.md and
`.github/workflows/` in `/Users/senik/Desktop/starknet.py`. Supersede when
>14 days stale.

## Hard gates

- Base branch `development` (not `main`); branch off `development`
- Merge method squash; no labels applied to external PRs
- PR template `.github/pull_request_template.md`, filled section by section
- `Closes #<n>` linking the owning issue
- All workflows pinned via `gh actions-lock` — after any workflow edit,
  regenerate `.github/workflows/actions.lock`, then `gh actions-lock --verify`
- CI green: lint (ruff/black), mypy, pytest, docs build
- Minimal diffs expected; extra churn draws a nit
- Nits must be applied; silence after review kills PRs
- Median merge ~6.4d, recent ~3.0d

## Reviewer reflexes (from merged + closed-unmerged)

- Historical refusal on a 2023 typo PR (#1229): maintainers said "we don't
  want to include this into our workflow" — but the maintainers themselves
  opened #1738, so the owner-requested workflow is wanted now
- Reviewers re-run `gh actions-lock --verify` on any workflow diff
- Codespell typoes in fixtures/docs are accepted when the workflow catches
  them; keep the typo fixes limited to real misspellings

## Our issue — #1738

- New `.github/workflows/typos.yml`: codespell action pinned `@v2.4.3`,
  `skip: ./.git,poetry.lock`
- Regenerated `.github/workflows/actions.lock`
- Fixed 3 real typos: `balance.cairo` `becaouse`/`additonal`,
  `docs/migration_guide.rst` `propery`
- Local proof: `codespell --skip='./.git,poetry.lock' .` exit 0;
  `gh actions-lock --verify` → "All 7 workflows valid"
- Body notes the workflow is owner-requested via #1738, with the honest
  caveat that local codespell was run, not the full CI matrix
