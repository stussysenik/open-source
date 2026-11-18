# Argent #1971 — PR #2002 (live)

- Prepared 2026-11-16. Status: **published 2026-11-16 as PR #2002**.
- PR: https://github.com/software-mansion/argent/pull/2002
- Issue: https://github.com/software-mansion/argent/issues/1971 — body opens with `Fixes #1971`.
- Repo: `~/Desktop/argent`; fork remote `stussysenik/argent` (already existed
  from PR #2001).
- Branch: `fix/upload-stream-fd-leak` → base `main`, head `63858cbb`.
- Single commit: `63858cbb fix(tools-client): destroy upload stream` (rebased
  from `e3f87c3` onto `main` `9256fe2` before push).

## Live PR state (verified at publication)

- OPEN, MERGEABLE, `maintainerCanModify: true`, draft (wrong at publication —
  see the 2026-11-17 re-check below).
- One commit, two files: `file-inputs.ts` +13/−2, `file-inputs.test.ts`
  +27/+0. No CLA workflow or PR template in `.github/`.
- Cross-referenced on issue #1971; zero reviews, zero comments.
- Gates re-verified on the rebased base: 26/26 targeted (RED re-confirmed
  `destroyed === false` on pristine source), 326 pass + 1 skip package suite,
  build/knip/typecheck:tests/lint all exit 0 (lint with 8 GB heap).
- fd repro on rebuilt dist: 20 refused uploads grew `/dev/fd` by 3, not 20.
- No reviewer reply or issue comment without a fresh explicit owner yes.
- Follow-up commits land on fork branch `fix/upload-stream-fd-leak`; the PR
  tracks that branch.
- CI: six workflow runs (Lint, Dead Code, Unit Tests, Format, Lockfile, Repo
  Hygiene) all completed `action_required` — GitHub holds fork-PR workflows
  for maintainer approval. Same state on PR #2001 from this fork. Only a
  maintainer can approve them; everything the PR can control was verified
  locally and is green. CodeRabbit reported `skipped`.

## Paste-ready PR body

```md
Title: fix(tools-client): destroy upload stream

Fixes #1971

## Summary

`uploadTar` now keeps the `createReadStream(tarPath)` body in a local and
destroys it when `fetch` rejects before reading it. The success path is
unchanged.

## Why

When a tool-server is down, `fetch` rejects with `ECONNREFUSED` before undici
reads the request body. Nothing destroyed the stream, so its fd stayed open
after `uploadFile` deleted the temp archive in `finally`. Each failed upload
leaked one fd in the long-lived MCP or CLI client. The reporter measured
`/dev/fd` going from 16 to 36 over 20 refused uploads.

## Testing

- Regression test: stub `fetch` to capture `init.body` and reject, then assert
  the captured stream's `destroyed === true`. It fails on unmodified source
  (`destroyed === false`) and passes with the fix.
- Reporter-style repro after fix: 20 refused uploads grew `/dev/fd` by 2
  instead of 20.
- `npm test -w @argent/tools-client`: 21 files, 321 passed, 1 skipped.
- `npm run build`, `npm run knip`, `npm run typecheck:tests -w
  @argent/tools-client`, `npm run lint`: all pass. Lint needs
  `NODE_OPTIONS=--max-old-space-size=8192` on this machine; the default 4 GB
  heap OOMs before reporting.

## Risks

None known. The new cleanup runs only in the `fetch` rejection path. Calling
`destroy()` on a stream undici already closed is a no-op. No public API or
wire contract changes.
```

## Exact diff

2 files, +38/-2. Verified with `git diff main...HEAD`.
Machine-readable copy: `issues/argent/argent-1971.patch`.

- `packages/argent-tools-client/src/file-inputs.ts` — hold the stream, destroy
  it in the `fetch` catch before rethrowing.
- `packages/argent-tools-client/test/file-inputs.test.ts` — one regression
  test in the existing `tar-upload kind` describe.

## Publishing checklist (done)

1. Owner's fork `stussysenik/argent` already existed from PR #2001; no new fork
   created.
2. `fork` remote already configured in `~/Desktop/argent`.
3. `git push -u fork fix/upload-stream-fd-leak` — pushed `63858cbb`.
4. Opened PR #2002 against upstream `main` with the body above (corrected for
   the rebase: 326 pass + 1 skip, fd growth 3). Owner may amend the message.
5. "Allow edits from maintainers" verified `true` via the API.
6. Issue #1971 closes only when the PR merges with `Fixes #1971`.

No CLA workflow or PR template found in the repo's `.github/` or
`CONTRIBUTING.md` as of 2026-11-16. CI workflows present include lint, knip,
format, unit-tests, lockfile and repo-hygiene.

## Re-check 2026-11-17

- **Merge blocker:** live API reports `isDraft: true` and
  `mergeStateStatus: BLOCKED`, contradicting this record's "not a draft" line.
  A draft cannot merge. Check runs show only CodeRabbit `skipped`; the six fork
  workflows remain `action_required`. Zero reviews, zero comments, no requested
  reviewer.
- Gates re-run on this branch after rebuild: targeted 26/26, package 326 pass +
  1 skip, build/knip/typecheck:tests/lint all exit 0. This is the smallest of the
  two diffs: 2 files, +38/−2, one commit, one concern.
- Checkout was switched back to `fix/upload-stream-fd-leak` and rebuilt so the
  argent clone is left in a consistent state; `git status` clean.

## Proposed body restructure (2026-11-17, not posted)

Merged-outsider pattern; knip claim corrected to the unbuilt tree CONTRIBUTING
requires; AI-assistance line added (parity with #2001 and merged precedent).
Posting needs a fresh owner yes.

```md
Fixes #1971

## Summary

`uploadTar` now keeps the `createReadStream(tarPath)` request body in a local
and destroys it when `fetch` rejects before reading it. The success path is
unchanged. The cleanup runs only on the rejection path; calling `destroy()` on
a stream undici already closed is a no-op.

## Why

When a tool-server is down, `fetch` rejects with `ECONNREFUSED` before undici
reads the request body. Nothing destroyed the stream, so its fd stayed open
after `uploadFile` deleted the temp archive in `finally`. Each failed upload
leaked one fd in the long-lived MCP or CLI client. The reporter measured
`/dev/fd` going from 16 to 36 over 20 refused uploads.

This applies to every negotiated archive format (`gzip` and `zstd`): the
upload body is streamed from a file the same way in each case.

## Testing

- Regression test: stub `fetch` to capture `init.body` and reject; the captured
  stream's `destroyed === true` with the fix. It fails on unmodified source
  (`destroyed === false`).
- Reporter-style repro after fix: 20 refused uploads grew `/dev/fd` by 3, not
  20.
- `npm test -w @argent/tools-client`: 22 files, 326 passed, 1 skipped.
- Rebased onto current `main` (#1299). `npm run build`; `npx tsc --build
  --clean && npm run knip` (unbuilt tree per CONTRIBUTING): clean;
  `npm run typecheck:tests -w @argent/tools-client` and `npm run lint`: pass.
  8 GB lint heap.
- Verified on the exact pushed tree 2026-11-17.

## Risks

None known. No public API or wire contract changes.

AI assistance: Claude (via OpenCode) wrote the fix and regression test; the
gate results above are from commands run on this branch.
```

## Live status 2026-11-18

- 2026-11-18 — PR #2002 confirmed OPEN and non-draft (the publication-time
  "draft" reading is stale), head `63858cbb`, `BLOCKED`/`REVIEW_REQUIRED`,
  zero reviews, updated 2026-11-18T11:13Z. Marking ready is done; awaiting
  human review.
