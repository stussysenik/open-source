# Issues — rundown by repo

Links only, per repo — this page is also the PR map: every table pairs the
issue with its PR and record (search `#2001` and you land on argent #1969).
Live upstream state verified 2026-11-17 against all open
issues and all 739 open PRs (title/body reference map). Paradev and argent PR
rows re-verified 2026-11-18 via `gh pr view`; all other repos remain at the
2026-11-17 check. Records moved into per-repo folders 2026-11-17 (argent moved
the same day); pre-move paths in `JOURNAL.md` are historical.

## ParadevAI/Paradev

| Issue | State (Paradev rows 2026-11-18) | PR | Record |
|---|---|---|---|
| [#6698](https://github.com/ParadevAI/Paradev/issues/6698) | issue open; PR #9887 OPEN, not draft, `BLOCKED`/`REVIEW_REQUIRED`, head `5dc64843`, no human review, maintainer edits on | [#9887](https://github.com/ParadevAI/Paradev/pull/9887) | [paradev/paradev-6698.md](paradev/paradev-6698.md) |
| [#9288](https://github.com/ParadevAI/Paradev/issues/9288) | issue open; PR #9888 OPEN, not draft, `BLOCKED`/`REVIEW_REQUIRED`, head `3896a3a5`, no human review, maintainer edits on, complementary to #6698 | [#9888](https://github.com/ParadevAI/Paradev/pull/9888) | [paradev/paradev-9288.md](paradev/paradev-9288.md) |
| [#8930](https://github.com/ParadevAI/Paradev/issues/8930) | open; claimed by sharmis-tp 2026-11-04, no PR yet | — | [paradev/paradev-8930.md](paradev/paradev-8930.md) |
| [#9039](https://github.com/ParadevAI/Paradev/issues/9039) | open; open PR #9130 fixes it; #9052 removes the setting | [#9130](https://github.com/ParadevAI/Paradev/pull/9130) (not ours) | [paradev/paradev-9039.md](paradev/paradev-9039.md) |
| [#9683](https://github.com/ParadevAI/Paradev/issues/9683) | open; open PR #9850 fixes it | [#9850](https://github.com/ParadevAI/Paradev/pull/9850) (not ours) | [paradev/paradev-9683.md](paradev/paradev-9683.md) |
| [#9271](https://github.com/ParadevAI/Paradev/issues/9271) | issue open; PR #9821 CLOSED unmerged 2026-11-18 (not merged, head `240aca093`, `DIRTY`) | [#9821](https://github.com/ParadevAI/Paradev/pull/9821) (ours) | [paradev/paradev-9271.md](paradev/paradev-9271.md) |
| [#4987](https://github.com/ParadevAI/Paradev/issues/4987) | open; blocked | [#9489](https://github.com/ParadevAI/Paradev/pull/9489) (not ours, fixes it) | [paradev/paradev-4987-blocked.md](paradev/paradev-4987-blocked.md) |
| [#9669](https://github.com/ParadevAI/Paradev/issues/9669) | open, deferred | — | no record yet |

Our published PRs: #6698 → [#9887](https://github.com/ParadevAI/Paradev/pull/9887), #9288 → [#9888](https://github.com/ParadevAI/Paradev/pull/9888), both 2026-11-17 and both still open/unmerged at 2026-11-18. #9271 → [#9821](https://github.com/ParadevAI/Paradev/pull/9821) was closed unmerged 2026-11-18. Still local: #8930 `fa620737e`. Duplicates, do not publish: `eca8284c0` (#9039) and `b47c70fbc` (#9683). PR body drafts live inside each record.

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

## software-mansion/cairols

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#1427](https://github.com/software-mansion/cairols/issues/1427) | issue open; PR #1452 MERGED 2026-11-20; cairols-only slice | [#1452](https://github.com/software-mansion/cairols/pull/1452) (ours) | [cairols/cairols-1427.md](cairols/cairols-1427.md) |

## software-mansion/starknet.py

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#1736](https://github.com/software-mansion/starknet.py/issues/1736) | PR #1755 MERGED 2026-11-23 | [#1755](https://github.com/software-mansion/starknet.py/pull/1755) (ours) | [starknet-py/starknet-py-1736.md](starknet-py/starknet-py-1736.md) |
| [#1737](https://github.com/software-mansion/starknet.py/issues/1737) | PR #1761 OPEN, MERGEABLE, head `3630689`, base `development` | [#1761](https://github.com/software-mansion/starknet.py/pull/1761) (ours) | [starknet-py/starknet-py-1737.md](starknet-py/starknet-py-1737.md) |

## software-mansion/agentic-engineering

| Issue | State (2026-11-18) | PR | Record |
|---|---|---|---|
| [#48](https://github.com/software-mansion/agentic-engineering/issues/48) | issue open; PR #49 OPEN, MERGEABLE, `REVIEW_REQUIRED`, head `b94321e6cf`, no CI workflows on fork | [#49](https://github.com/software-mansion/agentic-engineering/pull/49) (ours) | [agentic-engineering/agentic-engineering-48.md](agentic-engineering/agentic-engineering-48.md) |

## software-mansion/starknet-jvm

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#652](https://github.com/software-mansion/starknet-jvm/issues/652) | PR #658 MERGED 2026-11-23 | [#658](https://github.com/software-mansion/starknet-jvm/pull/658) (ours) | [starknet-jvm/starknet-jvm-652.md](starknet-jvm/starknet-jvm-652.md) |
| [#648](https://github.com/software-mansion/starknet-jvm/issues/648) | PR #661 OPEN, MERGEABLE, head `5dc14ef`, base `main` | [#661](https://github.com/software-mansion/starknet-jvm/pull/661) (ours) | [starknet-jvm/starknet-jvm-648.md](starknet-jvm/starknet-jvm-648.md) |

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
| [#59805](https://github.com/ant-design/ant-design/issues/59805) | open; maintainer sent the same fix upstream; open upstream PR `react-slick#127` | — (SKIPPED; closed antd #59806 was the same fix) | [ant-design/ant-design-59805.md](ant-design/ant-design-59805.md) |

## ggml-org/llama.cpp

| Issue | State (2026-11-18) | PR | Record |
|---|---|---|---|
| [#32401](https://github.com/ggml-org/llama.cpp/issues/32401) | open; local fix on `fix/iq3-s-zero-subblock`, RED->GREEN and all gates green, no commit/push/PR | — | [llama-cpp/llama-cpp-32401.md](llama-cpp/llama-cpp-32401.md) |
| [#32335](https://github.com/ggml-org/llama.cpp/issues/32335) | open; local fix in worktree `~/Desktop/llama.cpp-json`, branch `fix/json-parse-error-no-echo`, RED->GREEN and server suite green, no commit/push/PR | — | [llama-cpp/llama-cpp-32335.md](llama-cpp/llama-cpp-32335.md) |

## ml-explore/mlx

| Issue | State (2026-11-18) | PR | Record |
|---|---|---|---|
| [#4905](https://github.com/ml-explore/mlx/issues/4905) | open; local fix on `fix/argmax-argmin-0d-keepdims`, uncommitted, no push/PR; claim CLEAR | — | [mlx/mlx-4905.md](mlx/mlx-4905.md) |
| [#4800](https://github.com/ml-explore/mlx/issues/4800) | open; local fix saved as a patch for `fix/qqmm-nvfp4-cpu-global-scale`, uncommitted, no push/PR; claim CLEAR | — | [mlx/mlx-4800.md](mlx/mlx-4800.md) |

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

## Qiskit/qiskit

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#17459](https://github.com/Qiskit/qiskit/issues/17459) | patched locally; RED 1 → GREEN 0; no PR — agent posting forbidden by CONTRIBUTING.md | — | [qiskit/qiskit-17459.md](qiskit/qiskit-17459.md) |

## FreeCAD/FreeCAD

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#34572](https://github.com/FreeCAD/FreeCAD/issues/34572) | PR #34633 OPEN, MERGEABLE, head `9e7f707`, unsigned, responsibility checkbox unchecked | [#34633](https://github.com/FreeCAD/FreeCAD/pull/34633) (ours) | [freecad/freecad-34572.md](freecad/freecad-34572.md) |
| [#34416](https://github.com/FreeCAD/FreeCAD/issues/34416) | PR #34634 OPEN, MERGEABLE, head `e7af1c6`, responsibility checkbox unchecked | [#34634](https://github.com/FreeCAD/FreeCAD/pull/34634) (ours) | [freecad/freecad-34416.md](freecad/freecad-34416.md) |
| [#34384](https://github.com/FreeCAD/FreeCAD/issues/34384) | PR #34635 OPEN, MERGEABLE, head `99fce41`, responsibility checkbox unchecked | [#34635](https://github.com/FreeCAD/FreeCAD/pull/34635) (ours) | [freecad/freecad-34384.md](freecad/freecad-34384.md) |
| [#34607](https://github.com/FreeCAD/FreeCAD/issues/34607) | PR #34636 OPEN, MERGEABLE, head `d6f48a7`, responsibility checkbox unchecked | [#34636](https://github.com/FreeCAD/FreeCAD/pull/34636) (ours) | [freecad/freecad-34607.md](freecad/freecad-34607.md) |
| [#34383](https://github.com/FreeCAD/FreeCAD/issues/34383) | PR #34637 OPEN, MERGEABLE, head `7f68781`, responsibility checkbox unchecked | [#34637](https://github.com/FreeCAD/FreeCAD/pull/34637) (ours) | [freecad/freecad-34383.md](freecad/freecad-34383.md) |
| [#33978](https://github.com/FreeCAD/FreeCAD/issues/33978) | PR #34638 OPEN, MERGEABLE, head `b1a744d`, responsibility checkbox unchecked | [#34638](https://github.com/FreeCAD/FreeCAD/pull/34638) (ours) | [freecad/freecad-33978.md](freecad/freecad-33978.md) |

## software-mansion/react-native-svg

| Issue | State (2026-11-26) | PR | Record |
|---|---|---|---|
| [#3067](https://github.com/software-mansion/react-native-svg/issues/3067) | PR OPEN, `BLOCKED`, head `cac7f8e`, first fork PR | [#3137](https://github.com/software-mansion/react-native-svg/pull/3137) (ours) | [react-native-svg/react-native-svg-3067.md](react-native-svg/react-native-svg-3067.md) |
