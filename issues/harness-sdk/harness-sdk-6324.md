# harness-sdk #6324 — TS offload pass that throws leaves consecutive same-role messages

Status: published 2026-11-24 as PR
https://github.com/strands-agents/harness-sdk/pull/6512 on owner yes — branch
`fix/offload-alternation-repair`, commit `bf717c8`, base `main`. No issue comment
or review reply.
Issue: https://github.com/strands-agents/harness-sdk/issues/6324
Repo: `strands-agents/harness-sdk`, base `main` `4a7f065`. Clone
`~/Desktop/harness-sdk`, local identity `stussysenik`. Filed by
`strandly-the-agent` at `lizradway`'s request; `## Human Overview` in the issue
is intentionally blank per `team/AI_USAGE_POLICY.md`. Labels: `bug`,
`area-context`, `typescript`, `P2`.

## Root cause

`BaseOffloadStrategy.apply` in
`strands-ts/src/context-manager/strategies/offload/base.ts:124-126` calls
`repairAlternation` only after `_applyPerMessage` returns normally. With two or
more removable runs, a throw between them (`countTokens` rejecting on the second
run while sizing the marker) leaves the first run already removed and its marker
appended. The strategy catch logs "strategy failed, continuing" and the model
call proceeds with a gap — two assistant messages in a row, which providers
reject.

Python already runs the repair in a `finally` since #6101
(`strands-py/src/strands/_context_manager/strategies/offload/base.py:190-197`).
TypeScript never ported it. Python's other difference (stashing a removed run
before splicing it out) is optional here: `stashRemoved` swallows a failed write,
so splice order is not a failure source in TypeScript.

## Repro

Faithful assertion test at
`strands-ts/src/context-manager/strategies/__tests__/offload-strategy.test.ts`:

- a pinned middle message splits the removable set into two runs
- `countTokens` throws when `sized.length >= 2`, so the failure lands between runs
- `await expect(...).rejects.toThrow('CountTokens throttled')`, then assert the
  surviving roles still alternate

RED before fix: two consecutive assistants after the throw — the same
`user assistant user assistant user assistant assistant user` shape the issue
reports.

## Fix

`apply` now wraps `_applyPerMessage` in `try/finally` and calls
`repairAlternation` in the `finally` (9 insertions / 3 deletions in source):

```ts
try {
  return await this._applyPerMessage(context)
} finally {
  // A failed or cancelled pass can leave a gap mid-removal; the next request would send the history with it.
  repairAlternation(context.messages)
}
```

The old `if (acted)` guard is dropped: `repairAlternation` is a no-op when
nothing was removed, so an unconditional call is safe and also covers a
cancelled pass.

## Gates on the exact tree

- focused RED → GREEN, then full file 197/197
- `npm test` — 7065 passed / 8 skipped (7073)
- `npm run type-check` — exit 0
- `npm run lint` — exit 0
- `npm run format:check` — exit 0

## Publishing

Blocked on explicit owner yes in the publishing turn. On yes: create
`stussysenik/harness-sdk` fork, push `fix/offload-alternation-repair` and read the
tip back, open PR against `main` using the target template. Leave `## Human
Overview` for the human — never fill it (AI policy). Title shape from mined
conventions: `fix(context-manager): repair failed passes`. Note #6101 as the
Python precedent. Conventions: `docs/harness-sdk-conventions.md`; verbatim
evidence: `docs/research/2026-11-24-harness-sdk-merged-prs.md`.
