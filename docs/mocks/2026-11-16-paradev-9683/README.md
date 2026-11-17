# Paradev #9683 — Close all ports kills chat sessions

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/paradev/paradev-9683.md` · Issue: https://github.com/ParadevAI/Paradev/issues/9683

## Problem

Clicking **Close all ports** in the sidebar kills local dev servers and also
kills Claude/Codex chat sessions. The user has to run `--resume` afterwards.
Adapter-backed harnesses (`claude-acp`, `codex-acp`, `pi-acp`) are affected;
`gemini-acp` has no adapter and is unaffected.

## Root cause

`acpHarnesses.ts:91-99` spawns `process.execPath` with the adapter entry and
puts the real agent binary in `[executableEnv]` (`CLAUDE_CODE_EXECUTABLE`,
`CODEX_PATH`, `PI_ACP_PI_COMMAND`). `acpAdapter.ts:983` reports
`transport.pid` — the **adapter** PID — through `onSpawn` to
`chatAgentBridge.ts:215-220`, which registers it in `portManager.upsertSession()`.

`PortManager.killPort()` (`packages/port-scanner/src/port-manager.ts:617-719`)
uses only registered session PIDs as `roots`. A listener owned by the real agent
is a descendant of the adapter, so it passes the root guard and the tree check,
then `treeKillWithEscalation()` (SIGTERM, then SIGKILL after 2s) ends the session.

The full chain is
`DashboardSidebarPortsChip.tsx:37-51` → `usePortKillActions.ts:66-99` →
`ports.ts:102-114` → `portManager.killPort()`.

## Solution

Commit `b47c70fbc` `fix(ports): protect agent listeners` on local branch
`fix/chat-port-agent-guard`, based on pristine `db5c02dd6`. Three files,
+130/−4. No fork, push or PR.

- `port-manager.ts` — sessions carry an optional `agentBinary`. Scanning drops
  listeners whose process name matches that binary, so an agent-owned port is
  never offered in **Close all ports**. `killPort()` rechecks protection against
  the live process tree immediately before killing, so a stale UI entry cannot
  bypass the guard. Child dev servers of the agent stay killable.
- `chatAgentBridge.ts` — chat registrations pass the agent id as `agentBinary`.
- `port-manager.test.ts` — covers agent-owned listener refused, child server
  killed, stale request targeting an ancestor rejected.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Session registered | Adapter PID stored as session root | Agent binary stored alongside root | `acpHarnesses.ts:91-99`, `chatAgentBridge.ts:215-220` |
| S2 | Close all ports, agent owns a listener | Listener offered, tree-kill ends session | Listener filtered from list, session alive | red test "does not offer an agent-owned listener" |
| S3 | Stale port entry in UI | Recheck skipped, guard bypassed | Live tree recheck rejects the kill | red test "refuses an agent-owned listener" |
| S4 | Agent's child dev server | Killed | Killed — protection stops at the agent | `port-manager.test.ts:374-1032` |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: two new tests failed before the fix.
- `bun test packages/port-scanner/src/port-manager.test.ts` — 50 pass, 0 fail.
- `bun test packages/port-scanner` — 112 pass, 0 fail.
- `bun test packages/host-service/src/chat-v3` — 100 pass, 0 fail.
- `bun run typecheck` — 42/42. `bun run lint` — exit 0.

## Named gaps

- No live ACP desktop reproduction. Tests use a synthetic adapter → agent →
  server tree; Kitenite also records the live repro as unverified.
- Process-name matching is a fallback identity check. Renamed binaries and
  custom agents evade it; the PID must also sit in the chat session tree.
- Windows behavior was not verified on this Mac.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/paradev/paradev-9683.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
