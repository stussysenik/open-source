# Issues — rundown by repo

Links only, per repo — this page is also the PR map: every table pairs the
issue with its PR and record (search `#2001` and you land on argent #1969).
Live upstream state verified 2026-11-17 against all open
issues and all 739 open PRs (title/body reference map). Paradev and argent PR
rows re-verified 2026-11-18 via `gh pr view`; all other repos remain at the
2026-11-17 check. Records moved into per-repo folders 2026-11-17 (argent moved
the same day); pre-move paths in `JOURNAL.md` are historical.

## strands-agents/harness-sdk

| Issue | State (2026-11-24) | PR | Record |
|---|---|---|---|
| [#6321](https://github.com/strands-agents/harness-sdk/issues/6321) | open; fixed locally, publish held on owner yes | — | [harness-sdk/harness-sdk-6321.md](harness-sdk/harness-sdk-6321.md) |
| [#6334](https://github.com/strands-agents/harness-sdk/issues/6334) | open; competing claimant `ishtiaq-ahmed-dev`, surface before publishing | — | no record yet |

Mined conventions: `docs/harness-sdk-conventions.md`; evidence:
`docs/research/2026-11-24-harness-sdk-merged-prs.md`.

## ParadevAI/Paradev

| Issue | State (Paradev rows 2026-11-18) | PR | Record |
|---|---|---|---|
| [#6698](https://github.com/ParadevAI/Paradev/issues/6698) | issue open; PR #9887 still OPEN/unmerged (superseded by merged #10133 2026-11-22), no human review | [#9887](https://github.com/ParadevAI/Paradev/pull/9887) | [paradev/paradev-6698.md](paradev/paradev-6698.md) |
| [#9288](https://github.com/ParadevAI/Paradev/issues/9288) | issue open; PR #9888 still OPEN/unmerged (superseded by merged #10133 2026-11-22), no human review, complementary to #6698 | [#9888](https://github.com/ParadevAI/Paradev/pull/9888) | [paradev/paradev-9288.md](paradev/paradev-9288.md) |
| #6698 / #9288 | maintainer PR #10133 MERGED 2026-11-22 over #9887/#9888; credit by name, code not used | [#10133](https://github.com/ParadevAI/Paradev/pull/10133) | [paradev/paradev-10133.md](paradev/paradev-10133.md) |
| [#8930](https://github.com/ParadevAI/Paradev/issues/8930) | open; claimed by sharmis-tp 2026-11-04, no PR yet | — | [paradev/paradev-8930.md](paradev/paradev-8930.md) |
| [#9039](https://github.com/ParadevAI/Paradev/issues/9039) | open; open PR #9130 fixes it; #9052 removes the setting | [#9130](https://github.com/ParadevAI/Paradev/pull/9130) (not ours) | [paradev/paradev-9039.md](paradev/paradev-9039.md) |
| [#9683](https://github.com/ParadevAI/Paradev/issues/9683) | open; open PR #9850 fixes it | [#9850](https://github.com/ParadevAI/Paradev/pull/9850) (not ours) | [paradev/paradev-9683.md](paradev/paradev-9683.md) |
| [#9271](https://github.com/ParadevAI/Paradev/issues/9271) | issue open; PR #9821 CLOSED unmerged 2026-11-18 (not merged, head `240aca093`, `DIRTY`) | [#9821](https://github.com/ParadevAI/Paradev/pull/9821) (ours) | [paradev/paradev-9271.md](paradev/paradev-9271.md) |
| [#4987](https://github.com/ParadevAI/Paradev/issues/4987) | open; blocked | [#9489](https://github.com/ParadevAI/Paradev/pull/9489) (not ours, fixes it) | [paradev/paradev-4987-blocked.md](paradev/paradev-4987-blocked.md) |
| [#9669](https://github.com/ParadevAI/Paradev/issues/9669) | open, deferred | — | no record yet |

Our published PRs: #6698 → [#9887](https://github.com/ParadevAI/Paradev/pull/9887), #9288 → [#9888](https://github.com/ParadevAI/Paradev/pull/9888), both 2026-11-17 and both still open/unmerged at 2026-11-22 — superseded by maintainer PR [#10133](https://github.com/ParadevAI/Paradev/pull/10133) merged 2026-11-22 (analysis: [paradev-10133.md](paradev/paradev-10133.md)). #9271 → [#9821](https://github.com/ParadevAI/Paradev/pull/9821) was closed unmerged 2026-11-18. Still local: #8930 `fa620737e`. Duplicates, do not publish: `eca8284c0` (#9039) and `b47c70fbc` (#9683). PR body drafts live inside each record.

## payloadcms/payload

| Issue | State (2026-11-18) | PR | Record |
|---|---|---|---|
| [#19690](https://github.com/payloadcms/payload/issues/19690) | open | [#19695](https://github.com/payloadcms/payload/pull/19695) (ours; open, un-merged) | [payload-first-pr.md](../docs/payload-first-pr.md) |
| [#19482](https://github.com/payloadcms/payload/issues/19482) | open | [#19696](https://github.com/payloadcms/payload/pull/19696) (ours; open, un-merged) | [payload/payload-19482.md](payload/payload-19482.md) |
| [#15740](https://github.com/payloadcms/payload/issues/15740) | open | [#19698](https://github.com/payloadcms/payload/pull/19698) (ours; open, un-merged) | [payload/payload-15740.md](payload/payload-15740.md) |
| [#16683](https://github.com/payloadcms/payload/issues/16683) | open | [#19699](https://github.com/payloadcms/payload/pull/19699) (ours; open, un-merged) | [payload/payload-16683.md](payload/payload-16683.md) |
| [#18285](https://github.com/payloadcms/payload/issues/18285) | open | [#19700](https://github.com/payloadcms/payload/pull/19700) (ours; open, un-merged) | [payload/payload-18285.md](payload/payload-18285.md) |
| [#16797](https://github.com/payloadcms/payload/issues/16797) | open | [#19701](https://github.com/payloadcms/payload/pull/19701) (ours; open, un-merged) | [payload/payload-16797.md](payload/payload-16797.md) |
| [#14328](https://github.com/payloadcms/payload/issues/14328) | open | [#19702](https://github.com/payloadcms/payload/pull/19702) (ours; open, un-merged) | [payload/payload-14328.md](payload/payload-14328.md) |
| [#16477](https://github.com/payloadcms/payload/issues/16477) | open | [#19703](https://github.com/payloadcms/payload/pull/19703) (ours; open, un-merged) | [payload/payload-16477.md](payload/payload-16477.md) |

## storybookjs/storybook

| Issue | State (2026-11-17) | PR | Record |
|---|---|---|---|
| [#37377](https://github.com/storybookjs/storybook/issues/37377) | open | [#37488](https://github.com/storybookjs/storybook/pull/37488) (ours) | [storybook/storybook-37377.md](storybook/storybook-37377.md) |
| [#37381](https://github.com/storybookjs/storybook/issues/37381) | open | [#37487](https://github.com/storybookjs/storybook/pull/37487) (ours) | [storybook/storybook-37381.md](storybook/storybook-37381.md) |
| [#37355](https://github.com/storybookjs/storybook/issues/37355) | open; no upstream PR | — | [storybook/storybook-37355.md](storybook/storybook-37355.md) |
| [#37373](https://github.com/storybookjs/storybook/issues/37373) | open; no upstream PR; local draft only | — | [storybook-37373-pr-body.md](storybook/storybook-37373-pr-body.md) |
| [#37382](https://github.com/storybookjs/storybook/issues/37382) | open; no upstream PR; local draft only | — | [storybook-37382-pr-body.md](storybook/storybook-37382-pr-body.md) |

Branch/PR map: [storybook-branches.md](storybook/storybook-branches.md).

## software-mansion/TypeGPU

| Issue | State (2026-11-17) | PR | Record |
|---|---|---|---|
| [#3251](https://github.com/software-mansion/TypeGPU/issues/3251) | open | [#3389](https://github.com/software-mansion/TypeGPU/pull/3389) (ours) | [typegpu/typegpu-3251.md](typegpu/typegpu-3251.md) |

Related: [#2521](https://github.com/software-mansion/TypeGPU/issues/2521)
(same root cause, still open). Prior attempts:
[#3302](https://github.com/software-mansion/TypeGPU/pull/3302) (maintainer-closed),
[#3323](https://github.com/software-mansion/TypeGPU/pull/3323) (author-closed).

## pmndrs/koota

| Issue | State (2026-11-22) | PR | Record |
|---|---|---|---|
| [#324](https://github.com/pmndrs/koota/issues/324) | published 2026-11-22 as [PR #368](https://github.com/pmndrs/koota/pull/368) (OPEN, MERGEABLE, base `canary`) | — | [koota/koota-324.md](koota/koota-324.md) |

Fix: `Or(A, B)` was ANDed across bitmask generations, degrading to `A, B` after
~32 traits; three query paths now accumulate the Or hit across groups. RED→GREEN,
full gates exit 0. Runner-up #362 not chosen. PR conventions not yet mined —
first task on publishing authorization.

## software-mansion (unoccupied sweep, published 2026-11-20)

| Issue | State (2026-11-20) | PR | Record |
|---|---|---|---|
| [#4703](https://github.com/software-mansion/react-native-gesture-handler/issues/4703) | open; docs fix | [#4705](https://github.com/software-mansion/react-native-gesture-handler/pull/4705) (ours; open on `main`, `0448babc`) | [react-native-gesture-handler/react-native-gesture-handler-4703.md](react-native-gesture-handler/react-native-gesture-handler-4703.md) |
| [#1738](https://github.com/software-mansion/starknet.py/issues/1738) | open; maintainer-requested typo CI | [#1756](https://github.com/software-mansion/starknet.py/pull/1756) (ours; open on `development`, `892bf089`) | [starknet.py/starknet.py-1738.md](starknet.py/starknet.py-1738.md) |
| [#1208](https://github.com/software-mansion/enriched-markdown/issues/1208) | open; Android state bug | [#1219](https://github.com/software-mansion/enriched-markdown/pull/1219) (ours; open on `main`, `aa9238c4`) | [enriched-markdown/enriched-markdown-1208.md](enriched-markdown/enriched-markdown-1208.md) |
| [#1217](https://github.com/software-mansion/enriched-markdown/issues/1217) | open; SwiftPM CI gap | [#1221](https://github.com/software-mansion/enriched-markdown/pull/1221) (ours; open on `main`, `da8297d`) | [enriched-markdown/enriched-markdown-1217.md](enriched-markdown/enriched-markdown-1217.md) |

Selected from `docs/research/2026-11-20-software-mansion-unoccupied.md`. Dropped:
[#1216](https://github.com/software-mansion/enriched-markdown/issues/1216) — invalid on current `main` (hand-written JNI stub removed 2026-10-22), no PR; evidence in the #1208 record. No review replies on any of the three PRs.

## nexu-io/open-design

| Issue | State (2026-11-17) | PR | Record |
|---|---|---|---|
| [#9481](https://github.com/nexu-io/open-design/issues/9481) | open; nettee APPROVED 2026-11-17 | [#9490](https://github.com/nexu-io/open-design/pull/9490) (ours; CI green, merge pending owner) | [open-design/open-design-9481.md](open-design/open-design-9481.md) |
| [#9487](https://github.com/nexu-io/open-design/issues/9487) | implemented locally 2026-11-17, not pushed | — | [open-design/open-design-9487.md](open-design/open-design-9487.md) |

## software-mansion/argent

| Issue | State (argent rows 2026-11-18) | PR | Record |
|---|---|---|---|
| [#1969](https://github.com/software-mansion/argent/issues/1969) | issue open; hubgan CHANGES_REQUESTED 2026-11-17 (trace-download regression), fix since pushed as head `df9b249`, awaiting his re-review | [#2001](https://github.com/software-mansion/argent/pull/2001) (ours; OPEN, not draft, `BLOCKED`/`CHANGES_REQUESTED`) | [argent/argent-1969.md](argent/argent-1969.md) |
| [#1971](https://github.com/software-mansion/argent/issues/1971) | issue open; PR OPEN, not draft (earlier "still draft" reading stale), `BLOCKED`/`REVIEW_REQUIRED`, zero reviews, head `63858cbb` | [#2002](https://github.com/software-mansion/argent/pull/2002) (ours; ready-for-review, no reviewer replies without owner yes) | [argent/argent-1971.md](argent/argent-1971.md) |

## anomalyco/opencode

| Issue | State (2026-11-17) | PR | Record |
|---|---|---|---|
| [#63541](https://github.com/anomalyco/opencode/issues/63541) | bot-reproduced, unclaimed; local candidate fix, Linux visual verification pending; claim draft awaiting owner | — | [opencode/opencode-63541.md](opencode/opencode-63541.md) |

## ant-design/ant-design

| Issue | State (2026-11-18) | PR | Record |
|---|---|---|---|
| [#59630](https://github.com/ant-design/ant-design/issues/59630) | open, 5 comments, maintainer-agreed `off` default, zero open PR refs at push | [#59906](https://github.com/ant-design/ant-design/pull/59906) (ours; OPEN, base `feature`, MERGEABLE, un-merged) | [ant-design/ant-design-59630.md](ant-design/ant-design-59630.md) |
| [#59841](https://github.com/ant-design/ant-design/issues/59841) | open, 1 comment, unclaimed; smallest candidate in triage | [#59980](https://github.com/ant-design/ant-design/pull/59980) (ours; OPEN, base `master`, MERGEABLE, un-merged) | [ant-design/ant-design-59841.md](ant-design/ant-design-59841.md) |
| [#48884](https://github.com/ant-design/ant-design/issues/48884) | open, 9 comments, last updated 2025-05-09, no linked PR | [#59981](https://github.com/ant-design/ant-design/pull/59981) (ours; OPEN, base `master`, MERGEABLE, un-merged) | [ant-design/ant-design-48884.md](ant-design/ant-design-48884.md) |

## penpot/penpot

| Issue | State (2026-11-19) | PR | Record |
|---|---|---|---|
| [#13134](https://github.com/penpot/penpot/issues/13134) | open, `needs triage`, no milestone, 0 comments; fix committed and pushed to fork `issue-13134` @ `0ed616d`, PR not published (milestone gates block) | — | [penpot/penpot-13134.md](penpot/penpot-13134.md) |

Fix: `ErrorResponse` type marks explicit plugin failures with `isError: true`.
Regression 14→15, full server suite 130/0, fmt/build/types clean, commit validators 7/7.
PR body draft in the record; publishing waits on a maintainer milestone + owner yes.

## oxcaml/oxcaml

| Issue | State (2026-11-19) | PR | Record |
|---|---|---|---|
| [#8111](https://github.com/oxcaml/oxcaml/issues/8111) | open, maintainer-written, 1 comment, labels `flambda2` + `dwarf and debugging`; PR #8185 open on `main`, MERGEABLE, closes the issue | [#8185](https://github.com/oxcaml/oxcaml/pull/8185) | [oxcaml/8111.md](oxcaml/8111.md) |

Fix: flambda2 `create_switch` normalises debuginfo on the dedup key when
debugging does not take precedence, so identical raise arms from two source
locations merge. Harness RED→GREEN, two fexpr-dump tests, full flambda2 suite
209 passed / 0 failed. PR opened after owner authorization; conventions in
`docs/oxcaml-pr-conventions.md`.

## langfuse/langfuse-python and langfuse/langfuse

| Issue | State (2026-11-19) | PR | Record |
|---|---|---|---|
| self-found: `auto_decorate_methods_with` unwraps staticmethods | PR #2141 OPEN, MERGEABLE, un-merged; head `stussysenik/langfuse-python`, no issue (repo blocks non-collaborator issue creation) | [#2141](https://github.com/langfuse/langfuse-python/pull/2141) | [langfuse/langfuse-python-staticmethod-auto-decorate.md](langfuse/langfuse-python-staticmethod-auto-decorate.md) |
| self-found: `PromptCache.invalidate` evicts name-prefixed prompts | PR #2142 OPEN, MERGEABLE, un-merged, `verified: true`; head `fix/prompt-cache-invalidate-prefix` @ `cc5d5f5` pushed and read back; no issue (repo blocks non-collaborator issue creation) | [#2142](https://github.com/langfuse/langfuse-python/pull/2142) | [langfuse/langfuse-python-prompt-cache-invalidate-prefix.md](langfuse/langfuse-python-prompt-cache-invalidate-prefix.md) |
| [#20449](https://github.com/langfuse/langfuse/issues/20449) | PR open, MERGEABLE, un-merged; awaits maintainer click | [#20456](https://github.com/langfuse/langfuse/pull/20456) | [langfuse/langfuse-20449.md](langfuse/langfuse-20449.md) |

## pydantic/logfire

| Issue | State (2026-11-19) | PR | Record |
|---|---|---|---|
| self-found: `truncate()` returns `length+1` | PR #2837 OPEN, MERGEABLE, un-merged; head `stussysenik/logfire` | [#2837](https://github.com/pydantic/logfire/pull/2837) | [logfire/logfire-db-statement-summary-max-length.md](logfire/logfire-db-statement-summary-max-length.md) |
| self-found: `truncate_sequence` overflows for short limits | local commit `e856aa0` on `fix/truncate-sequence-short-limit`, NOT pushed; no issue filed | — | [logfire/logfire-truncate-sequence-short-limit.md](logfire/logfire-truncate-sequence-short-limit.md) |

## vuejs/core

| Issue | State (2026-11-22) | PR | Record |
|---|---|---|---|
| [#16402](https://github.com/vuejs/core/issues/16402) | published 2026-11-22 as [PR #16405](https://github.com/vuejs/core/pull/16405) (OPEN, MERGEABLE, base `main`, head `b1ce11f6`) | [#16405](https://github.com/vuejs/core/pull/16405) | [vuejs-core/vuejs-core-16402.md](vuejs-core/vuejs-core-16402.md) |

Fix: tokenizer closed dynamic directive arguments at the first `]`, truncating
nested bracket expressions; a bracket-depth counter keeps the state until the
matching close. RED→GREEN, full suite 4302 passed / 6 skipped, check/lint clean.
Commit `b1ce11f6`, GitHub `verified: true`. No issue comment or review reply.

## PR body drafts

| Issue | Draft | PR |
|---|---|---|
| [#37373](https://github.com/storybookjs/storybook/issues/37373) | [storybook/storybook-37373-pr-body.md](storybook/storybook-37373-pr-body.md) | local only |
| [#37382](https://github.com/storybookjs/storybook/issues/37382) | [storybook/storybook-37382-pr-body.md](storybook/storybook-37382-pr-body.md) | local only |
| [#37355](https://github.com/storybookjs/storybook/issues/37355) | [storybook-37355-pr-body.md](storybook/storybook-37355-pr-body.md) | local only |
| [#37377](https://github.com/storybookjs/storybook/issues/37377) | [storybook-37377-pr-body.md](storybook/storybook-37377-pr-body.md) | [#37488](https://github.com/storybookjs/storybook/pull/37488) |
| [#37381](https://github.com/storybookjs/storybook/issues/37381) | [storybook-37381-pr-body.md](storybook/storybook-37381-pr-body.md) | [#37487](https://github.com/storybookjs/storybook/pull/37487) |
| [#3251](https://github.com/software-mansion/TypeGPU/issues/3251) | [typegpu/typegpu-3251-pr-body.md](typegpu/typegpu-3251-pr-body.md) | local only — [packet](typegpu/typegpu-3251-pr.md) |
| [#9481](https://github.com/nexu-io/open-design/issues/9481) | [open-design-9481-pr-body.md](open-design/open-design-9481-pr-body.md) | [#9490](https://github.com/nexu-io/open-design/pull/9490) |

Status values: `triaged`, `ready for code`, `local commit`, `in progress`,
`PR open`, `blocked`, `merged`, `closed not merged`.

Issue records are append-only in their activity log. The links above are the
fast path; each record keeps its own dated log.

Every record carries a lifecycle checklist pointer to
[CHECKLIST.md](CHECKLIST.md), the single home of the triage → fix → gates →
publish → review → close contract and the per-repo gate quick reference.

## software-mansion/react-native-svg

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#3067](https://github.com/software-mansion/react-native-svg/issues/3067) | PR OPEN, `BLOCKED`, head `cac7f8e`, first fork PR | [#3137](https://github.com/software-mansion/react-native-svg/pull/3137) (ours) | [react-native-svg/react-native-svg-3067.md](react-native-svg/react-native-svg-3067.md) |
