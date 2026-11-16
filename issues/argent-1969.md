# Argent #1969 — Cache-path artifact buffers the whole response before any size check

- Issue: https://github.com/software-mansion/argent/issues/1969
- State at selection: open, `bug`, `b:minor`, filed by Diplomat / Opus 5.5
- Checked 2026-11-16: no open PR, no cross-referenced PR, no assignee.
- Published 2026-11-16 as PR https://github.com/software-mansion/argent/pull/2001.

## Why this target

Chosen over #1968 (abort during extraction) and #1970 (EMFILE stdio) on merge
probability and value:

- One source file and one test file; the fix reuses the repo's existing
  `readCapped` helper instead of adding a pattern.
- Aligns with an already-merged defensive change in the same function (the
  durable branch), so the maintainers have shown they want exactly this guard.
- Memory-exhaustion impact from a compromised tool-server, with a measured
  repro (300 MB body for `size: 1234` grew `arrayBuffers` by 456 MB).
- #1968 needs a signal threaded through `safeExtractTarGz` (wider surface).
  #1970 needs four separate spawn sites changed.

## Problem

`materializeArtifacts` (`packages/argent-tools-client/src/artifacts.ts:519`)
read the temp-cache download with `Buffer.from(await res.arrayBuffer())` before
any size check. The durable branch above it already uses `readCapped`, which
checks `Content-Length` and each chunk against a cap.

## Fix shape (one source file + one test file)

- Source: cap the cache-path read at the declared size when it is a positive
  integer, else at a hard 2 GiB ceiling (directory bundles announce `size: 0`).
  Use `readCapped`, cancel on overflow, return null. The existing
  `value.size > 0 && data.length !== value.size` integrity check stays, so no
  handle that was previously accepted is now accepted with different bytes.
- Rename `MAX_DURABLE_BYTES` to `MAX_ARTIFACT_BYTES` and widen its doc: the
  ceiling now covers both download paths.
- Test: `packages/argent-tools-client/test/artifacts.test.ts`, in the main
  `materializeArtifacts` describe. A real `Response` body streams 100 × 2000
  bytes for a handle declaring 8. Asserts the result is null, the stream was
  cancelled, and fewer than all chunks were pulled. State assertions, no
  timing or `/dev/fd` counts.

## Gates (all run on commit 4469c6c)

- RED: new test failed with `cancelled === false` on unmodified source.
- GREEN: 52/52 in `artifacts.test.ts`; package 21 files, 321 passed + 1 skipped.
- `npm run build`, `npm run knip`, `npm run typecheck:tests -w
  @argent/tools-client`, full `npm run lint` with
  `NODE_OPTIONS=--max-old-space-size=8192`: all exit 0. The default 4 GB heap
  OOMs on this machine — environmental, not from the diff.
- Reporter-style repro on built dist: 300 MB body for `size: 1234` streamed
  2 MB and grew `arrayBuffers` by 2 MB, versus 300 MB / 456 MB reported.

## Publishing check at 2026-11-16

- Fork `stussysenik/argent` did not exist; created for this PR.
- Branch `fix/cache-artifact-size-cap` pushed at `4469c6c`.
- PR #2001 open against `main`, MERGEABLE, `maintainerCanModify: true`.
- Issue timeline cross-references PR #2001. Contributors cannot close issues;
  #1969 closes when the PR merges with `Fixes #1969`.
