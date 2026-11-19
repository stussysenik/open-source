# penpot #12415 — review: recover stalled MCP WebSocket connection attempts

Upstream: https://github.com/penpot/penpot/pull/12415
Target repo: penpot/penpot · Area: MCP plugin (`mcp/packages/plugin`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/12415 — open, base `develop`, head `issue-11570`, +398/−2 in 2 files
- Spec: https://github.com/penpot/penpot/issues/11570 — "MCP disconnects after Penpot is backgrounded and sometimes cannot reconnect until restart" (IOP MCP, no milestone)
- Local diff: `/tmp/pr12415.diff` (466 lines: 367 new `main.test.ts`, ~31 lines `main.ts`)
- Posted review: `gh pr review 12415 --comment --body-file` as `stussysenik`, review id 5967837722, confirmed via `GET /pulls/12415/reviews`

## What the PR does

Adds a 30 s handshake deadline for plugin WebSockets stuck in CONNECTING. On expiry the socket is retired
(`ws = null`, session state cleared) before `close()`, status becomes error, and capped exponential backoff
schedules a retry. Deadline is cancelled on open/close/disconnect; late events from retired sockets are
guarded out via `ws !== socket`. `Refs #11570` (not `Closes`); body explicitly says the original report's
failure path is unverified and #11570 should stay open. 13 synthetic-VM regression tests plus a manual
real-Edge test.

## Review verdict

Balanced COMMENTED review: one hard style violation and three spec findings, with verified-good items affirmed.

Standards:

1. HARD — `main.ts:427` `// Retire the attempt before close: ...` is a capital one-sentence block comment;
   mem:mcp/core and file style require lowercase.
2. Judgement calls: test harness strips imports with regex `/^import .*;\r?\n/gm` while sibling plugin tests
   use `ts.transpileModule` + a require stub that throws on unknown imports; hardcoded deterministic
   `"ftdmhltgwk"` session id at test:335; raw close codes / readyState numbers; body claims 16 tests, file has 13.

Spec:

1. Recovery on resume still waits up to 30 s — `handleTabResumed()` (main.ts:423) and `connectToMcpServer()`
   (line 220) both no-op while CONNECTING, and a frozen tab's JS timers are paused, so the deadline counts
   from resume. Verified against the fork's `main.ts`. Consider retiring CONNECTING sockets on visibility.
2. Residual wedge — deadline returns early unless `readyState === CONNECTING`; a CLOSING/CLOSED socket with
   delayed `onclose` schedules no recovery.
3. Fixed 30 s deadline can tear down a legitimate slow handshake (bounded by backoff).

Verified good: `Refs` + "should remain open" honest; no late-event corruption (`ws = null` before `close()`,
all four handlers guard `ws !== socket`); heartbeat cleanup sound; backoff capped/reset on `initialized`;
core RED tests fail on base; characterization tests honestly labelled.

## Verification limit

Diff-only review plus direct reads of the fork's `main.ts` resume/reconnect handlers. No plugin node_modules
locally, so tests were not run. Reporter's server-side suspicion remains unverified by both PR and review.

## Activity

- 2026-11-19 — Read the full 466-line diff, mined issue #11570, ran two parallel Standards/Spec agents,
  verified the resume/CONNECTING no-op against source, and posted a COMMENTED review on PR #12415.
  No code, no fork branch, no merge.
