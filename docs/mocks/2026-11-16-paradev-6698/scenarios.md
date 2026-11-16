# Scenarios — Paradev issue #6698

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Tail replay answers replayed queries

**Setup:** A renderer detaches and reattaches to a host session. The catch-up
ring holds a 2 MiB PTY tail containing DSR `ESC[6n`, DA `ESC[c`, XTVERSION
`ESC[>0q`, DECRQM `ESC[?1$p` and OSC colour queries. Agent CLIs query on every
repaint, so the tail accumulates hundreds of query sequences.

**Steps**

1. The host writes unmodified PTY output into the catch-up ring.
2. The reattaching renderer requests the tail; `terminal.ts` returns the raw
   bytes at the tail catch-up call site.
3. xterm parses the replayed query bytes as live queries and emits replies
   (cursor position report, device attributes, version, mode report, colour).
4. Replies travel through `onData` as terminal input.
5. The input lands at a shell prompt whose program is gone.

**Before:** Hundreds of replies are injected at once into a shell prompt with
no program to consume them. The shell input is garbled.

**After:** `sanitizeReplayedQueries` replaces each query sequence with NUL
bytes before replay. xterm ignores NUL, so no replies are emitted and no bytes
reach `onData`. Byte length is unchanged, so `outputSeq` / client anchors stay
valid.

**Evidence:** red tests in `replay-query-sanitizer.test.ts` — raw `ESC[6n` / DA
/ XTVERSION / DECRQM produce headless-xterm replies, sanitized bytes produce
none. 6/6 pass after the fix.

## S2 — Exact and tail catch-up call sites

**Setup:** Two catch-up paths exist in `terminal.ts`: an exact-range request
and a 2 MiB tail request. Transcript extraction reads the ring directly.

**Steps**

1. The renderer requests an exact catch-up range.
2. The renderer requests the tail catch-up range.
3. `terminal.ts` calls `sanitizeReplayedQueries` at both call sites.
4. Transcript extraction reads the ring separately.

**Before:** Both paths return raw ring bytes to xterm. Both answer replayed
queries; transcripts are correct but the live terminal is corrupted.

**After:** Both paths return NUL-substituted bytes, so neither answer replayed
queries. Transcript extraction still receives raw bytes, so stored transcripts
are unchanged.

**Evidence:** `terminal.ts` two catch-up call sites; `bun test packages/host-service`
2925 pass, 0 fail.

## S3 — Byte length and non-query controls

**Setup:** A replay chunk mixes query sequences with SGR colour codes, cursor
movement controls, plain text and `outputSeq` / client anchors.

**Steps**

1. Each known query sequence is replaced byte-for-byte with NUL.
2. Input and output byte counts are compared.
3. `outputSeq` / client anchor offsets are compared.
4. Non-query control bytes and plain text are compared.

**Before:** No sanitizer runs. Byte length and anchors are valid by definition;
queries are still answered.

**After:** Output length equals input length (e.g. 1,048,576 → 1,048,576).
Anchor offsets remain valid. SGR colour, cursor moves and plain text are passed
through unchanged. Only the five known query forms become NUL.

**Evidence:** 6/6 tests in `replay-query-sanitizer.test.ts` — length
preservation and non-query controls untouched. Both properties hold in both
builds; the after build additionally silences the queries.

## S4 — Live query while a client is attached

**Setup:** A client is attached to a live session. An active program issues a
live DSR (`ESC[6n`) through the PTY.

**Steps**

1. The live PTY emits the query.
2. xterm answers it; the reply is legitimate terminal input for the active
   program.
3. The replay path remains separate from the live path.

**Before:** The live query is answered.

**After:** The live query is still answered. Only replay bytes are sanitized;
live bytes are never touched.

**Evidence:** Named gap — two attached clients both answer a live query; this
fix does not address the multi-client case. No live desktop reproduction was
performed.

## Boundaries

- Fix applies to replay bytes only. Live terminal queries are still answered.
- Two attached clients both answer a live query; that case is not fixed.
- Novel query patterns beyond DSR, DA, XTVERSION, DECRQM and OSC colour queries
  are still replayed.
- No live desktop reproduction. Evidence is headless-xterm unit tests plus
  package and typecheck gates.
- `test:e2e` reports one pre-existing flake in
  `terminal.seq-catchup.node-test.ts`, failing identically on the pristine
  base `db5c02dd6`.
