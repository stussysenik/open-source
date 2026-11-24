# ant-design #48884 → PR #59981 — Sider reads breakpoint tokens from theme

Status: published 2026-11-24 as PR #59981; OPEN, MERGEABLE, un-merged, base `master`.
PR: https://github.com/ant-design/ant-design/pull/59981
Issue: https://github.com/ant-design/ant-design/issues/48884
Fork `stussysenik/ant-design`, branch `fix/sider-theme-breakpoint`, commit
`d7701ffe00d9fa87d09300c0fdf639c30144faf7` (`fix(layout): derive sider
breakpoints from tokens`). Local identity `stussysenik
<35629779+stussysenik@users.noreply.github.com>`; fork tip read back after push.
PR body uses ant-design's own `PULL_REQUEST_TEMPLATE.md`: Bug fix checked,
`close #48884`, before/after query strings, RED→GREEN and EN/ZH changelog table;
read back after creation.

## The bug

`Sider` builds its responsive query from a module-level `dimensionMaxMap` of
hardcoded pixel values (`lg: '991.98px'`). `Grid.Row` reads the same breakpoints
from theme tokens through `responsiveObserver`, so a custom `screenLG` token in
ConfigProvider never reaches `Sider`. The reporter set `screenLG: 1300` and
still saw the collapse happen at 992px.

## The fix

- `components/layout/Sider.tsx` now derives every breakpoint from the matching
  `screen<Breakpoint>Min` token minus `0.02px` via `useToken()` from
  `../theme/internal`. Default tokens preserve the exact old values
  (`992 - 0.02 = 991.98`, etc.).
- The derived map is memoized and added to the `matchMedia` effect dependencies,
  so a theme change re-subscribes with the new query.
- First attempt destructured `[token] = useToken()` (the theme, not the token
  object) and produced `NaNpx`; corrected to `const [, token] = useToken()`
  before the GREEN run.

No API change.

## Evidence

- RED: `components/layout/__tests__/sider-breakpoint-token.test.tsx` on
  unmodified `master` failed with
  `Received array: ["screen and (max-width: 991.98px)", ...]` where
  `1299.98px` was expected.
- GREEN: same test plus `dynamic-breakpoint.test.tsx` — 2 suites, 2 tests passed.
- Full Layout suite: 8 suites passed, 82 tests passed, 2 skipped, 39 snapshots
  passed. The only console output is pre-existing Breadcrumb and deprecated
  component-token warnings.
- Gates exit 0: `tsc --noEmit`, `eslint`, `biome lint` on the changed files.
- Diff: 2 files, 55 insertions, 11 deletions — 16/11 in `Sider.tsx`, the
  remainder the 39-line regression test.
- Non-visual verification limit: no browser screenshots were captured. Evidence
  is the exact `matchMedia` query string; the responsive collapse itself was
  not driven in a real browser.

## Claim check

Rechecked live before publication: issue open with 9 comments, last updated
2025-05-09, no linked open PR. Chosen as an antd-local bug (the hardcoded map
lives in antd, not in a rc package), unlike the other triaged items that belong
in rc-tabs, rc-picker, rc-image or rc-select. No issue comment or reviewer reply
was posted.
