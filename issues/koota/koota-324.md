# pmndrs/koota #324 — `Or(A, B)` behaves like `A, B` across bitmask generations

Status: local fix, not published. 2026-11-22.
Issue: https://github.com/pmndrs/koota/issues/324
Repo: `pmndrs/koota`. Base: `canary` at
`c2497776cbea4c35da9d094018be282ddd797cbf` (`main` is stale; `canary` is the
active branch). Clone `~/Desktop/koota`, branch `fix/or-across-generations`,
local commit pending. Identity `stussysenik <35629779+stussysenik@users.noreply.github.com>`.
No fork, push, PR, issue comment or review reply — all publishing gated on owner yes.

## Issue

`Or(A, B)` stops being an OR once A and B land in different bitmask generations
(after ~32 traits). The query then matches only an entity carrying both traits,
i.e. it silently degrades to `A, B`. Reporter repro: `world.spawn(A)`, 40 filler
`trait()` spawns, `world.spawn(B)` pushes B into generation 1; `world.query(Or(A, B))`
matches only the entity that has both.

## Root cause

Bitmasks are laid out in groups of four slots per generation. The `or` mask was
read and tested **per group**, and the groups were combined with AND: every group
that had an `or` bitset had to match it. A trait in generation 0 and a trait in
generation 1 therefore both had to be present, turning `Or(A, B)` into `A, B`.
The correct cross-generation pattern already existed in `matchesOrMasks`
(`packages/core/src/query/utils/check-query-filters.ts:96`) — accumulate a hit
across groups, then require at least one.

## Change

- `packages/core/src/query/utils/check-query.ts` `passesStaticMasks` (incremental
  path): track `hasOr`/`orMatched` across groups, return `!hasOr || orMatched`.
- `packages/core/src/query/utils/check-query-tracking.ts` `passesStaticBitmasks`
  (tracking path): same cross-generation logic.
- `packages/core/src/query/query.ts` `scanMaskPages` (populate path, query created
  over existing entities): `const or = single ? masks[3] : 0;` so a multi-generation
  query skips the first-generation-only fast pre-filter and lets `passesStaticMasks`
  decide. All three paths are required; fixing one alone leaves the bug reachable.
- `packages/core/tests/query-or-branches.test.ts`: regression test covering both
  the incremental and populated paths for an Or spanning two generations.

42 insertions, 5 deletions across 4 files.

## Evidence

- RED: the new test failed on pristine `canary` with
  `AssertionError: expected [ 1069 ] to include 1067`, exit 1.
- GREEN: 14/14 `Or branches` tests pass after the fix, exit 0.
- Full gates exit 0 (re-run 2026-11-22 on Node v24.13.1): `pnpm test`
  (core 515/515, collections 28, react 69, svelte 57), `pnpm typecheck`,
  `pnpm lint` (oxlint), `pnpm test:build` (45 files / 641 tests), prettier
  `--check` on the four changed files.
- `pnpm test:build` regenerates `packages/publish/README.md`; reverted before commit.
  Clone holds only the four intended files.

## Conventions / publishing

No `docs/koota-pr-conventions.md` yet — the target's PR history and review threads
have not been mined. That mining is the first task once publishing is authorized
(AGENTS.md upstream-PR gate; `docs/process.md` conventions gate). Base branch, title,
labels and body shape follow the mined conventions, not guesses. The owner writes the
PR message; no issue comment, self-filed issue or review reply.

## Activity

- 2026-11-22 — Surveyed `pmndrs`, selected #324 over runner-up #362 (tracking
  queries report entities that never had the trait). Cloned `canary`, set local
  identity, added RED repro, root-caused to per-generation AND of `or` masks.
  Fixed three query paths, GREEN 14/14, all gates exit 0. Local, unpushed.
