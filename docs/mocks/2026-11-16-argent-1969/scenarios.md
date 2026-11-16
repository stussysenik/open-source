# Scenarios — Argent issue #1969

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Read strategy diverges by branch

**Setup:** `materializeArtifacts` has two download branches: a durable branch and
a temp-cache branch. Both fetch the same artifact from the tool-server.

**Steps**

1. The durable branch calls `readCapped` — it checks `Content-Length` and each
   chunk against a byte ceiling.
2. The temp-cache branch at `packages/argent-tools-client/src/artifacts.ts:519`
   calls `Buffer.from(await res.arrayBuffer())`.
3. No size check runs before that allocation in the cache branch.
4. The integrity check (`value.size > 0 && data.length !== value.size`) runs only
   after the buffer exists.

**Before:** Durable reads are capped; cache reads buffer the whole body before
any check. The two branches disagree on how much they trust the response.

**After:** Both branches call `readCapped`. The cap is the declared size when it
is a positive integer, else a hard 2 GiB ceiling. `MAX_DURABLE_BYTES` is renamed
`MAX_ARTIFACT_BYTES` with a widened doc comment to match its new scope.

**Evidence:** `packages/argent-tools-client/src/artifacts.ts:519`; commit
`4469c6c`.

## S2 — Small declared size, oversized body

**Setup:** A cache handle declares `size: 8`. The tool-server sends a real
`Response` body of 100 chunks × 2000 bytes = 200,000 bytes.

**Steps**

1. `materializeArtifacts` reads from the cache path.
2. Unfixed: `await res.arrayBuffer()` pulls and holds every chunk.
3. `Buffer.from(...)` copies the 200,000-byte aggregate.
4. The integrity check then sees `data.length !== 8` and fails — after the memory
   was already spent.

**Before:** The full 200,000 bytes are buffered; the test's `cancelled` flag stays
`false` because nothing stops the stream. This is the RED state.

**After:** `readCapped` stops at the 8-byte cap, cancels the stream, and returns
`null`. The test asserts the result is `null`, `cancelled === true`, and fewer
than all 100 chunks were pulled.

**Evidence:** RED new test failed with `cancelled === false`; GREEN test in
`packages/argent-tools-client/test/artifacts.test.ts` passes after the fix.
State assertions only — no timing or `/dev/fd` counts.

## S3 — Reporter repro: 300 MB for size 1234

**Setup:** A built `dist` artifact is driven with a 300 MB body for a handle
declaring `size: 1234`, matching the reporter's repro.

**Steps**

1. The tool-server streams 300 MB with a small declared size.
2. Unfixed: the cache branch buffers the whole body; `arrayBuffers` grows by
   456 MB (measured).
3. Fixed: `readCapped` caps the read at the declared size.
4. Measure the streamed bytes and the `arrayBuffers` delta again.

**Before:** `arrayBuffers` grows by 456 MB for a 1234-byte declaration — the
memory-exhaustion path.

**After:** The stream is read for 2 MB and `arrayBuffers` grows by 2 MB. The cap
holds even when the server misreports `Content-Length`.

**Evidence:** reporter-style repro on built `dist`: 300 MB body for `size: 1234`
→ 2 MB streamed, +2 MB `arrayBuffers` after the fix.

## S4 — Directory bundle declares size 0

**Setup:** A directory bundle announces `size: 0`. No positive-integer cap
applies to it.

**Steps**

1. `readCapped` receives the declared size `0`.
2. Zero is not a positive integer, so the per-artifact cap is skipped.
3. The hard 2 GiB ceiling (`MAX_ARTIFACT_BYTES`) applies instead.
4. The existing integrity check remains in place for positive declared sizes.

**Before:** No cap in the cache branch; the body is buffered regardless of the
zero declaration.

**After:** `size: 0` selects the 2 GiB ceiling; a body beyond it is cancelled and
returns `null`. For positive sizes the check `value.size > 0 && data.length !==
value.size` still rejects a mismatch.

**Evidence:** `MAX_ARTIFACT_BYTES` rename and widened doc in commit `4469c6c`;
integrity check retained verbatim.

## Boundaries

- The fix covers the temp-cache branch of `materializeArtifacts`; the durable
  branch was already capped.
- A compromised tool-server is in scope — the cap treats declared size as an
  upper bound only and cancels on overflow.
- Directory bundles (`size: 0`) fall back to the 2 GiB ceiling, not a per-file
  declared size.
- Contributors cannot close issues. Argent issue #1969 closes when Argent PR
  #2001 merges with `Fixes #1969`.
- No named gaps beyond the environmental heap note: gates ran with
  `NODE_OPTIONS=--max-old-space-size=8192` because the default 4 GB heap OOMs on
  this machine.
