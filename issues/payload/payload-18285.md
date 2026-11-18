# payload #18285 → PR #19700 — cancel the GCS read stream

Status: published 2026-11-18 as PR #19700 against `upstream/3.x`; all gates green
on the exact tree. PR open, un-merged, MERGEABLE, 2 files.
PR: https://github.com/payloadcms/payload/pull/19700
Signed commit `b920cf10f6` on branch `fix/storage-gcs-cancel-read-stream`,
fork `stussysenik/payload`, base `upstream/3.x` `163db4bbfc`.
Issue: https://github.com/payloadcms/payload/issues/18285
Clone `~/Desktop/payload`. Local-only overrides in the clone (`payload.db`,
`test/a11y/payload-types.ts`, `tsconfig.base.json`) stay unstaged.

## The bug

`packages/storage-gcs/src/getFile.ts` built a Web `ReadableStream` from the GCS
node stream with only a `start()` handler. On a client abort, the node stream
keeps pushing into a closed controller and throws `Invalid state: Controller is
already closed`; the GCS stream is never destroyed, so aborted downloads leak
memory until OOM.

## Fix

The stream now holds `nodeStream` in an outer variable and a `cancelled` flag.
A `cancel()` handler sets the flag and destroys the node stream. The `data`,
`end` and `error` listeners each return early when `cancelled`, so no late event
touches the controller after close. `cancel` precedes `start` in the object
literal to satisfy `perfectionist/sort-objects`.

Plus two cases in `packages/storage-gcs/src/staticHandler.spec.ts`: one asserts
the node stream is destroyed on `response.body.cancel()`; the other fires a late
`data` event after cancel and asserts no throw.

## Verification

RED first on the restored original source: 2 failed / 1 passed. The new cases
failed with `expected "vi.fn()" to be called at least once` and
`TypeError [ERR_INVALID_STATE]: Invalid state: Controller is already closed` —
the exact reported crash. GREEN after the fix: 3/3.

Gates on the exact committed tree (`PAYLOAD_DATABASE=sqlite`, no MongoDB):

- Focused `staticHandler.spec.ts`: 3 passed.
- `pnpm test:unit`: 239 files passed / 1 skipped, 2603 tests passed / 4 skipped / 0 failed.
- `pnpm build:storage-gcs`: 5/5 tasks successful (tsc declarations + swc).
- `pnpm exec prettier --check` on both changed files: clean.
- `pnpm exec eslint` on touched source: 0 errors.

The build caught two type errors in the new spec (excess `prefix` on an inline
`doc` literal, and a possibly-undefined `listeners.data`). Fixed by passing a
`doc` variable as the original test does and a non-null assertion on the
listener. No source behavior changed after GREEN; focused spec re-run clean.
Intermediate `create-project.spec.ts` 5s timeouts under parallel load; that file
passes in isolation (6 passed / 16.62s) and the final full-suite rerun was clean.

## Claim check

Open, 0 comments, labels `Bug` / `plugin: storage-*` / `v3` /
`status: needs-triage`. Unclaimed by `gh search prs ... "18285"` (empty).
Rechecked 2026-11-18 immediately before commit and before push; still open,
0 comments, no open PR references it.

## Activity

- 2026-11-18 — Selected #18285 after ruling out #16186 (already fixed upstream
  at `getFile.ts:118`, commit `6690769b9f7`), #15436 (already fixed at
  `storage-vercel-blob/src/index.ts`, commit `8530b459590`), and deferring #14682
  (shared `verifyEmailOperation` drives REST, which needs the 403 throw; no unit
  seam). Rechecked claims live. Cut branch off `upstream/3.x`.
- 2026-11-18 — Wrote two RED cases in `staticHandler.spec.ts`. First version of
  the second test passed on buggy code; rewrote both with a controllable stream
  mock so each fails deterministically on the original source. RED confirmed
  (2 failed / 1 passed) with the exact `Controller is already closed` error.
- 2026-11-18 — Applied the `cancel()` + `cancelled` guard fix; 3/3 GREEN. ESLint
  required `cancel` before `start`; reordered and re-ran clean.
- 2026-11-18 — Full gates green on the exact tree. Build caught two spec type
  errors; fixed without changing source behavior. Claim recheck clean. Committed
  as signed `b920cf10f6` (`%G?` = G).
- 2026-11-18 — Owner directive: always open the PR, keep momentum. Pushed signed
  `b920cf10f6` to fork `stussysenik/payload` branch
  `fix/storage-gcs-cancel-read-stream` and opened PR #19700 against
  `payloadcms/payload:3.x`. First PR using the owner's new body template
  (BEFORE/FIX/AFTER bullets, no trailing periods, checklist; no screenshots —
  the change is non-visual). PR open, un-merged, MERGEABLE.

## Learning

- 2026-11-18 — An aborted Web stream needs explicit teardown: without a
  `cancel()` handler the source keeps writing into a closed controller and leaks
  the underlying node stream. Guard the source's data/end/error listeners too,
  or a late event still throws after cancel.
- 2026-11-18 — Owners want PR bodies shaped like Paradev #9821: BEFORE/FIX/AFTER
  bullets in `## What & why`, RED→GREEN and gates bullets in `## How I tested
  it`, a `## Checklist`, no trailing periods, and before/after screenshots when
  the change is visual. Recorded in `tasks/lessons.md`.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Step 4 — Published as PR #19700;
  complete pending maintainer review.
