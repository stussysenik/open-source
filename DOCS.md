# Developer's Board

## Active

- software-mansion/react-native-svg PR #3137 published 2026-11-26 against
  `main`: never-drawn `RenderableView` clears parent caches before the early
  return, so an Android `ClipPath` rebuilds when its child `Rect` changes.
  RED 1 → GREEN 0 structural repro, `yarn test` (lint + tsc) exit 0;
  spotless red on clean `main` too; no device or Gradle run — body says so.
  OPEN, `BLOCKED`, head `cac7f8e`. Record:
  `issues/react-native-svg/react-native-svg-3067.md`.

- bluesky-social/social-app recon 2026-11-24 — mined 30 merged PRs + 10 review threads; repo is merge-hostile to drive-bys, wants issue discussion before a PR. Six candidate issues triaged and all disqualified for a local fix (#12086 fixed on main, #12487 misdiagnosed, #11862 SDK-owned, #12038 backend-owned, #12050/#11793 device-only). No viable lane yet; no clone, fork, PR or issue comment. Records: `docs/bluesky-social-app-conventions.md`, `docs/research/2026-11-24-bluesky-social-app-merged-prs.md`. [ ]

- harness-sdk recon 2026-11-24 — mined 30 merged PRs + 10 review threads; 8 unclaimed candidates, top picks #6334 (py AgentSkills duplicate `<available_skills>` block) and #6321 (TS offload empty tool result → dangling ref). Alternative set: #6429, #6402, #6324, #6335, #6323. Awaiting owner pick; no clone, fork, PR or issue comment. Records: `docs/harness-sdk-conventions.md`, `docs/research/2026-11-24-harness-sdk-merged-prs.md`. [ ] [superseded by the 2026-11-24 "Yes do these too!" below]
- harness-sdk #6321 fixed locally 2026-11-24 — `_isOffloadable` now skips empty `ToolResultBlock.content` (mirrors Python #6101); RED 2 → GREEN 2, full unit 7066 passed, type-check/lint/format exit 0. Commit `9da1dc9` on `fix/offload-empty-tool-result`, identity `stussysenik`. Published on owner yes 2026-11-24 as PR #6511 (https://github.com/strands-agents/harness-sdk/pull/6511), fork branch pushed and verified, read back OPEN on `main`. No issue comment or review reply. Record: `issues/harness-sdk/harness-sdk-6321.md`. [x]
- harness-sdk #6334 next 2026-11-24 — py `AgentSkills` re-injects `<available_skills>` after state resets; has a competing claimant `ishtiaq-ahmed-dev`, surface before any publishing. [ ]
- harness-sdk #6324 fixed locally 2026-11-24 — TS offload pass now repairs alternation in a `finally`, so a thrown/cancelled pass still leaves a provider-acceptable history (mirrors Python #6101). RED two consecutive assistants → GREEN, full file 197/197; full unit 7065 passed / 8 skipped, type-check/lint/format exit 0. Commit `bf717c8` on `fix/offload-alternation-repair`, identity `stussysenik`. Published on owner yes 2026-11-24 as PR #6512 (https://github.com/strands-agents/harness-sdk/pull/6512), fork branch pushed and verified, read back OPEN on `main`. No issue comment or review reply. Record: `issues/harness-sdk/harness-sdk-6324.md`. [x]
- harness-sdk #6335 fixed locally 2026-11-24 — TS `AgentSkills` now inserts URL skills in source order after all fetches and sorts parent directories by code unit, so `<available_skills>` is stable across process starts. Two RED repros (reverse fetch completion, inverted locale collation) → GREEN 41/41; full unit 7066 passed / 8 skipped, type-check/lint/format exit 0. Commit `c14ebb6` on `fix/skills-deterministic-order`, identity `stussysenik`. Published on owner yes 2026-11-24 as PR #6513 (https://github.com/strands-agents/harness-sdk/pull/6513), fork branch pushed and verified, read back OPEN on `main`. No issue comment or review reply. Record: `issues/harness-sdk/harness-sdk-6335.md`. [x]
- harness-sdk #6429 skipped 2026-11-24 — active claimant `jjohnnystwsss` proposed the same per-tool-call-ID tracer fix and awaits maintainer scope confirmation; consistent with the #6334 skip. No work, no issue comment. [x]
- Penpot review outcome matrix 2026-11-20 — all 13 unsolicited reviews assessed against author replies and post-review commits; 4 got an attributable response, 8 none, all 13 still open. Decision: leave untouched, no further engagement. Record: `docs/reviews/2026-11-20-penpot-review-decision-matrix.md`. [x]
- Owner correction 2026-11-20 — Penpot is a no-review target: no reviews, comments or replies on others' PRs; work stays on our PRs. #13159 body cleaned, #13208/#13209 bodies already short. Unsolicited reviews are repo-dependent, never a default. Record: `tasks/lessons.md`. [x]
- DROP 2026-11-20 — TypeGPU #2821 closed elsewhere by owner; diagnosis-only handoff at `issues/typegpu/typegpu-2821.md`, no PR, no review reply.
- penpot review-only batch 2026-11-20 — analysed #13189/#12166/#12658 diff-only, one record each plus draft bodies under `docs/reviews/2026-11-20-penpot-review-batch.md`; #13189 COMMENT review posted after owner yes and verified on the reviews API; #12166/#12658 left unposted (both already carry EvaMarco CHANGES_REQUESTED). No code, commit or push. Records: `issues/penpot/penpot-13189.md`, `penpot-12166.md`, `penpot-12658.md`. [x]

- oxcaml lane PAUSED 2026-11-19 — removed the local 12G clone `/Users/senik/Desktop/oxcaml/` to free disk. PR `oxcaml/oxcaml#8185` stays OPEN/MERGEABLE and branch `fix/flambda2-switch-dedup` is pushed on the fork; nothing lost, re-clone to resume. Record: `issues/oxcaml/8111.md`. [ ]
- Self-found logfire SQL-escape CTE fix local 2026-11-19 — branch `fix/sql-escape-cte-count` off `origin/main` (`9aa221b0`); `db_statement_summary.py:outside_parentheses` now consumes backslash-escaped characters inside single-quoted SQL literals, so later CTEs are counted. RED 1 → GREEN 30, ruff/pyright clean. Local commit, publish held on owner yes. Record: `issues/logfire/logfire-sql-escape-cte.md`. [ ]
- Two self-found SDK bugs fixed locally, publish pending owner yes 2026-11-19 — logfire `truncate_sequence` small-limit guard (`e856aa0`, RED 8/GREEN 8) and langfuse-python `PromptCache.invalidate` prefix scope (`cc5d5f5`, RED 2/GREEN 2). Both verified with full-suite controls (no new failures), gates clean, commits as `stussysenik`. Body drafts and repros in the records; no fork push, PR, issue or reviewer reply. Records: `issues/logfire/logfire-truncate-sequence-short-limit.md`, `issues/langfuse/langfuse-python-prompt-cache-invalidate-prefix.md`. [ ]
- GOAL 2026-11-19 — "let's get more PRs done": two IREE PRs published this session (#25311 code, #25312 docs), both OPEN under review. Continue only with concrete, unclaimed, locally verifiable work; no goal tools in OpenCode, so the objective lives here. [ ]
- penpot #13113 published 2026-11-20 as PR `penpot/penpot#13208` (OPEN/MERGEABLE/non-draft, base `develop`): `addToken` invalid-value error now reports the token value instead of the raw resolver map, matching the `:value` setter. RED→GREEN, one regression test, two DCO-signed commits, branch `issue-13113` at `4c8da9deca` pushed and read back. No review replies. Record: `issues/penpot/penpot-13113.md`. [ ]
- penpot #13116 published 2026-11-20 as PR `penpot/penpot#13209` (OPEN/MERGEABLE/non-draft, base `develop`): `penpot.root.export()` now rejects the page root with a clear error instead of returning a 1x1 empty image (an outcome the issue accepts). RED→GREEN, one regression test, two DCO-signed commits, branch `issue-13116` at `d7810aa2bb` pushed and read back. No review replies. Record: `issues/penpot/penpot-13116.md`. [ ]
- logfire three-lane directive 2026-11-19 — owner asked to PR unclaimed core lanes #674, #801, #2769 from one fork, one branch each. Published two: #2769 → PR `pydantic/logfire#2835` (branch `fix/skip-pending-span-2769` @ `db8e1695`) and #674 → PR `#2838` (branch `feat/set-attributes-674` @ `f02f584b`), both OPEN/MERGEABLE, tips read back. #801 held on a public-API decision: maintainer said "we need to work on this ... opt-in, since it's a lot of data" and signalled they own the design; recommended opt-in `capture_args`/`capture_return` flags in the record. Records: `issues/logfire/logfire-2769-pending-span-suppression.md`, `logfire-674-set-attributes.md`, `logfire-801-autotrace-capture.md`. [ ]
- penpot #11809 reviewed 2026-11-19 (COMMENTED, no code): export selection with saved presets — core shortcut delivered, but body calls default shortcut and mixed-selection policy "proposed for maintainer discussion" while code ships both; mock-only single-server suffix test cannot verify the "suffix once" claim against exporter `assoc-file-name`; plus docstring, duplicated fallback and stale `.po` refs. Verified `:enabled true` is a transient UI flag, not a preset override. Diff-only review. Record: `issues/penpot/penpot-11809.md`. [ ]
- IREE #15487 published 2026-11-19 as PR `iree-org/iree#25312` (OPEN, un-merged): documented CPU model/feature selection, `host` resolution and `#hal.executable.target` inspection via `--compile-to=input` in the CPU deployment guide. Docs only; markdownlint exit 0; no site build locally. Branch `docs/cpu-target-features` from `origin/main`, commit `dda20f8`, pushed and read back. Record: `issues/iree/iree-15487.md`. [ ]
- penpot #11692 reviewed 2026-11-19 (COMMENTED, no code): preserve effective center stroke alignment — sound fix, verified `(get % :stroke-alignment :center)` in `bounds.cljc:135`, the flipped Taiga #7673 assertion on develop, `:inner` new-stroke default and all three `build-stroke-style-attrs` call sites; asked whether materializing `:center` into persisted data is intended and for one explicit-`:inner` color-path test. Diff-only review. Record: `issues/penpot/penpot-11692.md`. [ ]
- penpot #10668 reviewed 2026-11-19 (COMMENTED, no code): applyToken with omitted properties — HARD stale base (`CONFLICTING`/`DIRTY`, `develop@a006a12a`; `application.cljs` hunk targets refactored `apply-action` block, 20 of the diff's test names already on develop); `Fixes #9290` contradicts body's disclaimer and leaves the reported validation error unaddressed; `#js []`→defaults invented (docs say only "if omitted"); proxy switch also stops explicit-attribute toggling; "439 tests" counted on stale base. Idiomatic `with-meta`, compliant title, clean CHANGES.md. Diff-only review. Record: `issues/penpot/penpot-10668.md`. [ ]
- penpot #12626 reviewed 2026-11-19 (COMMENTED, no code): exporter zip flush race — two-phase sync (archiver end/close + finalize, out finish/close) sound, but title lacks emoji prefix, both tests thread `->` into promesa `fmap [f p]` so the rejection test passes vacuously, "physically flushed" overstates (no fsync), error path can hang (no zip-error→settle, `@failure` read only before `close-zip`), no valid RED repro. Diff-only review. Record: `issues/penpot/penpot-12626.md`. [ ]
- FOCUS 2026-11-19 — SUPERSEDES the langfuse + logfire focus lines below: owner picked `iree-org/iree` as the next target after the AI-policy check. Primary-source assessment in `targets/iree.md`: GO for docs/Python-bindings work, NO-GO for compiler work; main active (HEAD `8071457`, 2026-11-18), AI allowed with `Assisted-by:` disclosure, no PR template, DCO + pre-commit gates. Four unclaimed issues shortlisted; #18018 recommended first. No clone, fork, PR or issue comment. [ ]
- iree #20247 published 2026-11-19 as PR `iree-org/iree#25311` (OPEN, un-merged): added the missing `main` symbol to `iree.build.__main__` so the `iree-build` console script imports, with a regression test in `build_api`. RED exit 1 → GREEN exit 0 via stub repro; black/py_compile/bazel_to_cmake pass; full CTest not run locally (no built bindings). Fork created, branch pushed and read back. Record: `issues/iree/iree-20247.md`. [ ]
- penpot #12415 reviewed 2026-11-19 (COMMENTED, no code): recover stalled MCP WebSocket handshake for issue #11570, four findings — recovery on resume waits up to 30 s (resume/reconnect no-op on CONNECTING, frozen-tab timers paused), CLOSING/CLOSED socket with delayed onclose can wedge, fixed deadline can retire slow handshakes, one capital block-comment nit; affirmed honest `Refs` scoping and sound late-event/heartbeat guards. Diff-only review. Record: `issues/penpot/penpot-12415.md`. [ ]
- penpot #12494 reviewed 2026-11-19 (COMMENTED, no code): configurable MCP heartbeat threshold, four findings — manual CHANGES.md edit violates CONTRIBUTING.md, knob ignores #11885's `frozen`-branch failure, closing already-fixed #10323 wrong, high override reintroduces the hang; plus parseInt/judgement calls. Verified against source. Record: `issues/penpot/penpot-12494.md`. [ ]
- penpot #12492 reviewed 2026-11-19 (COMMENTED, no code): opt-in MCP JSON replies + bounded shutdown for issue #12497, six findings — shutdown ordering drops the unknown-outcome reply, shutdown test swallows fetch failure, default-path shutdown change needs confirming, two style nits, undocumented `PENPOT_MCP_JSON_RESPONSE` flag; plus private-state/duplication judgement calls. Diff-only review; no SDK node_modules locally. Record: `issues/penpot/penpot-12492.md`. [ ]
- FOCUS 2026-11-19 — SUPERSEDES the two-track langfuse + logfire lane pair below.
  Triage found no unclaimed, locally reproducible, in-scope bug in either repo:
  #20340 fixed on main (PR #1974), #1799 disproved by repro, #2706 hosted-only,
  #1516 upstream-blocked, #2549 → PR #2585 and #1737 → PR #2086 claimed. Both
  clones clean on `main`; no fork, PR or issue comment. langfuse #20456 stays open,
  blocked on a maintainer click (ping drafted, owner posts). Owner pick: `apache/arrow-rs`
  Rust entry (74.5h median, 9 help wanted, ICLA) or keep scanning logfire's 98
  feature issues. Record: `docs/research/2026-11-19-two-track-lane-triage.md`. [ ]
- FOCUS 2026-11-19 — defradb + riscv-boom assessed and rejected: both NO-GO under
  stop-loss (`targets/defradb.md`, `targets/riscv-boom.md`). Owner then directed
  continue on langfuse + logfire. Re-read of `docs/research/2026-11-19-two-track-lane-triage.md`
  shows both lanes were closed earlier today: #20340 fixed on main, #1799
  disproved by repro, #2706 hosted-server-only, #1516 upstream-blocked in
  Pydantic, #2549/#1737 PR-claimed. No agent-doable lane remains; owner pick
  stands (arrow-rs entry or deeper logfire feature scan). No clone, PR, comment
  or push to either target. [ ]
- FOCUS 2026-11-19 — SUPERSEDES the `good first issue` filter above: owner
  clarified the work need not be a starter issue, only helpful and core to the
  product. Scanning langfuse + logfire for unclaimed, maintainer-blessed core
  work (SDK/server correctness over docs/UI polish); two research agents in
  flight, no lane picked yet. [ ]
- penpot #12926 reviewed 2026-11-19 (COMMENTED, no code): read-only MCP
  `get_document` first milestone for issue #12760, eight findings — auditability,
  discovery concurrency signal, SSO fail-closed product call, unused `deleted_at`,
  collapsed error messages, triplicated query type, global 409 mapping, comment nit.
  Diff-only review; no Clojure toolchain locally. Record: `issues/penpot/penpot-12926.md`. [ ]
- oxcaml #8111 — PR #8185 open on `oxcaml/oxcaml:main` from
  `stussysenik:fix/flambda2-switch-dedup` @ `c5ab6dfc45` after owner
  authorization; read back OPEN, MERGEABLE, closes #8111. Harness RED→GREEN,
  two fexpr-dump tests, full flambda2 suite 209 passed / 0 failed; formatting
  clean under ocamlformat 0.29.0 and `80ch.sh` (full `@fmt` blocked by a
  pre-existing `simd/dune` duplicate rule). Next: maintainer review; no
  in-thread posting. Records: `issues/oxcaml/8111.md`,
  `docs/oxcaml-pr-conventions.md`. [ ]
- FOCUS 2026-11-19 — stay on penpot. The open-design #9536 exploration was a misread of "close more" and is withdrawn; no PR, comment or push touched that repo. penpot PR #13159 is open draft on `develop`; #13134 still `needs triage`, no milestone. [ ]
- FOCUS 2026-11-19 — SUPERSEDES the langfuse-sole line: owner expanded to two
  tracks, langfuse + `pydantic/logfire`. langfuse #20456 stays open and blocked on
  a maintainer click (ping drafted, owner posts); second langfuse lane is
  unclaimed #20340 `get_prompt(max_retries=0)` in `langfuse/langfuse-python`.
  logfire lane is unclaimed #2706 (OAuth EU-region resource points at US host);
  headline logfire bugs #2789/#2549/#2544/#2237/#2234 all have open PRs. Clone
  and mine conventions for both repos before code; no PR, merge or ping without
  owner yes. Plan: `tasks/plan.md`; record: `issues/langfuse/langfuse-20449.md`.
- penpot #13134 published 2026-11-19 as draft PR #13159 against `develop`:
  head `stussysenik:issue-13134` @ `0ed616d`, `verified: true`, MERGEABLE.
  `ErrorResponse` marks explicit plugin failures with `isError: true`;
  `Tool.executeAndReport` returns it instead of a plain `TextResponse`.
  RED 14 pass / 1 fail → GREEN 15/15; full server suite 130 pass / 0 fail;
  fmt/build/types clean; penpot commit validators 7/7. Draft skips the two
  milestone gates, MCP CI and commit checker; issue has no milestone and our
  token cannot set one. `Closes #13134` created the closing reference; the
  explicit `scripts/gh.py link-issue` call was denied for lack of permission.
  Mark ready once a maintainer milestones the issue.
  Record: `issues/penpot/penpot-13134.md`; conventions: `docs/penpot-conventions.md`.
- MERGE LOOP VERDICT 2026-11-18: no merge achieved. Live sweep of 39 open PRs
  across 14 target repos; every repo reports `viewerPermission: READ`, so no
  self-merge is possible and a merge requires a maintainer's click. All agent-
  doable catches are cleared: opencode #64701 has a clean `opencodejr` PASS
  ("no new concerns") plus human verification on Windows 11 (duplicate #64722
  closed in its favour); ant-design #59906's maintainer `lijianan` merged
  `feature` into the branch at 16:01Z and both prior asks are satisfied;
  Storybook #37488's stage-3 changes-requested has no posted body, and its triage
  before/after evidence was never added (production blocked: `pnpm` broken,
  16 GiB free, posting owner-gated); argent/langfuse/open-design replies, CLA
  signing and the merge itself are owner gates. The block is a maintainer click,
  not a code defect. Record: `issues/storybook/storybook-37377.md`.
- PostHog target CLOSED 2026-11-18, no work shipped: all three queues audited,
  no viable lane — fork PRs cannot merge as authored (co-author credit only),
  the five `good first issue` are dead, and every fresh bug in `posthog` /
  `posthog-js` carries the `self-driving` gate with a competing PR inside a day.
  Evidence and issue→PR map: `targets/research-log.md` §2026-11-18; cross-case
  lesson in `LEARNING.md`.
- LIVE: langfuse #20449 published 2026-11-18 as PR #20456 against `main`, branch
  `fix/date-range-full-preset-name`, commit `6dad511` on
  `stussysenik/langfuse`, open, MERGEABLE. `rangeFromString()` now accepts full
  date-range preset names as well as abbreviations, guarded by the view's
  allowlist. RED 2 → GREEN 10; web lint, typecheck, format clean; full client
  suite 596/598 files with two pre-existing posthog timeouts under parallel
  load. CLA signing and a registered signing key remain the owner's steps.
  Record: `issues/langfuse/langfuse-20449.md`.

- TypeGPU #3389 two review passes on 2026-11-18, both from pullfrog. Corrected
  finding `r4593322149`: runtime untyped array literals of different element
  types emitted invalid WGSL — permissive unification now keeps the real snippet
  type and the check runs at `ArrayExpression[$resolve]`, so comptime reads still
  work (`28033e1`). Diagnostic thread `r4593178374`: `arrayOf(struct:<unnamed>, 4)`
  rendered on both sides — `describeType` now renders unnamed structs structurally
  (`37768ed`). PR head `37768ed`, MERGEABLE. Real blocker is process, not code:
  all 7 workflows on all 5 commits are `action_required` (never executed — fork
  PRs need maintainer approval), and no reviewer has been requested, so zero
  humans have seen it. Reply drafts:
  `issues/typegpu/typegpu-3251-inline-reply.md`. Record:
  `issues/typegpu/typegpu-3251.md`.

- vLLM first-PR triage 2026-11-18: `docs/research/2026-11-18-vllm-first-pr-candidates.md`.
  Rust Frontend is the live outsider lane; #68343 (NixlStats 7 vs 9 fields) is
  the only unclaimed Mac-testable candidate. #41437 already fixed; #63507,
  #51283 and #64341 have open PRs. No remote action.

- AI/ML PR lanes researched 2026-11-18: `docs/research/2026-11-18-ai-inference-pr-lanes.md`.
  vLLM/SGLang qualify directly for Baseten/Perplexity inference roles; Apple
  (MLX/Metal/Swift) and Valeo (embedded C/C++) are separate lanes. vLLM's
  AGENTS.md bans pure agent PRs and tiny one-off edits, so one substantive
  tested PR is the merge path. No remote action; owner pick of company lane open.
- LIVE: opencode #64647 published 2026-11-18 as PR #64701 against `dev`, open, maintainer edits on, branch `client-unit-conditions`, commits `31ffbd1` + `81303c1`. `test:unit` used a non-existent `solid` condition, so reactive tests hit `solid-js/dist/server.js` and never updated. Switched unit/watch to `--conditions=browser`, fixed five store-proxy assertions, and added a permanent reactivity regression test. RED probe: server `dist/server.js` memo stayed 2, browser `dist/solid.js` memo became 4. Full unit 2772/0, `check` 35/35. Bot review PASS with one Nit; adopted `unwrap` in `81303c1`, reply `6985180465` posted. Record: `issues/opencode/opencode-64647.md`.
- LIVE: opencode #64644 published 2026-11-18 as PR #64672 against `dev`, open, maintainer edits on, branch `keep-clone-directory`, commits `c56baf7` + `3389de8`. Home now keeps a chosen sibling-clone directory through add, reload and new-session creation while the server's project id carries identity. Bot review pass 1 fixed: new-session resolution uses the persisted project id when `forDirectory` misses, removed-project selections clear, and the start test matches production lookup. Browser proof: base footer `/home/senik/repo`, fixed `/home/senik/repo-copy`, with before/after captures on `pr-assets-63541`. Focused 21/21, app unit 2776/0, `bun run check` 35/35. Review reply `6984385495` posted; next bot review pending. Record: `issues/opencode/opencode-64644.md`.
- OpenCode campaign resumed 2026-11-18 at owner directive "let's work on all
  of them, I like working on opencode". Scope: the unclaimed, macOS-testable
  issues surfaced 2026-11-18 — #63613, #64689, #64420. #63613 dropped (already
  fixed upstream by merged PR #63803). #64689 dropped (not reproducible:
  `model.providerID` survives import verbatim through schema → projector → DB;
  RED test passed green from the start, maintainer bot also could not reproduce;
  test removed, clone clean). #64420 FIX COMPLETE and PUSHED: one-line fallback in
  `theme.tsx` plus RED/GREEN regression test with a framebuffer assertion;
  `bun run check` 35/35, 7 theme/config suites 86/0. Commit `e97f6a1557`
  rebased onto dev `ae88eb6a7a` and pushed to
  `stussysenik/opencode:theme-config-reset` (read back). PR creation BLOCKED by
  the repo's concurrent-open-PR cap of 3 for non-writers — we hold #64650,
  #64672, #64701 (3rd opened 16:37 UTC, 4th failed ~17:54 UTC), confirmed via
  the GraphQL `CreatePullRequest` permission error + REST 404 pattern in
  `hermes-agent#144309`. Not a rate limit (core 4868/5000, GraphQL 4996/5000,
  no 429), not issues (10 open), not global PRs (40 open); cap is per-repo.
  Owner chose to wait — no bypass request, no PR closed; draft probe confirmed
  drafts count toward the cap. Trigger: any of the 3 PRs closes, then recheck
  live claim and open. Prepared body at
  `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr-body.md`.
  Recheck live for a competitor PR before opening. Claimed issues
  (#64693/#64687/#64405/#64632) and PR #64650 (#63541, waiting on a maintainer)
  stay off this track. Goal-loop control tools are not wired in this OpenCode
  harness, so this ledger is the objective record. Work one issue at a time:
  RED repro, smallest fix, full gates, recheck claim live, then owner-gated
  push/PR. Conventions: `docs/opencode-conventions.md`.

- Design-system target triage 2026-11-18: owner proposed carbon, radix and mui.
  All three NO-GO on community merge latency via primary-source research by
  three background agents; full evidence in
  `docs/research/2026-11-18-{carbon,radix-primitives,mui-material-ui}-target-check.md`.
  Shortlist figures for radix and mui corrected, carbon added to Rejected.
  Fastest design-adjacent lane is `nexu-io/open-design` (2.4h median, 211
  community merges in 30d, 72 GFI, conventions doc present, our PR #9490 open);
  owner pick pending.

- vercel/ai #23602 published 2026-11-18 as PR #25205 against `main`: Fikra
  OpenAI-compatible provider page under
  `content/providers/04-openai-compatible-providers/44-fikra.mdx` plus one index
  link between Cheaper Inference and Heroku, mirroring merged #24167 and #25204.
  Used `44-` because the issue's `60-fikra.mdx` collides with
  `60-synthorai.mdx`. Model IDs verified live in Fikra's public catalog; the
  issue's 2026-10-19 prices had drifted, so the page points to the live catalog
  and pricing page instead of hard-coding prices. Fork `stussysenik/ai`, branch
  `docs/fikra-provider`, signed commit `74ff9d0` (`%G?` = G, GitHub
  `verified: true`). Docs-only, no changeset. Links HTTP 200, `validate:docs`
  563 files, `verify:model-capabilities-docs`, `konsistent:check` 3681 files,
  ultracite clean, 4 TS blocks parsed, `git diff --check` clean. PR open,
  MERGEABLE, un-merged. Record: `issues/vercel-ai/vercel-ai-23602.md`.

- vercel/ai #25006 published 2026-11-18 as PR #25204 against `main`: TokenWatt
  OpenAI-compatible provider page under
  `content/providers/04-openai-compatible-providers/70-tokenwatt.mdx` plus one
  index link, mirroring merged #24167. All setup facts came from the issue's
  author (TokenWatt); docs-only, no changeset. Fork `stussysenik/ai`, branch
  `docs/tokenwatt-provider`, signed commit `f94312c9` (`%G?` = G, GitHub
  `verified: true`). Links HTTP 200, model in public catalog, `validate:docs`
  563 files, `verify:model-capabilities-docs`, `konsistent:check` 3681 files,
  ultracite clean, 25 TS blocks parsed, `git diff --check` clean. PR open,
  MERGEABLE, un-merged; two Vercel previews need fork authorization. Record:
  `issues/vercel-ai/vercel-ai-25006.md`.

- vercel/ai #25169 published 2026-11-18 as PR #25202 against `main`:
  `@ai-sdk/revai` transcription polling budget is now configurable via
  `pollTimeoutMs` (per-call `providerOptions.revai` → provider setting →
  catalog default 60000 ms), validated as a positive integer, kept off the
  Rev.ai wire, and named in the timeout error. Fork `stussysenik/ai`, branch
  `fix/revai-poll-timeout`, signed commit `095316ae0c` (`%G?` = G, GitHub
  `verified: true`). RED→GREEN tests, 18/18 node + edge, package type-check /
  build / check / konsistent / validate:docs green; standalone fetch-mocked
  repro shows `timed out after 200 ms`. PR open, MERGEABLE, un-merged; live
  Rev.ai E2E blocked (no credentials), two Vercel previews need fork
  authorization. Record: `issues/vercel-ai/vercel-ai-25169.md`.

- ant-design #59630 published 2026-11-18 as PR #59906, base retargeted 2026-11-18
  from `master` to `feature` at maintainer request: Select
  no longer defaults to `autocomplete="new-password"` — a one-line
  `?? 'off'` fallback in `components/select/index.tsx` stops password managers
  offering a generator on every Select; explicit props and ConfigProvider
  overrides still win. Maintainer-agreed default change. Fork
  `stussysenik/ant-design`, branch `fix/select-autocomplete-default-off`,
  first signed commit `888f971e9` (`%G?` = G), snapshot follow-up `34cd676a7`
  (`%G?` = G, GitHub `verified: true`). RED 3 fail → GREEN 76/76; 332 snapshots
  across 53 files updated; the follow-up regenerated three snapshot files to
  `autocomplete="off"` (locale 292, list 1, pagination 1) — 3 suites / 107 tests
  green. Full `pnpm jest --config .jest.ts --no-cache` 599 suites / 8311 tests /
  4115 snapshots pass; tsc + eslint clean. 2026-11-18 live: PR head
  `34cd676a703752caebd6cdfa64c3619d44009707`, base `feature`, MERGEABLE,
  un-merged; all checks pass except `Visual Regression Diff Wait Approve`
  (pending — needs maintainer approval). 2026-11-24: `yoyo837` requested changes —
  the fix moves to rc-select; upstream PR `react-component/select#1264` opened,
  wrapper patch superseded, PR #59906 left OPEN / CHANGES_REQUESTED.
  Record: `issues/ant-design/ant-design-59630.md`.

- ant-design shortlist scan closed 2026-11-18: no unclaimed fast-merge bug left.
  #59768, #59635, #59683, #54677 already fixed or folded into #59722; #59453 /
  #59485 / #58404 subtasks claimed; #59881 has an open PR #59902; #53636 has
  #59194; #56088 called expected behaviour. The only unclaimed item with
  maintainer buy-in, #59842 (`cssVar.key` host-only), needs an upstream
  `@ant-design/cssinjs` selector change plus a version bump — not a fast PR. Conventions from the 30-PR mine at `docs/ant-design-pr-conventions.md`.

- Sweep PAUSED 2026-11-18 at owner request. 8 payload PRs shipped, all open/unmerged:
  #19695, #19696, #19698–#19703. Evaluated and skipped: #17775 (maintainer design
  question, needs a Next 16 runtime build), #19189 (already fixed on 3.x HEAD by
  #19331 / commit `3c07a688c2`). In-flight, undecided: #15686 (MongoDB cast error
  in polymorphic search), #16487 (MissingFile with imageSizes). Resume from
  `payload-unclaimed-v2.tsv` in the opencode tmp dir.

- payload #16477 published 2026-11-18 as PR #19703 against `upstream/3.x`:
  pasting HTML containing `<hr>` threw Lexical's class-identity mismatch —
  the client `HorizontalRuleNode` inherits `importDOM()` from
  `HorizontalRuleServerNode`, whose conversion creates the bare server node while
  the editor registers the client subclass. Fix = an `importDOM()` override on
  the client node wiring its already-present `$convertHorizontalRuleElement()`
  (creates the client node), matching the `RelationshipNode`/`UploadNode` pattern.
  Fork `stussysenik/payload`, branch `fix/horizontal-rule-paste-import-dom` off
  `upstream/3.x` `163db4bbfc`, signed commit `2145733251` (`%G?` = G). RED spec
  reproduced the issue's exact error → GREEN 1/1; full `pnpm test:unit` 2602 pass
  / 4 skip / 0 fail (`PAYLOAD_DATABASE=sqlite`), richtext-lexical build clean
  (526 files), prettier clean, eslint 0 errors. Non-visual — no screenshots.
  Rechecked live open/unclaimed before push and PR. PR #19703 open, un-merged.
  Record: `issues/payload/payload-16477.md`.

- payload #14328 published 2026-11-18 as PR #19702 against `upstream/3.x`:
  form-builder submission emails wrapped the `{{*:table}}` output in a `<p>`
  (invalid HTML — a `<p>` cannot contain a block `<table>`). Fix = five lines in
  the Lexical paragraph converter: when serialized children contain the generated
  `<table>`, return them unwrapped; ordinary text keeps its `<p>`. Literal
  user-typed `<table>` cannot trip the guard because the text converter escapes
  HTML first. Plus a two-case `serializeLexical.spec.ts` (table + text control).
  Fork `stussysenik/payload`, branch `fix/form-builder-table-paragraph` off
  `upstream/3.x` `163db4bbfc`, signed commit `a4caba3612` (`%G?` = G). RED 1 fail /
  1 pass → GREEN 2/2; full `pnpm test:unit` 2603 pass / 4 skip / 0 fail
  (`PAYLOAD_DATABASE=sqlite`), plugin build clean (75 files), prettier clean,
  eslint 0 errors. Non-visual (email HTML) — no screenshots. Claim rechecked
  live open/unclaimed. PR #19702 open, un-merged. #19697 ruled out as v4-only.
  Record: `issues/payload/payload-14328.md`.

- payload #16797 published 2026-11-18 as PR #19701 against `upstream/3.x`:
  `configToJSONSchema.ts` dropped explicit required intent twice —
  `fieldIsRequired()` returned false for every field with `admin.condition` (so
  the documented `condition: () => true` GraphQL workaround made a
  `required: true` field optional), and the `requiredFieldNames` gate used the
  pre-computed `isRequired` so a `typescriptSchema` callback returning
  `{ required: true }` could never opt in. Fix = two lines: keep an explicit
  `required: true` when a condition is present, and promote on
  `fieldSchema.required === true` while preserving the `required: false` opt-out.
  Plus two cases in `configToJSONSchema.spec.ts`. Fork `stussysenik/payload`,
  branch `fix/typescript-schema-required-promotion` off `upstream/3.x` `163db4bbfc`,
  signed commit `c1e6558b17` (`%G?` = G). RED 2 fail / 7 pass with
  `expected ['id'] to include 'title'` → GREEN 9/9; full `pnpm test:unit` 2603
  pass / 4 skip / 0 fail (`PAYLOAD_DATABASE=sqlite`), `pnpm build:payload` 2/2
  tasks, prettier clean, eslint 0 errors. Non-visual — no screenshots. Claim
  rechecked open/unclaimed. PR #19701 open, un-merged, MERGEABLE, 2 files.
  Record: `issues/payload/payload-16797.md`.

- payload #18285 published 2026-11-18 as PR #19700 against `upstream/3.x`:
  `packages/storage-gcs/src/getFile.ts` built a Web `ReadableStream` with only a
  `start()` handler, so an aborted download kept writing into a closed
  controller (`Invalid state: Controller is already closed`) and leaked the GCS
  node stream until OOM. Fix = hold `nodeStream` in an outer variable, add a
  `cancel()` that destroys it and sets a `cancelled` flag, and guard the
  `data`/`end`/`error` listeners; `cancel` precedes `start` for eslint. Plus two
  cases in `staticHandler.spec.ts`. Fork `stussysenik/payload`, branch
  `fix/storage-gcs-cancel-read-stream` off `upstream/3.x` `163db4bbfc`, signed
  commit `b920cf10f6` (`%G?` = G). RED 2 fail / 1 pass with the exact crash →
  GREEN 3/3; full `pnpm test:unit` 2603 pass / 4 skip / 0 fail
  (`PAYLOAD_DATABASE=sqlite`), `pnpm build:storage-gcs` 5/5, prettier clean,
  eslint 0 errors. Build caught two spec type errors (inline `doc` excess
  `prefix`, possibly-undefined `listeners.data`); fixed with a `doc` variable and
  a non-null assertion. Intermediate `create-project.spec.ts` 5s timeouts; file
  green in isolation (6/6), final full run clean. Claim rechecked open/unclaimed.
  PR #19700 open, un-merged, MERGEABLE, 2 files. First PR using the owner's new
  BEFORE/FIX/AFTER body template — no screenshots (non-visual change). Record:
  `issues/payload/payload-18285.md`.

- payload #16683 published 2026-11-18 as PR #19699 against `upstream/3.x`: `packages/payload/src/bin/loadEnv.ts` default-imported `@next/env`, which breaks on next@16 (named exports, no `default`) but also cannot be fixed with a bare namespace import on this repo's next@15 (pure CJS — everything under `default`; `TypeError: loadEnvConfig is not a function`). Fix = namespace import plus the repo's existing `'default' in X` unwrap, with two mocked module-shape tests. Fork `stussysenik/payload`, branch `fix/loadenv-next-env-namespace-import` off `upstream/3.x` `163db4bbfc`, signed commit `a3280c0e3a` (`%G?` = G). RED 1 fail / 1 pass → GREEN 2/2; `bin/index.spec.ts` 3/3; full `pnpm test:unit` 2603 pass / 4 skip / 0 fail (`PAYLOAD_DATABASE=sqlite`); `pnpm build:payload` clean; prettier clean, eslint 0 errors; CLI probe prints `SCRIPT_STARTED`. Stale dist briefly masked the fix — rebuilt before the real-path probe. Intermediate `create-project.spec.ts` 5s timeouts; file green in isolation, final full run clean. Claim rechecked open/unclaimed. PR #19699 open, un-merged. Record: `issues/payload/payload-16683.md`.

- payload #19690 published 2026-11-18 as PR #19695 against `upstream/3.x`: fork `stussysenik/payload`, branch `fix/doc-controls-narrow-viewport`, one commit `a11107d6bf` (2 files, CSS wrap of `.doc-controls__meta` + one Playwright regression test). Fresh full a11y after dev-server restart: 55 pass / 13 skip / 0 fail; regression test passed; stylelint, prettier clean, eslint 0 errors / 33 existing warnings. PR body follows payload's `### What? / ### Why? / ### How?` convention from merged PRs #19456 / #19582, plus verification notes and `Fixes #19690`. PR is open, un-merged. Shortlist at `docs/payload-first-pr.md`.

- payload #19482 published 2026-11-18 as PR #19696 against `upstream/3.x`, all
  gates green on the exact tree: `storage-vercel-blob` statically imports
  `@vercel/blob/client` even with `clientUploads:false`, reading `VERCEL_URL` at
  load and adding a hostname cache dependency. Fix = explicit
  `@payloadcms/storage-vercel-blob/server` entrypoint sharing the plugin/adapter
  but excluding `getClientUploadRoute`; root and
  `/client` unchanged. Fork `stussysenik/payload`, branch
  `fix/storage-vercel-blob-server-entry` off `upstream/3.x` `163db4bbfc`.
  RED at `getClientUploadRoute.ts:8` → GREEN; full `pnpm test:unit` 2604 pass /
  0 fail (`PAYLOAD_DATABASE=sqlite`), package suite 12/12, lint + prettier clean,
  package build 5/5, compiled `/server` chain has no client import. Claim
  rechecked open/unclaimed. Published via signed `4fb3e00d46` pushed to fork
  `stussysenik/payload`; PR #19696 open, un-merged. Record:
  `issues/payload/payload-19482.md`.

- payload #15740 published 2026-11-18 as PR #19698 against `upstream/3.x`:
  root-level `config.upload` (`{ adapters } & FetchAPIFileUploadOptions`) was
  copied wholesale into the client config, so a `RegExp` `safeFileNames`
  threw during Next.js server/client serialization. Fix = two lines in
  `packages/payload/src/config/client.ts` adding `'upload'` to
  `ServerOnlyRootProperties` and `serverOnlyConfigProperties`, plus one unit
  test. Fork `stussysenik/payload`, branch
  `fix/client-config-safe-filenames-regexp` off `upstream/3.x` `163db4bbfc`,
  signed commit `d3d85e7efa` (`%G?` = G). RED reproduced the exact issue
  object → GREEN; full `pnpm test:unit` 2602 pass / 4 skip / 0 fail
  (`PAYLOAD_DATABASE=sqlite`), focused 1/1, `pnpm build:payload` clean,
  prettier clean, eslint 0 errors / 4 pre-existing warnings. Two intermediate
  `create-project.spec.ts` 5s timeouts under parallel load; file green in
  isolation, final full run clean. Claim rechecked open/unclaimed. Published
  via signed `d3d85e7efa` pushed to fork `stussysenik/payload`; PR #19698 open,
  un-merged. Record: `issues/payload/payload-15740.md`.

- OSS mergeability campaign synthesized 2026-11-17: one dated write-up at `docs/oss-mergeability-2026-11-17.md` from five cluster raw files under `docs/research/`. Verdict: fastest clean frontend targets ant-design 5.2h / refine 5.4h / nuxt 6.3h / payload 17.7h; LLVM open only for a tiny first PR (23.7h headline skewed by self-merges); recommendation ~80% FDE / ~20% ML/AI via deer-flow. Flagged VOID (tldraw), SKEW (deepagents, supermemory, llvm, prisma, payload), THIN (drizzle), NO DATA (bun). No target repo cloned, forked, pushed or posted to. Awaiting owner pick of the commit-to fork (ant-design/payload FDE vs deer-flow-led inverted split).

- vercel/ai first-contact mine complete 2026-11-17: 30 merged community PRs, median 32.8 h. Conventions distilled to `docs/vercel-ai-pr-conventions.md`; raw evidence in `docs/research/2026-11-17-vercel-ai-merged-prs-raw.md`. Recommended lane: docs/example/typo fix or our own failing test / reproduction — CONTRIBUTING discourages fixing others' issues and all four `pull request welcome` issues (#9613, #10006, #12680, #10257) already have open PRs. Awaiting owner scope decision and owner yes for the RULES.md brief-body rule. No clone, code, or PR.

- LIVE: opencode PR #64650 (issue #63541) published 2026-11-18, open, maintainer edits on, base `dev`, final diff 1 file, one class in `shell.tsx` (commits `fe4dc73` + `b66789f`, the second drops the brittle CSS-value e2e case). Fork `stussysenik/opencode` branch `dialog-zorder-fix`; stale `fix/firefox-delete-dialog-stacking` deleted. Four screenshots on fork branch `pr-assets-63541` and embedded in the PR body as two before/after pairs; the second pair is the reviewer-named file-preview case. `opencodejr[bot]` re-review on push 1: "Nothing else to raise"; comment 6979685212 answered the first review. Cannot self-merge: token has `push:false` on `anomalyco/opencode` (GitHub reported "base branch policy prohibits the merge"); fork-PR CI needs maintainer approval, so the PR waits for a maintainer. Issue timeline cross-references the PR; no claim comment. Record: `issues/opencode/opencode-63541.md`.
- TypeGPU #3251 (`fix: Array to array conversion`) fixed locally 2026-11-16,
  PR unpublished. Open since 2026-10-21, `bug` + `good first issue`. The
  maintainer decision is throw, not convert: iwoplaza closed #3302 (convert)
  on 11-05 and said "We want to throw in this case" on the issue. The PR that
  matched that decision, #3323 (`Fixes #3251`, +370/−119), got eight days of
  bot-only review, no human maintainer, and was closed by its own author on
  11-13 — abandoned, not rejected. #3307 landed 11-16 in the same file but
  closes #2708; our fix preserves its `abstract-cast` behavior.
  Clone `~/Desktop/typegpu`, branch `fix/array-type-mismatch`, commits `2a6d0e4`
  + `f878d81`, 6 files total. Red 9 fail / 6 pass, green 15/15, source suite
  3157 pass, built suite 2658 pass, types/style/circular-deps exit 0.
  Correctness audit fixed the false throw in multi-candidate search; the
  built-package run caught and fixed a symbol-mixing test bug; review fixes
  closed the implicit-pointer fallback and the nested-literal gap (mismatched
  lengths always throw). No named gap remains in the behavior of this fix.
  Body and packet in `issues/typegpu/typegpu-3251*`.
  Standard: `docs/typegpu-pr-conventions.md`. Published 11-17: PR #3389 open
  on software-mansion/TypeGPU, no reviewer requested by owner decision,
  maintainer edits on, no issue comment. Watch `build-and-test` and bots.
  2026-11-17 check: pullfrog (repo bot) pass 6m43s — "No blocking issues — the
  review follow-ups landed cleanly; one note inline on the permissive array
  branch". Copilot and pullfrog reviewed; no human review yet;
  `mergeStateStatus: BLOCKED` = waiting on maintainer review (branch
  protection), not on us. Nothing to push; wait.
- Mock treatments complete: 13 folders under `docs/mocks/`, one per open issue.
  Each has README (problem/cause/solution/verification/gaps), four full
  scenarios, a self-contained before/after `mock.html`, and a captured
  `shot.png`. Browser-verified 13/13, 4 scenarios each, clean console.
  Folder contract in `docs/structure.md`. No target-repo change or publishing.
- LIVE: Storybook PR #37488 `CLI: Use the declared TypeScript version for
  docgen checks` opened 2026-11-16 on
  `stussysenik:fix/storybook-37377-ts-declared-version` → `next`. Closes
  Storybook #37377. Now 5 files +99/−9 at head `1cb1dd536` (the original
  `36200fa` commit was 4 files +46/−7). Staff-engineer verification on the exact
  pushed tree: red 2 fails by reverting only the source files, green 70/70,
  broad suites 1046/1046, fmt/lint/CLI tsc exit 0; core tsc's 16 errors are all
  in untouched files. Maintainer edits on, AI tool disclosed, issue
  cross-reference confirmed. Danger JS, agentscan, get-branch, get-parameters
  pass; aggregate Danger fails only on the two maintainer-only label checks.
  Owner acts: respond within 3 days, prompt maintainer for `bug`/`qa:skip`,
  reply to human review. Record: `issues/storybook/storybook-37377.md`.
- LIVE: Storybook PR #37487 `CLI: Name the preview file in storySort migration
  error` opened 2026-11-16 on `stussysenik:fix/story-sort-error-file` → `next`.
  Closes Storybook #37381. Two files +24/−6, all gates re-verified green before
  push (targeted 75/75, automigrate 754/754, fmt/lint/tsc 0). Maintainer edits
  on, AI tool disclosed, issue cross-reference confirmed. All gates and bot
  checks pass: agentscan, Danger JS, Greptile 5/5 "safe to merge". Aggregate
  Danger still fails on two maintainer-only labels (`bug` via bot, `qa:skip` via
  human); I fixed the `#### Manual testing` heading fail. Bot tagged the PR
  `agent-scan:automated`, so a real person must respond within 3 days or it
  auto-closes. Owner acts: respond on the PR, get the two labels applied, reply
  to human review. Records: `issues/storybook/storybook-37381*.md`.
- LIVE: Paradev PR #9887 `fix(terminal): silence replayed queries` (#6698),
  published 2026-11-17; 2026-11-18 live: OPEN, not draft, head `5dc64843e`,
  `BLOCKED`, `REVIEW_REQUIRED` (no human review; only CodeRabbit comments
  at 2026-11-17T14:53), maintainer edits on, CLA pass. Verified against
  current upstream `main` (`0f39bae78`): cherry-pick clean, lint 0,
  typecheck 42/42, host-service 2925 pass / 0 fail.
  Record: `issues/paradev/paradev-6698.md`.
- LIVE: Paradev PR #9888 `fix(pty-daemon): answer identity queries early`
  (#9288), published 2026-11-17; 2026-11-18 live: OPEN, not draft, head
  `3896a3a51`, `BLOCKED`, `REVIEW_REQUIRED` (no human review; only CodeRabbit
  comments at 2026-11-17T14:59), maintainer edits on, CLA pass.
  Verified against current `main`: cherry-pick clean, lint 0,
  typecheck 42/42, daemon suite 202 pass + 13 new tests; the 3 `PTY tree
  kill` timeouts and 8 unhandled ENOENT/trustd errors reproduce identically
  on clean `main` (189 pass) — no regression.
  Record: `issues/paradev/paradev-9288.md`.
- 2026-11-22 — SUPERSEDES both LIVE lines above: maintainer PR #10133 MERGED
  2026-11-22 over #9887/#9888 (commit `9dbcff8`). Diagnosis credited by name,
  our code not used; both our PRs left OPEN with no supersession note. Credit
  lives in the PR body only, no `Co-authored-by` trailer. Analysis and fork:
  `issues/paradev/paradev-10133.md`. No upstream comment posted (owner gate).
- Code-ready local PR, not yet pushed or submitted:
  - `Paradev #8930` → branch `fix/markdown-scroll-restore` @ `fa620737e`.
    Upstream: claimed by `sharmis-tp` on the issue 2026-11-04, no upstream PR
    yet (checked 2026-11-17 against all open PRs). Highest remaining merge
    odds of the local-only work.
  - `Paradev #9271` → PR #9821: CLOSED unmerged 2026-11-18T02:23:05Z
    (not merged, head `240aca093`, `mergeStateStatus: DIRTY`). No longer open.
  All local branches are off pristine `db5c02dd6`. Records in
  `issues/paradev/paradev-9683.md`, `issues/paradev/paradev-8930.md`,
  `issues/paradev/paradev-9039.md`, `issues/paradev/paradev-6698.md`.
- Do not publish: `fix/chat-port-agent-guard` @ `b47c70fbc` for #9683.
  Open PR #9850 by `pravinireri` (2026-11-16) fixes #9683; the issue comment
  names the launch-id approach. `sharmis-tp` claimed #8930 2026-11-04 (no PR
  yet). `fix/changes-open-target` @ `eca8284c0` for #9039 duplicates open PR
  #9130 by `ganeshmshetty` (2026-10-30, "Fixes #9039"); open PR #9052 removes
  the `changesOpenTarget` setting entirely. Both verified 2026-11-17 against
  all 739 open PRs (title/body reference map), not the issue timeline.
- Do not publish: `fix/wrapper-self-symlink-recursion` @ `c2e6a7a20` for
  #4987. Open PR #9489 already fixes it more broadly, with green checks.
  Record and the reliable open-PR check: `issues/paradev/paradev-4987-blocked.md`.
- LIVE: Argent PR #2001 (issue #1969), published 2026-11-16; 2026-11-18 live:
  OPEN, not draft, head `df9b249` (`fix(tools-client): skip declared size`,
  senik 2026-11-17T12:42Z, `artifacts.ts` + `artifacts.test.ts`) — the hubgan
  regression fix is pushed, not uncommitted. `BLOCKED`,
  `reviewDecision: CHANGES_REQUESTED` (hubgan's 2026-11-17T10:29 review
  predates that commit); awaiting his re-review. Fork `stussysenik/argent`,
  branch `fix/cache-artifact-size-cap`; maintainer edits on, issue
  cross-referenced. Archives now skip the declared size and take the hard
  ceiling. Gates on the earlier head `4469c6c`: 52/52 targeted,
  321 pass + 1 skip, build/knip/typecheck/lint PASS; 300 MB repro streams 2 MB.
  Body and follow-up loop: `issues/argent/argent-1969-pr.md`.
  Record: `issues/argent/argent-1969.md`. No reviewer replies without a
  fresh owner yes.
- LIVE: Argent PR #2002 (issue #1971), published 2026-11-16; 2026-11-18 live:
  OPEN, non-draft (earlier "still draft" reading is stale), head `63858cbb`,
  `BLOCKED`, `REVIEW_REQUIRED`, zero reviews, updated 2026-11-18T11:13:10Z.
  Fork `stussysenik/argent`, branch `fix/upload-stream-fd-leak`; maintainer
  edits on, issue cross-referenced. Failed uploads now destroy the archive's
  read stream when `fetch` rejects before reading it. Rebased onto `main`
  `9256fe2` (#1299) before push; RED re-confirmed, 26/26 targeted,
  326 pass + 1 skip, build/knip/typecheck/lint PASS, fd repro +3 not +20.
  Body, live state and follow-up loop: `issues/argent/argent-1971-pr.md`.
  Record: `issues/argent/argent-1971.md`. No reviewer replies without a
  fresh owner yes.
  Six fork-PR CI runs are `action_required` — maintainer must approve them;
  same state on PR #2001. All PR-controlled gates are green locally.
- Paradev PR #9821 — CLOSED unmerged 2026-11-18T02:23:05Z (not merged,
  `mergeStateStatus: DIRTY`, head `240aca093`). No longer open; the pending
  owner body edits and `@coderabbitai review` retrigger are moot unless it
  reopens. Earlier re-read found two pending owner edits: `Fix for #9271`
  → `Fixes #9271` and `One concern, three files` → upstream CLA item,
  unticked. CodeRabbit was `completed/cancelled` at 2026-11-16T15:19
  (closed mid-review) and never re-completed; the red shown was that stale
  run. Record: `issues/paradev/paradev-9271.md`.
- Argent #2001 — hubgan (maintainer) CHANGES_REQUESTED 2026-11-17T10:29:
  the declared-size cap breaks iOS trace downloads over `argent link`
  (cross-machine): the server reports a trace *folder's* stat size (a few
  hundred bytes on macOS), so the client caps the download to a few hundred
  bytes and drops the multi-MB trace; `traceFile` comes back null with no
  error. 2026-11-18 live: fix is pushed as head `df9b249`
  (`fix(tools-client): skip declared size`, senik 2026-11-17T12:42Z);
  archives now always take the hard ceiling. Hubgan's review predates that
  commit; awaiting his re-review. Any reply to hubgan is owner-gated.
  #2002 is non-draft (earlier `isDraft: true` reading is stale),
  `REVIEW_REQUIRED`, zero reviews; marking ready already done.
