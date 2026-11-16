# Scenarios — Paradev #9683

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Session registration records the wrong PID

**Setup:** A `claude-acp` chat session is running. The adapter is a Node child
of host-service; the real Claude CLI is a descendant of the adapter.

**Steps**

1. `acpHarnesses.ts:91-99` spawns `process.execPath` with the adapter entry.
2. The real agent path is passed in `[executableEnv]` — here
   `CLAUDE_CODE_EXECUTABLE`.
3. `acpAdapter.ts:983` calls `onSpawn` with `transport.pid` (the adapter PID).
4. `chatAgentBridge.ts:215-220` calls `portManager.upsertSession()` with that PID.

**Before:** The session root is the adapter PID. The agent binary is nowhere in
the session record, so no later guard can identify an agent-owned listener.

**After:** `upsertSession` also stores `agentBinary` from
`CLAUDE_CODE_EXECUTABLE`. The adapter PID stays the root; the agent identity is
carried beside it.

**Evidence:** `acpHarnesses.ts:91-99`, `acpAdapter.ts:983`,
`chatAgentBridge.ts:215-220`.

## S2 — Close all ports with an agent-owned listener

**Setup:** The chat agent has spawned a dev server that listens on a port.
`PortManager` knows about that listener from its scan.

**Steps**

1. User clicks the ports chip in the sidebar.
   (`DashboardSidebarPortsChip.tsx:37-51`)
2. `handleCloseAll` calls `killPorts(ports)` → `killPortTarget` → `ports.kill`.
3. `ports.ts:102-114` calls `portManager.killPort(input)`.
4. The scan lists the agent's dev-server port as closeable.

**Before:** The listener is offered in the list. Killing it walks the process
tree, reaches the agent, and `treeKillWithEscalation()` ends the chat session.
The user must run `--resume`.

**After:** Scanning drops any listener whose process name matches a registered
session's `agentBinary`. The agent-owned port never appears in the list, so no
kill request is generated for it. The chat session stays alive.

**Evidence:** red test "does not offer an agent-owned listener as a closeable
port" — failed before the fix, passes after.

## S3 — Stale UI entry targeting an ancestor

**Setup:** The port list was rendered before the agent changed its process tree.
The UI still holds a port entry that now belongs to the agent itself.

**Steps**

1. A kill request arrives with a stale target PID.
2. `killPort()` checks its `roots` guard against the registered session PIDs.
3. The stale PID is a descendant of a root, so the first guard passes.
4. Before the fix, `killFn` runs immediately after that check.

**Before:** The stale entry bypasses the guard and the agent is tree-killed.

**After:** `killPort()` rechecks protection against the **live** process tree
immediately before `killFn`. If the target resolves to the agent binary or one
of its ancestors, the kill is refused.

**Evidence:** red test "refuses an agent-owned listener but kills that agent's
child server" — failed before the fix, passes after.

## S4 — The agent's child dev server must still die

**Setup:** The chat agent owns a Vite dev server. This is the port the user
actually wanted to close.

**Steps**

1. User selects that dev-server port in **Close all ports**.
2. `killPort()` runs its protection recheck.
3. The target's process name is `node` / `vite`, not the agent binary.

**Before:** Killed. Correct behavior.

**After:** Killed. Protection stops at the agent process; descendants that are
not the agent remain killable. This is the guard against over-protection —
protecting the whole chat tree would leave the original bug's dev servers alive.

**Evidence:** `port-manager.test.ts:374-1032`; both red tests assert the child
server is still killed.

## Boundaries

- Harnesses in scope: `claude-acp`, `codex-acp`, `pi-acp`. `gemini-acp` has no
  adapter, so its transport PID is the agent itself and it is unaffected.
- Process-name matching is a fallback, not an identity proof. Renamed binaries
  and custom agents are not covered; the PID must also be in the chat session
  tree.
- Windows behavior is unverified on this Mac.
- No live ACP desktop reproduction was performed. The evidence is a synthetic
  adapter → agent → server tree in unit tests.
