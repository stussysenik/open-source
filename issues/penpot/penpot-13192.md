# penpot #13192 — review: MCP connection survives profile reload

Upstream: https://github.com/penpot/penpot/pull/13192
Target repo: penpot/penpot · Area: MCP controller (`mcp.cljs`) · Action: review only
Status: COMMENT review posted 2026-11-20 after owner yes; verified on `GET /pulls/13192/reviews`

## Links

- PR: https://github.com/penpot/penpot/pull/13192 — open, base `staging`, head
  `Alotor/penpot:issue-13128@3472fa68a7d`, +25/−1 in 2 files
- Closes: https://github.com/penpot/penpot/issues/13128 —
  `MCP connection started from the dashboard drops when returning from a new file on accounts
  that enabled MCP in the same session`, 2.20.0 preproduction
- Local diff: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr13192.diff`
  (48 lines)
- Reviews at time of read: none

## What the PR does

`mcp.cljs:376` changes `(rxo/distinct-contiguous)` to `(rxo/distinct-contiguous =)` on the
stream of profile ids that drives `switch-map`/`init`. The default RxJS
`distinctUntilChanged` comparator is `===`, so two equal UUIDs held in distinct objects both
pass and re-run MCP init; the `=` comparator makes them dedupe by value.

Adds `test-initialize-ignores-reloaded-profile` in `workspace_mcp_test.cljs`: builds `id`
and `reloaded` with the same string, asserts `not identical?`, pushes two `set-profile`
events and asserts exactly one `:app.main.data.workspace.mcp/init` event.

## Findings

No blocking finding. Every claim in the PR description checks out against source:

- `mcp.cljs:371-388` confirms the id stream feeds `switch-map` → `init`, so a duplicate id
  emission does restart the plugin and drop the connection.
- `beicon.v2.operators/distinct-contiguous` (v2.3 `df7058a`, `operators.cljs:260-267`) maps
  `([comparator-fn] (rx/distinctUntilChanged #(comparator-fn %1 %2)))`. No-arg uses
  `rx/distinctUntilChanged` (RxJS `===`), so the fix is the minimal correct arity.
- `app.common.uuid/uuid` (`uuid.cljc:26-31`) creates `cljs.core.UUID`, which implements
  `IEquiv` by value; `(= id reloaded)` is true for equal strings, so `=` dedupes them.
- The test is a real regression test: reverting `:376` to no-arg makes the second profile
  emit a second `init` and fails the `= [:app.main.data.workspace.mcp/init]` assertion.

Non-blocking FYI: the issue's own text floats an unconfirmed `:mcp/enable` broadcast as the
cause. The identity-vs-value reload path in this PR explains the reported new-vs-existing
account split better (a new account writes `workspace-visited` on first visit, reloading the
profile), so the chosen root cause is defensible; worth a line in the PR body for reviewers
coming from the issue.

## Verdict

`1 PASS — the id stream reaches switch-map/init so duplicate equal ids do restart MCP — mcp.cljs:371-388`

`2 PASS — = dedupes equal cljs.core.UUID instances that === keeps — uuid.cljc:26-31, beicon operators.cljs:260-267`

`3 PASS — regression test fails when the comparator is removed — workspace_mcp_test.cljs:48-70`

## Verification limit

Diff-only review. Source reads came from raw `develop` (`mcp.cljs`) and the beicon v2.3
tagged source via `curl`; no ClojureScript toolchain locally, so nothing was built or run.
No fork branch and no code changed.

## Activity

- 2026-11-20 — Read the full 48-line diff; verified the `distinct-contiguous` comparator
  arities against beicon v2.3 `df7058a`, value equality of `cljs.core.UUID` against
  `app/common/uuid.cljc`, and the scope logic in `mcp.cljs:371-388`; wrote this record.
  No code, no fork branch, no review posted.
- 2026-11-20 — Owner yes; posted the COMMENT review via `gh pr review 13192 --repo penpot/penpot --comment --body-file`. Verified `stussysenik COMMENTED` at `2026-11-20T02:02:18Z` on `GET /repos/penpot/penpot/pulls/13192/reviews`. Supersedes the hold above. No code, no commit, no push.
