# Argent issue #1971 — failed upload leaks archive read stream fd

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/argent/argent-1971.md` · PR packet: `issues/argent/argent-1971-pr.md` · Issue: https://github.com/software-mansion/argent/issues/1971

## Problem

`uploadTar` (`packages/argent-tools-client/src/file-inputs.ts:299-329`) passes
`createReadStream(tarPath)` straight to `fetch` as the request body. When `fetch`
rejects before reading the body — `ECONNREFUSED` on a down tool-server — nothing
destroys the stream. `uploadFile` then deletes the temp archive in `finally`,
but the fd stays open on the deleted file. Reporter repro: 20 refused uploads
took `/dev/fd` from 16 to 36.

Argent issue #1971 is an open `b:minor` bug. No open PR, no cross-reference, no
assignee at selection. The repo is active; small PRs are reviewed in hours.

## Root cause

The `ReadStream` created for the archive is handed to `fetch` without a local
handle. On the success path `undici` consumes the body and closes the stream, so
no leak appears. On a reject before any read — a refused connection — no
consumer touches the stream, its fd stays open, and the `finally` delete removes
the path while the fd still points at it.

## Solution

Local commit `e3f87c3` on branch `fix/upload-stream-fd-leak` in `~/Desktop/argent`.
Two files, +38/−2.

- `file-inputs.ts` — hold the `ReadStream` in a local; destroy it in a `catch`
  around `fetch` before rethrowing. The success path is untouched — `undici`
  still consumes the body there.
- `file-inputs.test.ts` — in the `tar-upload` kind describe, stub `fetch` to
  capture `init.body` and reject; assert the captured stream was destroyed
  (`destroyed === true`). State assertion, not `/dev/fd` counts.

Not published. Fork, push, PR and issue comment need explicit owner yes in that
turn; the owner writes the PR message.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Successful upload | `undici` consumes body, fd closes | Unchanged | success path untouched |
| S2 | Refused upload (`ECONNREFUSED`) | Stream never destroyed, fd open | `catch` destroys stream, fd closed | red test in `file-inputs.test.ts` |
| S3 | Temp archive delete in `finally` | Path deleted, fd still open on it | Destroy precedes delete; no open fd | `file-inputs.ts:299-329` |
| S4 | 20 refused uploads (repro) | `/dev/fd` 16 → 36 (+20) | `/dev/fd` +2 | reporter fd repro after fix |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- RED: new test failed with `destroyed === false` (25 passed, 1 failed).
- GREEN: 26/26 targeted; package 321 passed + 1 skipped.
- Fresh consolidated: `knip`, `build`, tests, test-typecheck, full `lint` — all PASS.
- Heap note: full `lint` needs `NODE_OPTIONS=--max-old-space-size=8192`; the default 4 GB heap OOMs on this machine — environmental.

## Named gaps

- Not published — fork, push, PR and issue comment need explicit owner yes in that turn.
- Owner writes the PR message.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/argent/argent-1971.md`
- PR packet: `issues/argent/argent-1971-pr.md`
- Issue: https://github.com/software-mansion/argent/issues/1971
