# penpot #12492 — review: opt-in MCP JSON replies + bounded shutdown

Upstream: https://github.com/penpot/penpot/pull/12492
Target repo: penpot/penpot · Area: MCP server (`mcp/packages/server`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/12492 — open, base `develop`, head `fix/mcp-2.18-json-response`, +212/−8 in 3 files
- Spec: https://github.com/penpot/penpot/issues/12497 — "Remote MCP SSE reply loss leaves mutation outcome unknown after tool completion" (labels: needs info, self hosted, IOP MCP, community contribution; no milestone)
- Local diff: `/tmp/pr12492.diff` (279 lines)
- Posted review: `gh pr review 12492 --comment --body-file` as `stussysenik`, review id 5967773075, confirmed via `GET /pulls/12492/reviews`

## What the PR does

Adds an opt-in `PENPOT_MCP_JSON_RESPONSE=true` mode: legacy-protocol POST calls get a correlated
JSON reply (`responseMode: "json"` for modern calls, a per-request `NodeStreamableHTTPServerTransport`
with `enableJsonResponse: true` for legacy), so a dropped SSE stream cannot leave a mutation outcome
unknown. Also bounds shutdown: `closeAllConnections()`, rejects pending plugin tasks, closes JSON
transports, then the handler/HTTP bridge. Defaults to SSE when the flag is absent or `"false"`.

## Review verdict

Three spec findings and three standards findings plus judgement calls, posted as a COMMENTED review.
No data-corruption defect claimed beyond the shutdown-ordering issue.

Spec:

1. Shutdown ordering — `closeAllConnections()` (PenpotMcpServer.ts:250) runs before `pluginBridge.close()`
   rejects pending tasks (PluginBridge.ts:267-269), so the "outcome may be unknown" error has no socket
   to travel on; client still sees the dropped-connection symptom the issue targets. Reject/flush before
   destroying sockets.
2. `JsonResponse.test.ts:115-121` swallows fetch failure with `() => undefined`, so a silent socket drop
   passes the "shutdown cannot report success" assertion — the test cannot detect finding #1.
3. Default-path shutdown changed for every deployment (SSE default included); confirm intended, call out
   in PR body.

Standards:

1. `JsonResponse.test.ts:34` — if-block without braces (mem:mcp/core).
2. `JsonResponse.test.ts:123` — one-sentence block comment starts capital (mem:mcp/core).
3. `PENPOT_MCP_JSON_RESPONSE` operator flag absent from `mcp/README.md:292-295` env table.

Judgement calls: private-state assertions via `as any`, duplicated env fixture across both loops,
`protocol === "2026-07-28"` branched three times in the `post` helper.

Verified good: SSE default preserved (flag absent/false test), id echoed and concrete result for both
protocols, alice/bob userToken isolation over 100 POSTs inside `sessionContext.run`, no false claim to
fix plugin-absence/heartbeat issues. SDK exports and versions could not be checked locally (no SDK
node_modules); CI would catch.

## Verification limit

Diff-only review. No local SDK node_modules, so `isLegacyRequest` / `NodeStreamableHTTPServerTransport` /
`toWebRequest` / `responseMode` exports and behavior were not compiled; flagged as CI-verifiable.

## Activity

- 2026-11-19 — Read the full 279-line diff, mined issue #12497 and penpot MCP standards, ran two parallel
  code-review sub-agents (Standards + Spec), re-read the diff to confirm exact hunks, and posted a
  6-item COMMENTED review plus judgement calls on PR #12492. No code, no fork branch, no merge.
