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
CI=true npm exec -w @argent/tools-client -- vitest run test/file-inputs.test.ts
npm run build
NODE_OPTIONS=--max-old-space-size=8192 npm run lint
```

Two traps in the older form, both hit on 2026-11-17: `-w` after `vitest run`
is vitest's `--watch`, so the command passes but never exits; and `@argent/archive`
dist is branch-coupled, so switching between the #2001 and #2002 branches
without `npm run build` gives a false failure. Rebuild on the branch under test
before gating.

Red first: the new test must fail with `destroyed === false` on unmodified
source. Green after the fix. Then the full package suite.

## Gates and constraints

- Local clone from upstream only. Fork, push, PR and any issue comment need an
  explicit owner yes **in that turn**.
- Contributors cannot close issues: a merged PR with `Fixes #1971` closes it.
- Commit: `fix(tools-client): three lowercase words`.
- Owner writes the PR message; agent drafts it for review only.

## Verdict (2026-11-16)

- Local commit `63858cbb` (`fix(tools-client): destroy upload stream`) on branch
  `fix/upload-stream-fd-leak` in `~/Desktop/argent`. Two files, +38/-2.
  Rebased from `e3f87c3` onto upstream `main` at `9256fe2` (#1299, zstd archive
  negotiation) before publishing; the rebase was conflict-free and the fix's
  target lines were untouched by upstream.
- RED re-confirmed on the rebased base: new test failed with
  `destroyed === false` against pristine source (1 failed, 25 skipped). GREEN
  after restore: 26/26 targeted.
- Fresh consolidated gate run on the rebased base: package suite 326 passed +
  1 skipped (22 files), build PASS, knip PASS, test-typecheck PASS, full lint
  PASS (needs `NODE_OPTIONS=--max-old-space-size=8192`; default heap OOMs on
  this machine at 4 GB — environmental, not from the diff).
- Reporter's fd repro on rebuilt dist after the rebase: 20 refused uploads grew
  `/dev/fd` by 3, versus the reported +20. Bounded, not linear.
- Published: PR #2002, `https://github.com/software-mansion/argent/pull/2002`.
  OPEN, MERGEABLE, maintainer edits on, head `63858cbb`, one commit, two files.
  Cross-referenced on #1971. Zero reviews and zero comments at publication.
  No reviewer reply or issue comment without a fresh owner yes.

## Live status 2026-11-18

- 2026-11-18 — `gh pr view 2002`: OPEN, not draft (earlier "still draft"
  reading stale), head `63858cbbda0885b45b237b3a7e830def60f06caf`, `BLOCKED`,
  `REVIEW_REQUIRED`, zero reviews, updated 2026-11-18T11:13Z. No reviewer
  reply or issue comment without a fresh owner yes.
