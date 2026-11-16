# Argent #1971 — review-ready PR packet

- Prepared 2026-11-16. Status: **local only — not submitted**.
- Repo: `~/Desktop/argent` (upstream clone, no remote fork configured).
- Branch: `fix/upload-stream-fd-leak` → base `main`.
- Single commit: `e3f87c3 fix(tools-client): destroy upload stream`.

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
Machine-readable copy: `issues/argent-1971.patch`.

- `packages/argent-tools-client/src/file-inputs.ts` — hold the stream, destroy
  it in the `fetch` catch before rethrowing.
- `packages/argent-tools-client/test/file-inputs.test.ts` — one regression
  test in the existing `tar-upload kind` describe.

## Publishing checklist (not done)

1. Create the owner's fork `stussysenik/argent` — does not exist as of
   2026-11-16. Needs owner yes.
2. `git remote add fork git@github.com:stussysenik/argent.git` in
   `~/Desktop/argent`.
3. `git push -u fork fix/upload-stream-fd-leak` — needs owner yes.
4. Open the PR against upstream `main` with the body above. Owner writes the
   final message. Do not open without a fresh explicit yes.
5. Enable "Allow edits from maintainers" if offered.
6. Issue #1971 closes only when the PR merges with `Fixes #1971`.

No CLA workflow or PR template found in the repo's `.github/` or
`CONTRIBUTING.md` as of 2026-11-16. CI workflows present include lint, knip,
format, unit-tests, lockfile and repo-hygiene.
