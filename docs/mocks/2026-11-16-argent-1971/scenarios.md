# Scenarios — Argent issue #1971

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Successful upload consumes the stream

**Setup:** `uploadTar` creates a `ReadStream` from the temp archive and passes it
to `fetch` as the request body. The tool-server is up.

**Steps**

1. `uploadTar` (`packages/argent-tools-client/src/file-inputs.ts:299-329`) calls
   `createReadStream(tarPath)`.
2. The stream is passed directly as `init.body` to `fetch`.
3. `undici` reads the body to completion on a successful request.
4. `uploadFile` deletes the temp archive in `finally`.

**Before:** `undici` consumes and closes the stream. No fd leak on the success
path.

**After:** Unchanged. The stream is still held in a local, but the `catch` around
`fetch` never runs, so `undici` remains the consumer.

**Evidence:** success path untouched in commit `e3f87c3`; two-file diff
`file-inputs.ts` + `file-inputs.test.ts`.

## S2 — Refused upload before any read

**Setup:** The tool-server is down. `fetch` rejects with `ECONNREFUSED` before it
reads any of the request body.

**Steps**

1. `createReadStream(tarPath)` opens an fd on the temp archive.
2. `fetch` rejects immediately — no body read occurs.
3. Unfixed: no code path destroys the stream; its fd stays open.
4. Fixed: a `catch` around `fetch` destroys the held stream, then rethrows.

**Before:** The `ReadStream` is never destroyed; `destroyed === false`. This is
the RED state (25 passed, 1 failed).

**After:** `destroyed === true`. The test stubs `fetch` to capture `init.body`
and reject, then asserts the captured stream was destroyed — a state assertion,
not an `/dev/fd` count.

**Evidence:** RED new test failed with `destroyed === false`; GREEN test passes
after the fix in `packages/argent-tools-client/test/file-inputs.test.ts`.

## S3 — Temp archive deleted while fd open

**Setup:** After a failed upload, `uploadFile` reaches its `finally` block and
deletes the temp archive path.

**Steps**

1. `fetch` has rejected; the stream still holds an fd to the archive.
2. `uploadFile` deletes the temp archive in `finally`.
3. Unfixed: the path is gone but the fd remains open on the deleted file.
4. Fixed: the `catch` destroys the stream before the error propagates to
   `finally`.

**Before:** Deleted path, open fd — a leaked descriptor on a file with no name.

**After:** Destroy precedes deletion; no descriptor is left on the deleted
archive.

**Evidence:** `packages/argent-tools-client/src/file-inputs.ts:299-329`; commit
`e3f87c3`.

## S4 — Twenty refused uploads (repro)

**Setup:** The reporter drives 20 uploads against a down tool-server and counts
`/dev/fd` before and after.

**Steps**

1. Count `/dev/fd` — baseline 16.
2. Run 20 refused uploads, each opening a `ReadStream` fd.
3. Unfixed: none are destroyed; count grows to 36.
4. Fixed: each `catch` destroys its stream; count the change again.

**Before:** `/dev/fd` 16 → 36 (+20) — one leaked fd per failed upload.

**After:** `/dev/fd` grows by 2 over 20 refused uploads, versus the reported
+20.

**Evidence:** reporter fd repro after the fix: +2 versus +20.

## Boundaries

- The success path is unchanged — `undici` still consumes the body there.
- Only the `fetch`-rejects-before-read case is fixed; the destroy lives in a
  `catch` around `fetch` before rethrow.
- The fix is local and unpublished. Fork, push, PR and issue comment need
  explicit owner yes in that turn; the owner writes the PR message.
- Full `lint` needs `NODE_OPTIONS=--max-old-space-size=8192`; the default 4 GB
  heap OOMs on this machine (environmental).
