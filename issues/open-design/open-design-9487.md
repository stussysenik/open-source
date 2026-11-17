# Open Design #9487 — GET /api/runs rebuilds every strategy projection on every poll

Status: implemented locally, not pushed. Branch
`fix/runs-status-strategy-cache` at `3f8b1e8` (on top of `main` `0701042`),
commit `perf(daemon): memoize settled strategy reads`, 2 files +299/−5.
No PR opened; #9487 stays open.
Opened upstream: 2026-11-16 by QzMicro (measure-only report, 0.27.1, arm64 NAS).
Record created: 2026-11-17.

## Links

- Issue: https://github.com/nexu-io/open-design/issues/9487
- Local clone: `~/Desktop/open-design`, branch `fix/runs-status-strategy-cache`
- Sibling: #9488 (per-run cost on `GET /api/runs/:id`) — not in this PR
- #9503 (Windows startup CPU) overlaps this route; maintainer may fold
- Process and review gates: `docs/process.md`

## Problem

Every 4 seconds the web app polls `GET /api/runs?projectId=<id>`; on any
project with strategy-task runs the daemon re-derives each settled task's
projection on every poll — measured ~50 ms per strategy-task run per poll
(1.57 s for 30, 0.12–0.18 s for 0). The telemetry read is a constant
`metrics_consent_off` payload in the common case and is still re-read three
times per run per poll.

## Root cause

`statusWithStrategyTask` (`apps/daemon/src/routes/runs.ts`) recomputed, per
read and per run:

- `projectStrategyTask` → `projectTaskDisplay` — a JOIN over
  `strategy_task_executions`/`strategy_task_runs` plus JSON parsing;
- `ctx.telemetry.taskTelemetryForRun` — `getStrategyTaskExecutionByRunId`
  + `readDeliveryRow` + `traceReceipts.read`, three reads;
even when the task stopped changing, because all inputs are gated by the
persisted `strategy_task_executions.revision` (timing writes bump it in the
same transaction as the timing write).

## Change

- `apps/daemon/src/routes/runs.ts` — memoize the projection+telemetry pair
  per `(taskExecutionId, revision, runId)`, terminal tasks only
  (`completed`/`blocked`/`canceled`), bounded FIFO at 500 entries. Running
  tasks are never cached — their elapsed display must keep advancing.
  A revision bump re-projects; `deliverableValid` passes through the
  existing early-return, unchanged.
- `apps/daemon/tests/runs-settled-strategy-projection-cache.test.ts` — new
  regression coverage: repeat reads and repeat list polls do not re-read
  telemetry for a settled task; a running task is never cached; a settlement
  revision re-projects fresh and then caches.

Deliberately out of scope (separate concerns, same issue): a `limit`/`since`
bound on the list, the unindexed `messages.role`/`created_at` assistant-message
scan feeding `awaitingInput*`, and #9488's per-run projection cost.

## Verification

- Red first: 2 failures on the unpatched handler —
  `expected "vi.fn()" to be called 1 times, but got 2 times` (repeat read),
  `expected "vi.fn()" to be called 3 times, but got 4 times` (post-settle cached read).
- Green: 2/2 after the fix.
- Adjacent suites: 10 files / 57 tests pass (cold-projection, its boundaries,
  awaiting-input, project-status, active-count, failure-detail, reconnect,
  cancel-owned-runs).
- `pnpm typecheck` exit 0; `pnpm guard` exit 0.
- Full daemon suite not run locally (timeouts); CI is the arbiter once pushed.
- Hardware measurements are QzMicro's; not independently reproduced here.

## Publishing checklist

- Not pushed; no PR. Needs owner yes, then branch push + PR referencing
  #9487 (no `Fixes`).
- Verify against Looper (nettee) review before merge; expect the cache-key
  question (why not run.updatedAt) — answer: `setDeliverableValidation`
  mutates the run without bumping `updatedAt`, and settlement revisions do
  not imply a run write.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 4 — Publish (implemented + verified locally 2026-11-17 at 3f8b1e8; PR not opened; publishing is owner-gated).