- Argent gates re-run 2026-11-17 on their exact branches: #2001 52/52 targeted,
  321 pass + 1 skip, RED re-proved; #2002 26/26 targeted, 326 pass + 1 skip;
  build/knip/typecheck:tests/lint exit 0 on both. Corrected the `-w` watch-mode
  command and the branch-coupled dist rebuild note in `issues/argent/argent-1971.md`.
  Both diffs are 2 files, one commit, one concern; #2001 still merges cleanly
  with upstream #1299. No code change.
- Argent review pass 2026-11-17: knip re-run on the unbuilt tree CONTRIBUTING
  requires (`npx tsc --build --clean` first) — exit 0 on both branches; both
  PRs' claimed behavior still green after the clean/rebuild cycle. Merged-body
  pattern derived from 11 outsider PRs: conventional-commit title, `Fixes #n`
  first line, `## Summary` + `## Why` + `## Testing` with red/green numbers,
  AI-assistance line, no template/CLA. Bodies restructured to that pattern as
  drafts in `issues/argent/*-pr.md` (#2002 gained the AI line it was missing);
  not posted. Rebase of #2001 onto #1299 offered as an option — both PRs are
  non-draft, `mergeStateStatus: BLOCKED` (2026-11-18 live). No remote change
  without a fresh owner yes.
- Paradev PR #9821 — CLOSED unmerged 2026-11-18T02:23:05Z (head `240aca093`,
  `mergeStateStatus: DIRTY`). History: reopened 2026-11-16 on owner's
  `let's reopen it`; CLA Assistant PASS, owner's CLA comment posted, zero
  human reviews; gates re-verified (targeted 12 pass, lint 0, typecheck 42/42,
  sidebar 218/218). The 2026-11-16 "next three acts", "resume options",
  "two body edits pending", "time-box 2026-11-23" and merge forecast are
  superseded by the close. Follow-up loop `docs/paradev-conventions.md`.
  Record: `issues/paradev/paradev-9271.md`.
