# ant-design #59841 → PR #59980 — Popover gains `unique` smooth transition

Status: published 2026-11-24 as PR #59980; OPEN, MERGEABLE, un-merged, base `master`.
PR: https://github.com/ant-design/ant-design/pull/59980
Issue: https://github.com/ant-design/ant-design/issues/59841
Fork `stussysenik/ant-design`, branch `feat/popover-unique`, commit
`9318b414605f936fa654901c83133477fa43d6d7` (`feat(popover): enable unique
transition`). Local identity `stussysenik
<35629779+stussysenik@users.noreply.github.com>`; fork tip read back after push.
PR body uses ant-design's own `PULL_REQUEST_TEMPLATE.md`: New feature checked,
`close #59841`, before/after, RED→GREEN and EN/ZH changelog table; read back
after creation.

## The ask

The reporter wants Popover to switch positions smoothly like Tooltip does.
Tooltip already ships a `unique` transition mode driven by ConfigProvider's
`popover.unique`-style config; Popover had no equivalent, so moving the pointer
between triggers snaps the popup instead of animating between placements.

## The fix

Mirrors the shipped Tooltip path rather than inventing a new mechanism:

- `components/config-provider/context.ts` and `index.tsx` carry a `unique`
  option through the shared config.
- `components/popover/index.tsx` consumes it and passes the corresponding
  internal prop.
- Adds a `smooth-transition` demo in both languages, API docs in
  `index.en-US.md` / `index.zh-CN.md`, a focused `unique.test.tsx`, and the two
  demo snapshots.

No new public API surface beyond the existing config pattern; default behavior
is unchanged when `unique` is not set.

## Evidence

- RED: the focused `unique.test.tsx` fails on unmodified `master`; GREEN after
  the source change.
- Focused + related suites: 28 suites passed, 1 skipped; 635 tests passed,
  7 skipped; 3 snapshots written, 424 passed.
- Gates exit 0: `tsc --noEmit`, `eslint`, `biome lint`, `remark`.
- Formatting errors reported by the full format check reproduce on unmodified
  `master` and are pre-existing, not introduced by this change.
- Diff: 10 files, 254 insertions, 4 deletions. Source is 12 insertions /
  4 deletions across 3 files (`config-provider/context.ts`,
  `config-provider/index.tsx`, `popover/index.tsx`); the rest is docs, demo,
  regression test and snapshots.
- Non-visual verification limit: no browser screenshots were captured. Evidence
  is DOM/behavior level plus the demo; the animation was not recorded from a
  real browser.

## Claim check

Rechecked live before publication: issue open with 1 comment, no linked open PR
claiming the work. Chose this item over the larger API-level and rc-owned
issues in the same triage because it is the smallest unclaimed candidate and
reuses an already-shipped Tooltip implementation. No issue comment or reviewer
reply was posted.
