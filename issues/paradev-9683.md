# Paradev #9683 — Close all ports kills chat sessions

- Issue: https://github.com/ParadevAI/Paradev/issues/9683
- State: open, `bug`, created 2026-11-12, author `distroinfinity`
- Signal: Kitenite commented 2026-11-12 with a detailed brief headed
  "Additional technical context for whoever picks this up". No open PR, no
  cross-referenced PR, unassigned. Strongest acceptance signal found so far.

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

## Next step

Attempt the live repro once in the dev desktop app: ACP chat session plus local
server, then "Close all ports" with a real click. If reproduction is not
possible, implement the abstract guard from the brief with synthetic-tree tests
and name the gap in the PR body.

No fork branch, push or PR. Owner gate applies.
