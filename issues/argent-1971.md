# Argent #1971 — Failed upload leaks the archive's read stream fd

- Issue: https://github.com/software-mansion/argent/issues/1971
- State: open, `bug`, `b:minor`, filed by Diplomat / Opus 5.5
- Checked 2026-11-16: no open PR, no cross-referenced PR, no assignee.
- Repo health: pushed 2026-11-16, PRs merged the same day (e.g. #1995,
  #1993, #1977). Active, small PRs reviewed in hours.

## Problem

`uploadTar` (`packages/argent-tools-client/src/file-inputs.ts:299-329`)
passes `createReadStream(tarPath)` straight to `fetch` as the request body.
When `fetch` rejects before reading the body — `ECONNREFUSED` on a down
tool-server — nothing destroys the stream. `uploadFile` then deletes the temp
archive in `finally`, but the fd stays open on the deleted file.

Reporter's repro: 20 refused uploads took `/dev/fd` from 16 to 36.

## Fix shape (one source file + one test file)

- Source: hold the `ReadStream` in a local, destroy it in a `catch` around
  `fetch` before rethrowing. Success path is untouched — undici consumes the
  body there.
- Test: `packages/argent-tools-client/test/file-inputs.test.ts`, in the
  `tar-upload kind` describe. Stub `fetch` to capture `init.body` and reject;
  assert the captured stream has `destroyed === true`. This is a state
  assertion, not a flaky `/dev/fd` count.

## Verification gates

In `~/Desktop/argent`:

```bash
npm install
npx vitest run test/file-inputs.test.ts -w @argent/tools-client
npm run build
npm run lint -- --max-warnings 0
```

Red first: the new test must fail with `destroyed === false` on unmodified
source. Green after the fix. Then the full package suite.

## Gates and constraints

- Local clone from upstream only. Fork, push, PR and any issue comment need an
  explicit owner yes **in that turn**.
- Contributors cannot close issues: a merged PR with `Fixes #1971` closes it.
- Commit: `fix(tools-client): three lowercase words`.
- Owner writes the PR message; agent drafts it for review only.

## Verdict (2026-11-16)

- Local commit `e3f87c3` on branch `fix/upload-stream-fd-leak` in
  `~/Desktop/argent`. Two files, +38/-2. No fork, push, PR or comment.
- RED: new test failed with `destroyed === false` on unmodified source
  (25 passed, 1 failed). GREEN after the fix: 26/26 targeted, package suite
  321 passed + 1 skipped.
- Fresh consolidated gate run: knip PASS, build PASS, tests PASS,
  test-typecheck PASS, full lint PASS (needs
  `NODE_OPTIONS=--max-old-space-size=8192`; default heap OOMs on this machine
  at 4 GB — environmental, not from the diff).
- Reporter's fd repro after fix: 20 refused uploads grew `/dev/fd` by 2,
  versus the reported +20.
- Not published. PR stays behind an explicit owner yes in that turn.
