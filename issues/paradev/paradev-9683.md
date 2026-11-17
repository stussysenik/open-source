# Paradev #9683 — Close all ports kills chat sessions

- Issue: https://github.com/ParadevAI/Paradev/issues/9683
- State: open, `bug`, created 2026-11-12, author `distroinfinity`
- Signal: Kitenite commented 2026-11-12 with a detailed brief headed
  "Additional technical context for whoever picks this up".
  Superseded 2026-11-17: claimed upstream (see activity log).

## Problem

Clicking "Close all ports" in the sidebar kills local dev servers and also
kills Claude/Codex chat sessions. Sessions need `--resume` afterwards.

## Root-cause hypothesis (from Kitenite, not confirmed)

`onSpawn` in `acpHarnesses.ts:50` reports the ACP adapter PID to
`chatAgentBridge.spawned()` → `portManager.upsertSession()`. For ACP harnesses
the registered PID can be the adapter while the real agent CLI is a descendant.
`PortManager.killPort()` guards only the registered root PID, so a listener
owned by the agent passes the guard and `treeKillWithEscalation()` ends the
session. Desired: preserve adapter and agent, close their child dev servers.

## Code map (read 2026-11-16)

- `packages/port-scanner/src/port-manager.ts:617-719` — `killPort()` guard;
  also the scanning path that must filter protected listeners. 720 lines.
- `packages/host-service/src/ports/tree-kill.ts` — tree kill, SIGTERM then
  SIGKILL after 2s. 121 lines.
- `packages/host-service/src/trpc/router/ports/ports.ts` — `ports.kill` router.
  115 lines.
- `packages/host-service/src/chat-v3/acpHarnesses.ts:50` — `onSpawn` adapter PID.
- `packages/host-service/src/chat-v3/chatAgentBridge.ts:211-220` — session PID
  registration.
- `packages/shared/src/builtin-terminal-agents.ts` — existing agent list to
  reuse rather than maintaining a second one.
- `packages/port-scanner/src/port-manager.test.ts:374-1032` — existing killPort
  tests; add coverage here.

## Scope estimate

Six to eight files, several hundred lines including tests. This is a build,
not a tiny fix. Our three-file ceiling was set for #9271 and does not apply.

Required behavior from the brief:

1. Identify the real agent PID from launch/lifecycle info; use executable
   matching only as a fallback, reusing the shared agent list.
2. Protect agent processes and their ancestors while allowing child servers to
   close. Do not protect the whole chat tree.
3. Filter protected listeners during scanning and recheck immediately before
   killing, so stale UI entries cannot bypass the guard.
4. Test adapter → agent → tool/server tree: agent survives, server closes,
   stale request targeting an ancestor is rejected.

## Risks

- No confirmed live reproduction. Kitenite says "The real desktop reproduction
  has not been verified in this investigation." A synthetic test tree proves
  the guard, not the reporter's exact process tree.
- Cross-platform: a Unix `ps` implementation gives no equivalent protection on
  Windows. Cannot verify Windows on this Mac.
- Executable matching is heuristic: renamed binaries and custom agents evade it.

## Phase 1 — root cause (2026-11-16)

Chain traced end to end, no source edited:

1. `DashboardSidebarPortsChip.tsx:37-51` — `handleCloseAll` → `killPorts(ports)`.
2. `usePortKillActions.ts:66-99` → `killPortTarget` → `ports.kill` mutation.
3. `packages/host-service/src/trpc/router/ports/ports.ts:102-114` →
   `portManager.killPort(input)`.
4. `acpHarnesses.ts:91-99` — adapter-backed harnesses spawn
   `process.execPath` with the adapter entry, and put the real agent path in
   `[executableEnv]` (`CLAUDE_CODE_EXECUTABLE`, `CODEX_PATH`, `PI_ACP_PI_COMMAND`).
5. `packages/chat-runtime/src/harness/acp/acpAdapter.ts:983` — `onSpawn` reports
   `transport.pid`, which is the adapter process PID, not the agent's.
6. `chatAgentBridge.ts:215-220` — that PID goes to `portManager.upsertSession()`.
7. `port-manager.ts:677-693` — `roots` are the registered session PIDs; a
   listener PID that is a descendant passes the root guard and the tree check,
   then `killFn` tree-kills it. That ends the chat session.

Affected harnesses are the adapter-backed ones: `claude-acp`, `codex-acp`,
`pi-acp`. `gemini-acp` has no adapter — its transport PID is the agent itself.

Live reproduction gap: the dev Electron app is not running; CDP on 9333 refused
the connection. Claude and Codex CLIs are installed, so a live ACP repro is
possible after restarting the app, but it needs a chat session plus a dev
server. Kitenite also records the real desktop reproduction as unverified.

Verdict: root cause is structurally confirmed in code. The live repro remains
an evidence gap and is named as such.

## Implementation (2026-11-16)

- Commit `b47c70fbc` `fix(ports): protect agent listeners` on local branch
  `fix/chat-port-agent-guard`, based on pristine `db5c02dd6`. No push, no PR.
- `port-manager.ts`: sessions carry an optional `agentBinary`. Scanning drops
  listeners whose process name matches that binary, so an agent-owned port is
  never offered in "Close all ports". `killPort()` rechecks protection against
  the live process tree so a stale UI entry cannot bypass the guard. Child dev
  servers of the agent stay killable.
- `chatAgentBridge.ts`: chat registrations pass the agent id as `agentBinary`.
- Three files, 130 insertions, 4 deletions.

### Red → green

- Red first: "refuses an agent-owned listener but kills that agent's child
  server" and "does not offer an agent-owned listener as a closeable port"
  failed before the fix.
- `bun test packages/port-scanner/src/port-manager.test.ts` — 50 pass, 0 fail.
- `bun test packages/port-scanner` — 112 pass, 0 fail.
- `bun test packages/host-service/src/chat-v3` — 100 pass, 0 fail.
- `bun run typecheck` — 42/42 tasks. `bun run lint` — exit 0.

### Limitations named in the PR

- The live ACP reproduction is still unverified. The tests use a synthetic
  adapter → agent → server tree.
- Process-name matching is a fallback identity check. Renamed binaries and
  custom agents can evade it; the PID must also be in the chat session tree.
- Windows behavior was not verified on this Mac.

## Next step

Attempt the live repro once in the dev desktop app: ACP chat session plus local
server, then "Close all ports" with a real click. If reproduction is not
possible, implement the abstract guard from the brief with synthetic-tree tests
and name the gap in the PR body.

No fork branch, push or PR. Owner gate applies.

## Activity

- 2026-11-17 — pravinireri commented on the issue 2026-11-16T23:23
  ("I'd like to take this one") and opened PR #9850 2026-11-16T23:23
  (`fix(port-scanner): do not list or close ports that an agent process owns`,
  "Fixes #9683"). Verified against all 739 open PRs (title/body map).
  The local `fix/chat-port-agent-guard` branch duplicates it; do not publish.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Closed, not taken (superseded 2026-11-17 — claimed upstream; see activity log).
