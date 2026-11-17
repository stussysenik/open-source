# Paradev issue #6698 — replayed terminal queries inject shell input

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/paradev/paradev-6698.md` · Issue: https://github.com/ParadevAI/Paradev/issues/6698

## Problem

The host stores unmodified PTY output in the catch-up ring. A reattaching
renderer replays those bytes and its xterm answers the terminal queries they
contain: DSR `ESC[6n`, DA `ESC[c`, XTVERSION `ESC[>0q`, DECRQM `ESC[?1$p`,
OSC colour queries. Replies travel back through `onData` as terminal input and
land at a shell prompt whose program is gone. Agent CLIs query on every
repaint, so a 2 MiB tail replay injects hundreds of replies at once. Live
queries must still be answered; the fix applies only to replay bytes.

## Root cause

The two catch-up call sites in `terminal.ts` (exact and tail) return raw ring
bytes to the renderer. No sanitization sits between ring and xterm, so replayed
query bytes are parsed as live queries and answered into `onData`. `outputSeq`
and client anchors depend on byte offsets, so a fix cannot shorten the stream.

## Solution

Commit `5dc64843e` `fix(terminal): silence replayed queries` on local branch
`fix/replay-query-sanitize`, based on pristine `db5c02dd6`. Three files,
+117/−2. No fork, push or PR.

- `packages/host-service/src/terminal/replay-query-sanitizer.ts` — new pure
  `sanitizeReplayedQueries`; replaces query sequences with NUL bytes (xterm
  ignores NUL), length-preserving so `outputSeq` / client anchors stay valid.
- `terminal.ts` — applies the helper at both catch-up call sites (exact and
  tail). Transcript extraction still receives raw bytes.
- `replay-query-sanitizer.test.ts` — 6 tests: raw queries produce xterm
  replies, sanitized produce none, length preservation, non-query controls
  untouched.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Tail replay with queries | Raw queries answered; replies injected at shell prompt | NUL-substituted bytes; no replies | red tests: raw vs sanitized xterm replies |
| S2 | Exact + tail catch-up call sites | Both paths replay raw bytes | Both paths sanitize; transcripts stay raw | `terminal.ts` two call sites |
| S3 | Length and non-query bytes | Anchors valid | Anchors valid; SGR/cursor bytes unchanged | length-preservation + control tests |
| S4 | Live query, client attached | Answered | Still answered — live path untouched | multi-client gap; no desktop repro |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: raw queries produced xterm replies; sanitized produced none.
- `bun test packages/host-service/src/terminal/replay-query-sanitizer.test.ts` — 6/6 pass.
- `bun test packages/host-service` — 2925 pass, 0 fail.
- `bun run lint` — exit 0. `bun run typecheck` — 42/42.
- `test:e2e` — 26 pass, 1 pre-existing flake in
  `terminal.seq-catchup.node-test.ts` (fails identically on pristine base).

## Named gaps

- No live desktop reproduction.
- Multi-client case not fixed: two attached clients both answer a live query.
- Novel query patterns still replayed; the helper covers the five known forms.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/paradev/paradev-6698.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