- ULTIMATE.md priority stack applied and committed locally at `73e6de3`
  (`docs(rules): add priority stack`); tree clean, no push.
- Target map — read this before any number below:
  - `Paradev issue #9271` → our fix → `Paradev PR #9821`, CLOSED unmerged 2026-11-18.
  - `Paradev issue #9683` → active target, root-cause investigation.
  - `Paradev PR #9481` → Bruno-rose's, fixes #9462, green, unrelated to us.
  - `open-design issue #9481` → our second track, local only, unpublished.
  Always write repo + kind + number. A bare "#9481" is a defect.
- Active target (2026-11-17): Paradev issue #6698 — highest impact × mergeability
  of the finished work: no upstream PR, severe replayed-query bug, pure
  length-preserving sanitizer, 6/6 new tests, host-service 2925 pass, e2e flake
  pre-existing. Body draft ready in `issues/paradev/paradev-6698.md`. #9288 is
  the complementary twin (daemon-source identity answers, 13/13 new tests).
  #9683 is no longer ours to ship: upstream PR #9850 landed first.
- Cred strategy (2026-11-16, superseded in part 2026-11-17): ship the
  code-ready PRs before starting a new build. #9683 was the strongest signal
  but is claimed upstream (PR #9850); #6698 and #9288 carry the fast-cred
  strategy now. Contributors cannot close issues — a merged PR with
  "Fixes #n" does that.
- Next-target research (2026-11-16, superseded in part 2026-11-17): #9683 was
  ranked (1) — Kitenite's "whoever picks this up" brief, no open PR at the time.
  It is now claimed upstream (PR #9850, 2026-11-16) and is off our list.
  Remaining ranked: (1) #6698, (2) #9288, (3) #8930 (claimed by sharmis-tp, no
  PR yet — beat them to it or pick another), (4) #9608 — Kitenite said "I'm down
  for this", but it is a feature needing an approach.
- Rejected from the Kitenite-commented set: #6004 root cause 1 already merged
  in #6006; #5767 reverted in #5837; #4827 fixed in #4832; #2516 already fixed
  in main (`git.ts:625-674` honors the tracking remote); #7490 blocked on an
  upstream xterm release; #6701/#6700/#6699 blocked on unmerged #6697;
  #7908/#3490/#7926/#8248 await reporter info. #6697 is still open unmerged.
- Open Design #9481: PR #9490 open — `fix(web): allow closing the Design
  Files tab`, commits `fdc80b8` + `087f401`, maintainer edits enabled.
  `nettee` (Looper) had requested changes; the tabs PUT handler now forwards
  `designFilesTabHidden` and route-level regression tests cover it. On
  2026-11-17T10:58 nettee APPROVED; every check green (daemon 4/4, web 2/2,
  Playwright P0, static gate, route, plane `success`); `mergeStateStatus:
  UNSTABLE` with zero failing completed checks. Merging is the owner's call;
  perf/exclusion commits remain local per the upstream one-concern split. Body in
  `issues/open-design/open-design-9481-pr-body.md`. Perf and exclusion commits remain
  local on `fix/design-files-tab-close`.
- Open Design #9481: all four asks implemented on `fix/design-files-tab-close`
  in three commits — `fdc80b8` closable+persisted, `cbc073f` capped list rows,
  `ecd30e5` deferred loading and folder exclusion. Final gates green: 391 web
  tests, 5 daemon tests, three typechecks, guard, i18n, web build. Real app
  proved zero file reads while hidden, one on reopen, 48-of-500 rows, and
  persisted folder exclusion. Full record in `issues/open-design/open-design-9481.md` and
  `docs/mocks/2026-11-16-open-design-9481/`. PR #9490 carries the closability
  slice since 2026-11-17; the other two commits remain local.
- Delivery split: upstream wants one concern per PR, so the three commits can
  become three isolated PRs; none may say `Fixes #9481` until all asks are
  accepted. Publishing needs the owner's explicit yes and message.
- Open Design #9487: first slice implemented locally 2026-11-17 — settled
  strategy projections + delivery telemetry memoized per
  (taskExecutionId, revision, runId) in `statusWithStrategyTask`; running
  tasks never cached. Branch `fix/runs-status-strategy-cache` at `3f8b1e8`,
  red-first 2 fails → green 2/2, adjacent suites 10/10 files (57 tests),
  typecheck + guard exit 0. List bound, awaiting-input index and #9488 stay
  out (separate concerns). Not pushed; record in
  `issues/open-design/open-design-9487.md`.
- PR #9490 published with the owner's explicit yes. Merging, replying and any
  follow-up PR stay owner gates.
- Re-verified 2026-11-16 on `fix/sidebar-pinned`: targeted shortcut test 1 pass,
  lint exit 0, typecheck 42/42, desktop build 2/2 (arm64 DMG and zip).
- Onlook dropped: dormant since 2026-07-22, retired docs. See `ADR-001`.
- One clone per repo, one branch per change: `docs/structure.md` lists the map.
  No worktree is open.
- Issue records: `issues/` — `paradev-9271.md`, `open-design-9481.md`.
- Process, verification gates, and three review passes: `docs/process.md`.
- Matrix in `targets/matrix.md` is a record, no longer the gating decision.
- OpenCode (anomalyco/opencode): evaluated 2026-11-17, still WATCH, no clone
  and no claim made. No CLA, no labeled starter issues, and the only
  maintainer-authored open issue (#64384) is claimed by its own PR #64385 —
  so rank by bot-reproduced + unclaimed + small instead. Top unclaimed:
  #63541, #64405, #64420, #63613. Linux is not a work cohort
  (`label:linux` = 0 open); #63541/#64405 qualify on their own signals.
  Full ranked shortlist and gate details:
  `docs/research/2026-11-17-opencode-high-mergeability.md`.
- Tooling: stay on this OpenCode setup. No second agent runtime.
- FOCUS 2026-11-19 — SUPERSEDES the iree pick and the two-track-lane-triage
  verdict: owner said "continue working on the langfuse and logfire good job".
  Every issue lane was dead, so self-found two code bugs and fixed them
  RED→GREEN: logfire `truncate()` off-by-one (local `b5f36a9`) and langfuse
  `auto_decorate_methods_with` staticmethod unwrap (`441ee95`). Published
  2026-11-19 after owner yes: logfire issue #2836 + PR #2837, langfuse-python
  PR #2141 (no issue — repo blocks non-collaborator issue creation). Both OPEN,
  MERGEABLE, un-merged; GitHub reports `verified: true` on both pushed commits.
  Records: `issues/logfire/logfire-db-statement-summary-max-length.md`,
  `issues/langfuse/langfuse-python-staticmethod-auto-decorate.md`. [ ]
- FOCUS 2026-11-19 — SUPERSEDES the "publish pending owner yes" clause for
  langfuse-python in the two-SDK-bugs line above. Owner chose "Publish the local
  fix": branch `fix/prompt-cache-invalidate-prefix` (`cc5d5f5`) pushed to
  `stussysenik/langfuse-python` and read back; PR `langfuse/langfuse-python#2142`
  OPEN, MERGEABLE, un-merged, commit `verified: true`, CLA/evaluate/license
  checks pass. Body follows the target template with the repro inline; no
  `Fixes #` (repo blocks non-collaborator issue creation). Logfire fix
  `e856aa0` stays local. Record:
  `issues/langfuse/langfuse-python-prompt-cache-invalidate-prefix.md`. [ ]

- software-mansion unoccupied sweep 2026-11-20 — owner yes; three PRs published: RNGH #4703 → #4705 (`main`), starknet.py #1738 → #1756 (`development`), enriched-markdown #1208 → #1219 (`main`); all OPEN, base/head and tips read back, no review replies or body edits. #1216 dropped invalid (JNI stub removed 2026-10-22). Records: `issues/react-native-gesture-handler/react-native-gesture-handler-4703.md`, `issues/starknet.py/starknet.py-1738.md`, `issues/enriched-markdown/enriched-markdown-1208.md`. [x]
- enriched-markdown #1217 published 2026-11-22 as PR software-mansion/enriched-markdown#1221 (OPEN, base `main`, head `stussysenik:ci/swiftpm-app-build` @ `da8297d`): added `rn-ios-spm-build` CI job so the SwiftPM app from #1214 is compiled; one file, actionlint + YAML parse exit 0, macOS build unverified locally and disclosed in body, tip read back, no review replies. Record: `issues/enriched-markdown/enriched-markdown-1217.md`. [x]

## Tasks

- 2026-11-16 — Created repo and seeded docs. [x]
- 2026-11-16 — Paradev #9683: confirm root cause before any fix. [ ]
- 2026-11-16 — Paradev #9683: red test, smallest fix, gates, owner-gated PR. [ ]
- 2026-11-16 — Paradev #8930: Markdown scroll restore at fa620737e; gates green. [ ]
- 2026-11-16 — Paradev #9039: Changes open target at eca8284c0; gates green. [ ]
- 2026-11-16 — Paradev #6698: replayed-query sanitizer at 5dc64843e; gates green. [ ]
- 2026-11-16 — Paradev #9288: daemon identity replies at 3896a3a51; gates green. [ ]
- 2026-11-16 — Recheck every candidate against all open PRs before targeting; issue-timeline cross-refs miss body-only links (#9489). [x]
- 2026-11-16 — Pick first target issue. [superseded by the five steps below]
- 2026-11-16 — Ship first PR with before/after screenshot. [superseded by the five steps below]
- 2026-11-16 — Record merged commit and review outcome. [superseded by the five steps below]
- 2026-11-16 — Fill `targets/matrix.md` from `merge-speed.csv`; confirm onlook scores top. [superseded by the two-track steps below]
- 2026-11-16 — Fork `onlook-dev/onlook` into `~/Desktop/onlook`; set upstream to the original. [superseded by the two-track steps below]
- 2026-11-16 — Reproduce onlook #3142 locally; save the before screenshot. [superseded by the two-track steps below]
- 2026-11-16 — One conventional commit fixing the `language` prop; lint, typecheck, test; save the after screenshot. [superseded by the two-track steps below]
- 2026-11-16 — Open the PR with issue link and maintainer edits enabled; record the verdict in `JOURNAL.md`. [superseded by the two-track steps below]
- 2026-11-16 — Score `targets/matrix.md`: 1–5 per criterion × weight, sum, five candidates including Paradev. [superseded by the Paradev-only steps below]
- 2026-11-16 — Fork both repos into `~/Desktop/onlook` and `~/Desktop/paradev`; set each upstream. [superseded by the Paradev-only steps below]
- 2026-11-16 — Reproduce #3142 and #9271; save a before screenshot for each. [superseded by the Paradev-only steps below]
- 2026-11-16 — One conventional commit per repo; run each repo's lint, typecheck and tests; save after screenshots. [superseded by the Paradev-only steps below]
- 2026-11-16 — Open both PRs with issue links and maintainer edits; log both verdicts in `JOURNAL.md`. [superseded by the Paradev-only steps below]
- 2026-11-16 — Fill `targets/matrix.md` for five candidates; note that onlook is dormant. [superseded by the one-change steps below]
- 2026-11-16 — Clone Paradev into `~/Desktop/paradev`; add worktree `~/Desktop/paradev-link`; set upstream. [superseded by the one-change steps below]
- 2026-11-16 — Reproduce #9271 and #9669; save a before screenshot for each. [superseded by the one-change steps below]
- 2026-11-16 — One conventional commit per branch; run all four gates; save after screenshots. [superseded by the one-change steps below]
- 2026-11-16 — Pass R1/R2/R3 reviews; open both PRs; log verdicts and SHAs in `JOURNAL.md`. [superseded by the one-change steps below]
- 2026-11-16 — Owner reviews `issues/paradev-9271.md` and approves scope. [x]
- 2026-11-16 — Flip the shortcut fixture assertion; run targeted test red; capture output. [x]
- 2026-11-16 — Three-file essential diff only; run the test green plus lint, typecheck, sidebar suite. [x]
- 2026-11-16 — Capture before/after screenshots through the real app; owner confirms. [superseded by risk note in PR #9821]
- 2026-11-16 — R1/R2/R3 reviews; open the PR; log verdict and SHA in `JOURNAL.md`. [x] [superseded: PR was opened without authorization and closed; owner writes the next PR message]
- 2026-11-16 — Commit campaign work and record the open-design choice. [x]
- 2026-11-16 — Clone open-design upstream; write red tests for close/persist. [x]
- 2026-11-16 — Apply the smallest fix; run affected suites, typechecks and build. [x]
- 2026-11-16 — Verify close, reopen and reload persistence in the real app. [x]
- 2026-11-16 — Document the clone/branch map so Paradev and open-design stay separate. [x]
- 2026-11-16 — Fork open-design and open the PR. [blocked: owner authorization and PR message]
- 2026-11-16 — Argent #1969: choose over #1968/#1970 on merge odds and value. [x]
- 2026-11-16 — Argent #1969: RED test, bounded readCapped fix, all gates green. [x]
- 2026-11-16 — Argent #1969: fork, push, open PR #2001, verify cross-ref. [x]
- 2026-11-16 — Full mock treatment per open issue: 13 folders, 4 scenarios each, README with problem/cause/solution/gaps. [x]
- 2026-11-16 — Browser-verify every mock (13/13, clean console) and capture shot.png in the default state. [x]
- 2026-11-16 — Document the mock folder contract in docs/structure.md and README.md. [x]
- 2026-11-16 — Argent #1971: re-check no competing PR on current main. [x]
- 2026-11-16 — Argent #1971: rebase onto #1299, re-run RED/GREEN and all gates. [x]
- 2026-11-16 — Argent #1971: push fork branch, open PR #2002, verify cross-ref. [x]
- 2026-11-16 — TypeGPU #3251: map why #3302 and #3323 failed and the throw-not-convert decision. [x]
- 2026-11-16 — TypeGPU #3251: derive the PR standard from closed upstream PRs. [x]
- 2026-11-16 — TypeGPU #3251: clone clean main, write the two repros red, smallest throw fix, six-case gates. [x]
- 2026-11-16 — TypeGPU #3251: draft PR body to the new standard; PR and issue comment behind owner yes. [x]
- 2026-11-16 — TypeGPU #3251: publish with explicit owner yes, request iwoplaza, never self-close. [ ]
- 2026-11-16 — Watch PR #2002 CI and maintainer review; reply only with owner yes. [ ]
- 2026-11-16 — Fork-PR CI runs need maintainer approval (6 `action_required`); report, cannot self-approve. [ ]
- 2026-11-17 — Re-verify paradev candidates against all 739 open PRs (title/body reference map): #9683 → PR #9850 (pravinireri, fixes it); #9039 → PR #9130 (ganeshmshetty, fixes it) plus #9052 removing the setting; #8930 claimed by sharmis-tp, no PR yet; #6698/#9288 unclaimed. [x]
- 2026-11-17 — Sort issue records into per-repo folders under `issues/`; argent deferred (concurrent track owns the dirty files). [x]
- 2026-11-17 — Argent records moved into `issues/argent/` (`git mv`, edits
  preserved); path sweep done in DOCS/README/`issues/README`/mocks/structure;
  folder contract enforced: `docs/structure.md` gained § Enforcement (one home
  per file type, mechanical `git ls-files` check, journal-moves rule), AGENTS.md
  gained the layout delta. Supersedes the "argent deferred" line above. [x]
- 2026-11-17 — Mine five repo clusters (React/UI, data/tooling, AI/ML, systems/LLVM, frameworks) for community-PR merge latency and contribution policy. [x]
- 2026-11-17 — Synthesize the five raw files into one dated write-up with verdict, master table, per-cluster detail and the FDE vs ML/AI recommendation: `docs/oss-mergeability-2026-11-17.md`. [x]
- 2026-11-17 — Owner picks the contribution fork: ant-design/payload FDE-primary, or deer-flow-led inverted split. [x] — payload, 2026-11-18.
- 2026-11-18 — Pull payload first-PR shortlist from open issues into `docs/payload-first-pr.md`; confirm #19690 unclaimed. [x]
- 2026-11-18 — Configure SSH signing before any payload commit. [x] — verified `%G?` = G locally.
- 2026-11-18 — Clone payload into a dedicated fork and implement #19690 with a Playwright regression test. [x] — fork `stussysenik/payload`, branch `fix/doc-controls-narrow-viewport`, commit `a11107d6bf`; RED 551 vs 375 → GREEN 1 passed, full a11y 55/13/0. Push and PR still owner-gated.
- 2026-11-18 — Restart stale SQLite dev server, re-run full a11y on the exact tree: 55 pass / 13 skip / 0 fail, regression test at `e2e.spec.ts:287` green. [x]
- 2026-11-18 — Push branch to fork and open PR #19695 against `payloadcms/payload:3.x`; body matched merged-PR convention and verified on GitHub. [x]
- 2026-11-18 — payload #19482: sweep open bug queue; select unclaimed, unfixed 3.x issue with an explicit proposed fix. [x]
- 2026-11-18 — payload #19482: branch off `upstream/3.x`, open issue record and ledger plan. [x]
- 2026-11-18 — payload #19482: write structural RED test (`@vercel/blob/client` throws on import). [x]
- 2026-11-18 — payload #19482: split shared builder + `./server` entry, reach GREEN. [x]
- 2026-11-18 — payload #19482: focused + full gates on the exact tree; recheck claim. [x]
- 2026-11-18 — payload #19482: commit, push to fork, open PR with What/Why/How + `Fixes #19482`. [x] — PR #19696 open on `3.x`.
- 2026-11-18 — payload #15740: sweep open bug queue, select unclaimed non-v4 issue with an isolated, testable root cause. [x]
- 2026-11-18 — payload #15740: branch off `upstream/3.x`, open issue record and ledger plan. [x]
- 2026-11-18 — payload #15740: write RED test; correct root cause from `collection.upload` to root `config.upload` after build caught the wrong type. [x]
- 2026-11-18 — payload #15740: two-line sanitizer fix, reach GREEN, full gates on exact tree, recheck claim. [x] — signed `d3d85e7efa`.
- 2026-11-18 — payload #15740: push to fork and open PR with What/Why/How + `Fixes #15740`. [x] — PR #19698 open on `3.x`, signed `d3d85e7efa`.
- 2026-11-18 — payload #16683: sweep open bug queue, recheck claims live, select unclaimed non-v4 issue with a one-line testable root cause. [x]
- 2026-11-18 — payload #16683: branch off `upstream/3.x`, open issue record and ledger plan. [x]
- 2026-11-18 — payload #16683: write two-shape RED regression test (named-only fails, CJS default passes). [x]
- 2026-11-18 — payload #16683: namespace import + `'default' in` unwrap, GREEN, full gates on exact tree, recheck claim. [x] — signed `a3280c0e3a`.
- 2026-11-18 — payload #16683: commit signed, push and open PR with What/Why/How + `Fixes #16683`. [x] — PR #19699 open on `3.x`, owner directive to always publish.
- 2026-11-18 — Owner: PR bodies follow the Paradev #9821 template — BEFORE/FIX/AFTER bullets, no trailing periods, before/after screenshots when visual; enforced in all repos. [x] — recorded in `tasks/lessons.md`.
- 2026-11-18 — payload #18285: sweep candidate queue, rule out #16186/#15436 (already fixed upstream) and defer #14682 (REST 403 regression); select unclaimed, recent, testable bug. [x]
- 2026-11-18 — payload #18285: cut branch off `upstream/3.x`; write two deterministic RED cases reproducing `Controller is already closed`. [x]
- 2026-11-18 — payload #18285: `cancel()` + `cancelled` guard fix, GREEN 3/3, eslint order fix, full gates on exact tree, recheck claim. [x] — signed `b920cf10f6`.
- 2026-11-18 — payload #18285: commit signed, push and open PR #19700 with the owner's new BEFORE/FIX/AFTER body template + `Fixes #18285`. [x] — PR #19700 open on `3.x`, MERGEABLE.
- 2026-11-18 — payload #16797: sweep unclaimed candidates, rule out #16684/#19242/#16487/#16138/#17775/#16303 on seam and decision grounds; select the two-line required-inference bug. [x]
- 2026-11-18 — payload #16797: cut branch off `upstream/3.x`; write two RED cases in `configToJSONSchema.spec.ts` (both fail with `expected ['id'] to include 'title'`). [x]
- 2026-11-18 — payload #16797: two-line fix, GREEN 9/9, full gates on exact tree, recheck claim. [x] — signed `c1e6558b17`.
- 2026-11-18 — payload #16797: commit signed, push and open PR #19701 with BEFORE/FIX/AFTER body + `Fixes #16797`. [x] — PR #19701 open on `3.x`, MERGEABLE.
- 2026-11-18 — payload #14328: rebuild claim map from all 1012 open PRs, rule out #19697 (v4-only), #17929/#17858/#17896/#17738/#18246/#16401 (claimed), #14550 (invalid), #14682 (breaking); select the table-in-paragraph email bug. [x]
- 2026-11-18 — payload #14328: branch off `upstream/3.x`, write two-case RED spec (fails with `<p><table>...</table></p>`). [x]
- 2026-11-18 — payload #14328: five-line paragraph-converter guard, GREEN 2/2, full gates on exact tree, recheck claim. [x] — signed `a4caba3612`.
- 2026-11-18 — payload #14328: commit signed, push and open PR #19702 with BEFORE/FIX/AFTER body + `Fixes #14328`. [x] — PR #19702 open on `3.x`.
- 2026-11-18 — payload #16477: select from unclaimed sweep, root-cause the `<hr>` paste crash to the missing client `importDOM()` override (issue's bare-class theory ruled out). [x]
- 2026-11-18 — payload #16477: write headless-editor RED spec reproducing the exact class-mismatch error. [x]
- 2026-11-18 — payload #16477: add client `importDOM()` override, GREEN 1/1, full gates on exact tree, recheck claim. [x] — signed `2145733251`.
- 2026-11-18 — payload #16477: commit signed, push and open PR #19703 with BEFORE/FIX/AFTER body + `Fixes #16477`. [x] — PR #19703 open on `3.x`.
- 2026-11-18 — TypeGPU #3389: reproduce pullfrog's corrected finding `r4593322149` (runtime untyped literals emit invalid WGSL) as a RED test. [x]
- 2026-11-18 — TypeGPU #3389: root-cause to snippet relabeling; reject always-throw (breaks `comptime.test.ts:135`), fix at `ArrayExpression[$resolve]` keeping real types through permissive actions. [x] — commit `28033e1`.
- 2026-11-18 — TypeGPU #3389: full gates (17/17 targeted, 31/31 with comptime, source 4088 / built 3590 pass, types/style/circular-deps clean, deno timeouts proven pre-existing), push, draft owner reply. [x] — PR head `28033e1`, MERGEABLE.
- 2026-11-18 — TypeGPU #3389: close pullfrog's unnamed-struct diagnostic thread by rendering both error sides structurally (`describeType`). [x] — `37768ed`.
- 2026-11-18 — TypeGPU #3389: re-run gates after `37768ed` (17/17 targeted, 31/31 with comptime, 4089 source, types/style/circular-deps clean). [x]
- 2026-11-18 — Capture the #3389 review-loop lesson in `ULTIMATE.md` §16 (four rows) and `docs/typegpu-pr-conventions.md` § Review loop mechanics; add the shared-file staging rule to `AGENTS.md`. [x]
- 2026-11-18 — ant-design #59906: regenerate three snapshots to `autocomplete="off"`, commit signed `34cd676a7`, push; verify head/base/checks live. [x]
- 2026-11-18 — Mine 30 merged community PRs + seven review threads; write `docs/ant-design-pr-conventions.md`. [x]
- 2026-11-18 — Scan recent ant-design issues against linked PRs and the open-PR map; confirm no unclaimed fast-merge bug. [x]
- 2026-11-18 — Owner pick the fork: bank #59906 and take "a few more PRs" to a repo with unclaimed bugs, or stay on #59842 accepting the upstream cssinjs dependency. [ ]
- 2026-11-18 — Mine fresh langfuse/langfuse PR conventions from 30 merged community PRs and 12 review threads; write `docs/langfuse-pr-conventions.md`. [x]
- 2026-11-18 — Scan langfuse/langfuse, langchainjs and langgraphjs issue queues; confirm visible candidates are claimed, fixed, or need a design decision; self-file langfuse #20449 with an offline repro. [x]
- 2026-11-18 — langfuse #20449: RED test on `rangeFromString` with full preset names (2 failed, 8 passed). [x]
- 2026-11-18 — langfuse #20449: allowlist-guarded full-name fix, GREEN 10/10, format/lint/typecheck clean, full client suite with two proven load flakes. [x]
- 2026-11-18 — langfuse #20449: commit `6dad511`, push, open PR #20456 with the target template; verify open/MERGEABLE. [x]
- 2026-11-18 — Owner: work all unclaimed opencode issues; objective recorded in Active (no goal tools in OpenCode). [x]
- 2026-11-18 — opencode #63613: branch off dev, reproduce COLORTERM=truecolor RED. [superseded — already fixed upstream by merged PR #63803 via commit c523434e36; #63620 closed unmerged but its fix landed. Issue left open/stale. No work needed.]
- 2026-11-18 — opencode #63613: pin rgb capability in test, GREEN, full gates, recheck claim. [superseded — see above]
- 2026-11-18 — opencode #64689: reproduce session-import providerID rewrite RED. [dropped — not reproducible; providerID preserved verbatim through schema → projector → DB, RED passed green from start, maintainer bot also could not reproduce; test removed, clone clean.]
- 2026-11-18 — opencode #64420: reproduce theme-reset RED. [x] — two removal cases fail with `Expected: "opencode" / Received: "tokyonight"` on base.
- 2026-11-18 — opencode #64420: one-line `?? "opencode"` fallback in theme effect plus early-return removal; GREEN with framebuffer assertion, RED re-verified after reverting the fix. [x]
- 2026-11-18 — opencode #64420: full gates — `bun run check` 35/35 (repo-pinned bun 1.4.4), `typecheck:tsc` 33/33, 7 theme/config suites 86 pass / 0 fail. [x]
- 2026-11-18 — opencode #64420: issue record `issues/opencode/opencode-64420.md` and journal entry; local fix pending commit. [x]
- 2026-11-18 — opencode #64420: recheck claim live for competitor PR, owner yes, signed commit, push, open PR. [ ]
- 2026-11-18 — Compare OpenCV, Expo, Angular, Flutter and google/heir on AI-agent merge probability, read each repo's AI rules and record the human intervention split. [x] — `docs/research/2026-11-18-oss-focus-ai-merge-decision.md`.
- 2026-11-19 — penpot #13134: mine 30 merged PRs + review threads, write `docs/penpot-conventions.md` (What/Why/How body, `Closes #N` + `gh.py link-issue`, DCO, milestone gates). [x]
- 2026-11-19 — penpot #13134: root-cause to `Tool.executeAndReport` returning plain `TextResponse` on `PluginTaskError`; add `ErrorResponse` type and RED test (14/1 fail). [x]
- 2026-11-19 — penpot #13134: return `ErrorResponse` from the catch path, GREEN 15/15; full gates — server suite 130/0, fmt/build/types clean, commit validators 7/7. [x]
- 2026-11-19 — penpot #13134: commit `0ed616d` and push to fork `issue-13134`, read back with `git ls-remote`, GitHub `verified: true`; PR body drafted in record. [x]
- 2026-11-19 — penpot #13134: verify live `develop` lacks `ErrorResponse`, correct the mined note, add MCP CI/gate findings to `docs/penpot-conventions.md`, push `60dc1f1`. [x]
- 2026-11-19 — penpot #13134: owner authorized publishing; opened draft PR #13159 against `develop`, verified draft/base/head/mergeable and closing reference to #13134. [x]
- 2026-11-19 — penpot #13134: `gh.py link-issue` denied (no `AddCloseIssueReferences` permission); `Closes #13134` in the body already created the closing reference. [x]
- 2026-11-19 — penpot #13134: mark PR #13159 ready once a maintainer milestones the issue, then verify both milestone gates and MCP CI. [ ]
- 2026-11-19 — open-design #9536: parked with RED repro on branch `issue-9536`; resume at dependency install, then boot-merge fix and full gates. [ ]
- 2026-11-19 — open-design #9536 target withdrawn; owner corrected that the work is penpot. [x]
- 2026-11-19 — Owner expanded AI/ML focus to two tracks, langfuse + logfire; close-none confirmed — no PR closed, none duplicated. [x]
- 2026-11-19 — Two-track plan written to `tasks/plan.md`; live claim audit: langfuse #20340/#20462 unclaimed, #20346/#20371/#20251/#20249 have open PRs; logfire #2706/#2779/#2769/#2810 unclaimed, headline bugs all claimed. [x]
- 2026-11-19 — langfuse: clone `langfuse-python`, mine conventions, RED repro for #20340; owner lane approval first. [ ] [superseded by the 2026-11-19 two-track lane triage — #20340 fixed on main, #1799 disproved; no clean lane]
- 2026-11-19 — logfire: clone `pydantic/logfire`, mine conventions, RED repro for #2706; owner lane approval first. [ ] [superseded by the 2026-11-19 two-track lane triage — #2706 hosted-only, #1516 upstream-blocked, #2549/#1737 claimed; no clean lane]
- 2026-11-19 — langfuse #20456: draft maintainer ping for owner to post; no self-ping. [ ]
- 2026-11-19 — oxcaml #8111: verify root cause in `create_switch` + `apply_cont_expr.ml:compare`, guard idiom from `cfg_merge_blocks.ml:62-63`. [x]
- 2026-11-19 — oxcaml #8111: normalise debuginfo on dedup key under `not gdwarf_may_alter_codegen`, keep original as value; rebuild/install. [x]
- 2026-11-19 — oxcaml #8111: two fexpr-dump regression tests (default single raise; DWARF-flag two arms), harness RED→GREEN, full flambda2 suite 209/0. [x]
- 2026-11-19 — oxcaml #8111: format clean (ocamlformat 0.29.0, `80ch.sh`), commit `c5ab6dfc45`, push to fork, read back; PR draft in record. [x]
- 2026-11-19 — oxcaml #8111: owner authorization to open PR against `oxcaml/oxcaml:main` from `stussysenik:fix/flambda2-switch-dedup`. [x]
- 2026-11-19 — oxcaml #8111: mine 30 merged PRs / six review threads / CI workflows, write `docs/oxcaml-pr-conventions.md`; owner says "let's try"; open PR #8185 and read back OPEN, MERGEABLE, closes #8111, disclosure intact. [x]
- 2026-11-19 — oxcaml #8111: await maintainer review on PR #8185; no in-thread posting. [ ]
- 2026-11-19 — oxcaml #8111: full `make -s test` incomplete at 40m (1102 passed, disk 98% link error, `macos-lldb-arm64` attach); caveat PATCHed into PR #8185 body via REST and read back, boot-compiler green. [x]
- 2026-11-19 — defradb + riscv-boom target checks complete: both NO-GO under stop-loss, keep current lanes. Evidence `targets/defradb.md`, `targets/riscv-boom.md`. [x]
- 2026-11-19 — Two-track lane triage: audited both queues, disproved #20340/#1799/#2706/#1516 and the claimed #2549/#1737; both clones clean on `main`, no fork/PR/comment. [x] — `docs/research/2026-11-19-two-track-lane-triage.md`.
- 2026-11-19 — Record the supersession in `JOURNAL.md`, `DOCS.md` and `tasks/plan.md`; commit and push to origin/main. [x]
- 2026-11-19 — Owner picks the next route: arrow-rs Rust entry (recommended) or continued logfire feature-issue scan. [ ] [superseded by the 2026-11-19 FOCUS to continue langfuse + logfire]
- 2026-11-19 — langfuse + logfire: self-found two code bugs after every issue lane came back dead; both reproduced live RED before any edit. [x]
- 2026-11-19 — logfire: `truncate()` off-by-one fixed (one line), RED test added, 13 snapshots updated; GREEN 39 targeted, ruff/pyright clean, full suite 7 failed/3557 passed vs baseline 8 failed/3555. [x] — `issues/logfire/logfire-db-statement-summary-max-length.md`.
- 2026-11-19 — langfuse-python: `auto_decorate_methods_with` staticmethod guard added, RED test added; GREEN 3 targeted, ruff/mypy clean, full suite 1012 passed / 26 pre-existing errors. [x] — `issues/langfuse/langfuse-python-staticmethod-auto-decorate.md`.
- 2026-11-19 — Both fixes committed locally with `stussysenik` identity (`b5f36a9`, `441ee95`) on feature branches; issue + PR drafts in records. [x]
- 2026-11-19 — Publish the two self-filed issues and PRs (fork, push, issue, PR) — blocked on owner yes. [ ] [closed by the owner's 2026-11-19 "Open the PRs for all"]
- 2026-11-19 — Published logfire: branch `fix/db-statement-summary-max-length` pushed to the pre-existing `stussysenik/logfire` fork (read back `b5f36a9`), issue https://github.com/pydantic/logfire/issues/2836, PR https://github.com/pydantic/logfire/pull/2837 OPEN/MERGEABLE/un-merged with `Fixes #2836` and the repo's AI-use line. [x]
- 2026-11-19 — Published langfuse-python: fork `stussysenik/langfuse-python` created, branch `fix/staticmethod-auto-decorate` pushed (read back `441ee95`), PR https://github.com/langfuse/langfuse-python/pull/2141 OPEN/MERGEABLE/un-merged. Issue creation blocked for non-collaborators (GraphQL permission error, REST 404) so repro is inline. [x]
- 2026-11-19 — Verified both pushes: head repo forks correct, author `stussysenik`, GitHub `verified: true` on both commits. #20456 left untouched and unposted. [x]
- 2026-11-19 — logfire truncate_sequence short-limit guard: RED 8/GREEN 8, local commit e856aa0, publish pending owner yes. [x]
- 2026-11-19 — langfuse-python PromptCache.invalidate prefix scope: RED 2/GREEN 2, local commit cc5d5f5, publish pending owner yes. [x]
- 2026-11-19 — Published langfuse-python PR #2142 after owner yes: branch `fix/prompt-cache-invalidate-prefix` (`cc5d5f5`) pushed to `stussysenik/langfuse-python` and read back; PR OPEN/MERGEABLE/un-merged, commit `verified: true`, CLA/evaluate/license checks pass. Body uses the target template with inline repro; no `Fixes #`. [x]
- TypeGPU PR #3389 branch synced 2026-11-20 — `fix/array-type-mismatch` refreshed from upstream main (`1c372942` → head `4bce8e4f`) via fork temp-ref merge; BEHIND cleared to BLOCKED/MERGEABLE, awaiting maintainer review, pullfrog CI pending. No review replies. Record: `issues/typegpu/typegpu-3251-pr.md`. [ ]
- 2026-11-20 — penpot #13192/#13194 diff-only reviews on disk with draft bodies; both clean, zero-review; posting held on owner yes. Records: `issues/penpot/penpot-13192.md`, `penpot-13194.md`. [x]
- 2026-11-20 — owner yes to post #13192 and #13194 COMMENT reviews, then verify both on the reviews API. [x]
- 2026-11-20 — Posted #13192 and #13194 COMMENT reviews as `stussysenik`; both verified `COMMENTED` on the reviews API at 02:02:18Z and 02:02:19Z. No code, no commit, no push. Records: `issues/penpot/penpot-13192.md`, `penpot-13194.md`. [x]
- 2026-11-20 — penpot #13193 diff-only review analysed; centering and light-theme contrast fixes both verified in source, no blocking findings. [x]
- 2026-11-20 — owner said "continue closing new Penpot PR issues"; treated as post authorization for this turn. [x]
- 2026-11-20 — Posted #13193 COMMENT review as `stussysenik`, verified `COMMENTED` on the reviews API at 02:10:28Z. Record: `issues/penpot/penpot-13193.md`. [x]
- 2026-11-20 — penpot #13160 diff-only review analysed; three shortcuts-doc cell fixes all verified in source, no blocking findings. [x]
- 2026-11-20 — #13160 COMMENT review drafted at /tmp, not posted; needs fresh owner yes (the prior yes was spent on #13193). [ ]
- 2026-11-20 — Posted #13160 COMMENT review as `stussysenik`, verified `COMMENTED` on the reviews API at 02:20:32Z; supersedes the pending item above. Record: `issues/penpot/penpot-13160.md`. [x]
- Two software-mansion PR fixes pushed 2026-11-20 — owner said "fix these", TypeGPU #3389 excluded. #1755 dependabot actions group (`53953f6`) and #658 full Gradle version catalog (`950ab1c`); both branch tips read back, PR heads match. No Gradle run (no Java), no PR body edits, no reviews. Records: `issues/starknet.py/starknet.py-1755.md`, `issues/starknet-jvm/starknet-jvm-658.md`. [x]
- 2026-11-20 — RNGH #4703: one-line docs fix (`disallowInterruption: true`), commit `0448bab` on `docs/native-gesture-disallow-interruption`, PR #4705 open on `main`. [x]
- 2026-11-20 — starknet.py #1738: codespell `Typos` workflow + regenerated lockfile + 3 typo fixes, commit `892bf089` on `ci/typo-checks`, PR #1756 open on `development`. [x]
- 2026-11-20 — enriched-markdown #1208: reorder pending-style reset before emit in `toggleInlineStyle`, commit `aa9238c4` on `fix/android-inline-style-state`, PR #1219 open on `main`; no local Android toolchain, CI compiles. [x]
- 2026-11-20 — enriched-markdown #1216 dropped invalid on current `main` (hand-written JNI codegen stub removed 2026-10-22 in `52481e5d`); no PR, no comment. [x]
- 2026-11-22 — koota #324: selected from a pmndrs survey over runner-up #362; cloned `canary` at `c2497776`, set local identity, RED repro `expected [ 1069 ] to include 1067` (exit 1). [x]
- 2026-11-22 — koota #324: root-caused to per-generation AND of `or` masks; fixed three query paths (`passesStaticMasks`, `passesStaticBitmasks`, `scanMaskPages`), GREEN 14/14; full gates exit 0 (test 515/515 + 28/69/57, typecheck, lint, test:build 641). [x]
- 2026-11-22 — koota #324: record `issues/koota/koota-324.md` + `issues/README.md` row; local commit on `fix/or-across-generations`, not published. [x]
- 2026-11-22 — koota #324: mined 30 merged community PRs (`docs/koota-pr-conventions.md`, `docs/research/2026-11-22-koota-merged-prs-raw.md`), pushed `e7a6c638` to `stussysenik/koota:fix/or-across-generations` (verified), opened PR #368 against `canary` on owner go; OPEN/MERGEABLE, title and body aligned to mined conventions and read back, no CI checks reported yet. [x]
- 2026-11-22 — enriched-markdown #1217 SwiftPM CI build job: pushed `da8297d`, opened PR #1221 on `main`, read back OPEN with the template body, no review replies. [x]
- 2026-11-22 — TresJS / Vue / Vite openness and investment check: two read-only research files written, numbers independently re-run; Tres NO-GO, Vue CONDITIONAL best of three, Vite CONDITIONAL behind Vue, three.js top similar target. No target repo touched. [x] — `docs/research/2026-11-22-tresjs-vue-vite-target-check.md`, `docs/research/2026-11-22-similar-tresjs-vue-targets.md`.
- 2026-11-22 — vuejs/core #16402: fixed tokenizer truncating nested brackets in dynamic directive args; pushed `b1ce11f6` to `stussysenik/core-1:fix/nested-brackets-dynamic-arg` (tip read back, GitHub `verified: true`), opened PR #16405 on `main` on owner go; OPEN/MERGEABLE, body read back, full suite 4302 passed / 6 skipped, pre-push hook passed legitimately after building the global bundle + installing Playwright chromium. No issue comment or review reply. Record: `issues/vuejs-core/vuejs-core-16402.md`. [x]
- 2026-11-24 — harness-sdk #6334: owner overrode the claimant/abandoned stash decision — restored the idempotent-injection fix on `fix/skills-idempotent-injection` (commit `712aa1e`), pushed fork tip read back (`verified: true`), opened PR #6514 on `main`, claimant named in the PR, no issue comment or review reply; record `issues/harness-sdk/harness-sdk-6334.md`. [x]
- 2026-11-24 — harness-sdk #6321 record: replaced the stale "blocked on owner yes" Publishing section with the published PR #6511 facts. [x]
- 2026-11-24 — Ladybird high-merge triage: NO-GO, non-maintainer PRs banned outright; research file + journal line, local commit `db0886e` pushed and read back. [x] — `docs/research/2026-11-24-ladybird-high-merge-triage.md`
- 2026-11-24 — software-mansion high-merge triage: pick enriched-markdown #1191, runner-up reanimated #11486; #1216 confirmed stale. [x] — `docs/research/2026-11-24-software-mansion-high-merge-triage.md`
- 2026-11-24 — hardware-credit target screens: three read-only triages; pick ArduPilot #35276, runner-up OpenROAD #12405 (maintainer-assigned), Glasgow #1285 best credit but hard LLM ban. [x] — `docs/research/2026-11-24-hardware-{eda,eda-tools,robotics}-triage.md`
- 2026-11-24 — rc-select #1264: moved the autocomplete default fix upstream after yoyo837's CHANGES_REQUESTED on ant-design#59906; fork + clone, RED→GREEN, full gates exit 0, commit `0990851` pushed and read back, PR OPEN on `master`. Releases stay maintainer-side; no ant-design quick fix was unclaimed. [x] — `issues/ant-design/ant-design-59630.md`
- 2026-11-24 — ArduPilot #35276 GNSS fixed-offset OOB read fixed and published as PR https://github.com/ArduPilot/ardupilot/pull/35365 (base master, commit 473f469, fork tip read back); ASan RED exit 134 to GREEN exit 0, in-tree gtest 1 failed to 0 failed; CI pending at publication, full suite and SITL unverified locally. No issue comment or review reply. Record: issues/ardupilot/ardupilot-35276.md. [x]
- 2026-11-24 — ant-design #59841 Popover `unique` smooth transition, mirroring the shipped Tooltip path, published as PR https://github.com/ant-design/ant-design/pull/59980 (base master, commit `9318b41`, fork tip read back, MERGEABLE); RED→GREEN focused test, 28 suites / 635 tests, tsc + eslint + biome + remark clean; 10 files, 254/4 lines. No browser screenshots. No issue comment or review reply. Record: issues/ant-design/ant-design-59841.md. [x]
- 2026-11-24 — ant-design #48884 Sider breakpoint tokens fixed by deriving `dimensionMaxMap` from `screen<Breakpoint>Min - 0.02` via `useToken()`, published as PR https://github.com/ant-design/ant-design/pull/59981 (base master, commit `d7701ff`, fork tip read back, MERGEABLE); RED `991.98px` → GREEN `1299.98px`, Layout 8 suites / 82 tests, tsc + eslint + biome clean; 2 files, 55/11 lines. No browser screenshots. No issue comment or review reply. Record: issues/ant-design/ant-design-48884.md. [x]
- 2026-11-24 — Storybook #37735: Greptile P1 (deferred install misses a non-workspace config package) and P2 (test bypasses runFix/memfs) fixed on `fix/storybook-37355-eslint-plugin-package`; RED `expected [] to include '/root'` → GREEN 4/1, fresh gates 8 focused + 785 broad tests, tsc, oxfmt, oxlint all exit 0, 6 files +134/−42; local commit, fork push and owner-posted reply pending owner yes. [x] — `issues/storybook/storybook-37355.md`
- 2026-11-24 — Storybook #37488: Greptile P1 (empty `docgenSpecifier` bypasses installed TypeScript) fixed by `specifier || 'typescript'`; RED `expected null to deeply equal { version: '7.0.2' }` → GREEN 40/40, fresh gates 39 files / 787 tests, tsc, oxfmt, oxlint all exit 0, 2 files +26/−1; local commit `603553fd63`, fork push and owner-posted reply pending owner yes. [x] — `issues/storybook/storybook-branches.md`
