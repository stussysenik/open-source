# Argent issue #1969 — cache-path artifact buffers whole response

Treatment date: 2026-11-16 · Status: fix published as Argent PR #2001, open, MERGEABLE
Canonical record: `issues/argent/argent-1969.md` · PR body: `issues/argent/argent-1969-pr.md` · Issue: https://github.com/software-mansion/argent/issues/1969

## Problem

`materializeArtifacts` (`packages/argent-tools-client/src/artifacts.ts:519`) reads a
temp-cache download with `Buffer.from(await res.arrayBuffer())` before any size
check. The durable branch just above it already uses `readCapped`, which checks
`Content-Length` and every chunk against a cap. A compromised tool-server can
declare a small size and send a huge body; the cache path buffers all of it.
Measured repro: a 300 MB body for `size: 1234` grew `arrayBuffers` by 456 MB.

Argent issue #1969 is an open `b:minor` bug filed by Diplomat/Opus 5.5. No
competing PR existed at selection.

## Root cause

Two download branches in `materializeArtifacts` use different read strategies.
The durable branch calls `readCapped`, which enforces a byte ceiling from
`Content-Length` and per-chunk checks. The temp-cache branch calls
`Buffer.from(await res.arrayBuffer())`, which allocates the entire body before
the existing integrity check (`value.size > 0 && data.length !== value.size`)
runs. The size check arrives too late to prevent the allocation.

## Solution

Branch `fix/cache-artifact-size-cap`, commit `4469c6c`. One source file, one
test file.

- `artifacts.ts` — the cache-path read now uses `readCapped`: capped at the
  declared size when it is a positive integer, else a hard 2 GiB ceiling
  (directory bundles announce `size: 0`). Overflow cancels the stream and
  returns `null`. The existing integrity check stays. `MAX_DURABLE_BYTES` is
  renamed to `MAX_ARTIFACT_BYTES` with a widened doc comment.
- `artifacts.test.ts` — a real `Response` body streams 100 × 2000 bytes for a
  handle declaring `size: 8`. Asserts the result is `null`, the stream was
  cancelled, and fewer than all chunks were pulled. State assertions only;
  no timing or `/dev/fd` counts.

Published 2026-11-16 as Argent PR #2001 (open, MERGEABLE, maintainer edits on,
issue cross-referenced). Contributors cannot close issues; Argent issue #1969
closes when Argent PR #2001 merges with `Fixes #1969`.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Read strategy by branch | Durable capped, cache buffers whole body | Both branches use `readCapped` | `artifacts.ts:519` |
| S2 | Declared 8, body 100 × 2000 bytes | Full 200,000 bytes buffered; integrity fails late | Cap at 8, stream cancelled, returns `null` | red test in `artifacts.test.ts` |
| S3 | Declared 1234, body 300 MB (repro) | `arrayBuffers` +456 MB | Streamed 2 MB, `arrayBuffers` +2 MB | reporter-style repro on built `dist` |
| S4 | Directory bundle `size: 0` | Whole body buffered | 2 GiB ceiling; integrity check retained | `MAX_ARTIFACT_BYTES` rename |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- RED: new test failed with `cancelled === false`.
- GREEN: 52/52 in `artifacts.test.ts`; package 21 files, 321 passed + 1 skipped.
- `npm run build`, `npm run knip`, `npm run typecheck:tests -w @argent/tools-client`, full `npm run lint` — all exit 0.
- Heap note: gates ran with `NODE_OPTIONS=--max-old-space-size=8192`. The default 4 GB heap OOMs on this machine — environmental, not a code defect.

## Named gaps

- None named beyond the environmental heap note.
- Contributors cannot close issues. Argent issue #1969 closes when Argent PR #2001 merges with `Fixes #1969`.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/argent/argent-1969.md`
- PR body: `issues/argent/argent-1969-pr.md`
- Issue: https://github.com/software-mansion/argent/issues/1969
- PR: https://github.com/software-mansion/argent/pull/2001
