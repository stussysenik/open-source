# penpot #12494 — review: configurable MCP heartbeat stale threshold

Upstream: https://github.com/penpot/penpot/pull/12494
Target repo: penpot/penpot · Area: MCP server (`mcp/packages/server`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/12494 — open, base `develop`, head `mcp-heartbeat-stale-ms`, +85/−5 in 6 files
- Specs: https://github.com/penpot/penpot/issues/11885 (headline, "MCP keeps disconnecting when the Penpot tab is not focused"),
  https://github.com/penpot/penpot/issues/10323 (already fixed in 2.18.0 by PR #10392)
- Local diff: `/tmp/pr12494.diff` (196 lines)
- Posted review: `gh pr review 12494 --comment --body-file` as `stussysenik`, review id 5967800464, confirmed via `GET /pulls/12494/reviews`

## What the PR does

Adds `PENPOT_MCP_HEARTBEAT_STALE_MS`: a positive value overrides `HEARTBEAT_STALE_THRESHOLD_MS` (30000) used
by `assertPluginResponsive`; unset/empty/invalid/zero/negative keep the default. New static
`PenpotMcpServer.heartbeatStaleMs(env)` parses it; the value is passed as a new optional 5th
`PluginBridge` constructor arg. Unit and real-WebSocket tests cover default/override/fallback.
Env table and CHANGES.md updated.

## Review verdict

One hard standards violation and three spec findings, posted as a COMMENTED review.

Standards:

1. HARD — `CHANGES.md` edited manually. CONTRIBUTING.md:272-275: "The changelog is updated automatically as
   part of the release process. Contributors should not modify CHANGES.md manually in their pull requests."
   Verified via `gh api .../contents/CONTRIBUTING.md?ref=develop`.
2. Judgement calls: `parseInt` accepts trailing junk ("600000abc" → 600000) so "non-numeric falls back" is
   partial; config parsing split between inline tool-timeout `parseInt` and new static helper; 5th positional
   constructor param (data clump); test reaches into `connectionsBySocket` via `as any` with magic `0`/`5`.

Spec:

1. The knob does not address #11885's reported failure. That issue's exact error is thrown by the
   `if (state.frozen)` branch of `assertPluginResponsive` (PluginBridge.ts:57-62), which ignores
   `staleThresholdMs`; `frozen` is set by an explicit plugin "freeze" message (lines 191-196), not heartbeat age.
   The threshold only governs the sibling no-heartbeat branch (64-71). Verified against the fork's
   `mcp/packages/server/src/PluginBridge.ts`. The knob does fix the separate "no heartbeat for 159–555 s"
   false refusals the submitter's team hit; scope the PR to that symptom.
2. Closing #10323 is wrong — already fixed by #10392 in milestone 2.18.0, body says this PR does not change
   that fix. Align closing reference with `Refs #11885` in the body.
3. A high override reintroduces #10323's hang: stale check stops firing, so a frozen tab's task waits for
   `PENPOT_MCP_TOOL_TIMEOUT_S` (default 120 s). "Does not change the fix" holds only at the default.

Verified good: defaults identical when unset (env parser and constructor default both fall back to the constant),
override threaded correctly end-to-end, tests cover default/override/fallback, env table row added.

## Verification limit

Diff-only review, plus direct reads of penpot `develop` CONTRIBUTING.md and the fork's `PluginBridge.ts`.
No MCP node_modules locally, so tests were not run; CI would catch.

## Activity

- 2026-11-19 — Read the full 196-line diff, mined issues #11885/#10323 and penpot standards, ran two parallel
  code-review sub-agents (Standards + Spec), verified the CHANGES.md rule and the `frozen`-branch claim against
  source, and posted a 4-finding COMMENTED review on PR #12494. No code, no fork branch, no merge.
