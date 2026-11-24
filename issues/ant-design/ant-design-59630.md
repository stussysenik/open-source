# ant-design #59630 → PR #59906 — Select no longer defaults to `autocomplete="new-password"`

Status: published 2026-11-18 as PR #59906; open, mergeable, un-merged. Base retargeted
2026-11-18 from `master` to `feature` at maintainer request (yoyo837, "feature branch
please").
PR: https://github.com/ant-design/ant-design/pull/59906
Issue: https://github.com/ant-design/ant-design/issues/59630
Fork `stussysenik/ant-design` (created 2026-11-18), branch
`fix/select-autocomplete-default-off`, signed commit `888f971e9` (`%G?` = G),
base now `feature`. Clone `~/Desktop/ant-design`.
PR body converted 2026-11-18 to ant-design's own `PULL_REQUEST_TEMPLATE.md`: four
sections, Bug fix checked, `Fixes #59630`, EN/ZH changelog.
Retarget verified: `git merge-tree --write-tree HEAD origin/feature` exit 0, no
conflict markers; post-retarget base `feature`, MERGEABLE, zero failing checks.

## The bug

`InternalSelect` passes `autoComplete={customAutoComplete ?? contextAutoComplete}`
to `RcSelect`. With neither an explicit prop nor a ConfigProvider override, the
value is `undefined`, so `@rc-component/select` falls back to its own default of
`new-password` in `src/SelectInput/Input.tsx`. Password managers interpret that
HTML value literally and offer a password generator on every Select.

## The fix

One line in `components/select/index.tsx:475`:
`autoComplete={customAutoComplete ?? contextAutoComplete ?? 'off'}`.
Explicit props and #59632's ConfigProvider `select.autoComplete` still win.

## Evidence

- RED: two default assertions in `components/select/__tests__/index.test.tsx`
  changed from `new-password` to `off`; focused jest failed 3/3 (expected `off`,
  received `new-password`).
- GREEN: after the fix, focused suite 76/76 pass; 332 snapshots across 53 files
  updated, all the same `new-password` → `off` swap on `ant-select-input`.
- Full `pnpm jest --config .jest.ts --no-cache`: 599 suites / 8311 tests /
  4115 snapshots pass, 0 failures.
- `tsc --noEmit` clean; eslint clean on changed TS files; prettier flags only
  pre-existing indentation at `index.tsx:106-108,141-149`, not the changed line.
- Non-visual (HTML attribute default) — no screenshots.

## Claim check

Rechecked live immediately before push: issue open, 5 comments, zero open PR
references. The 3 open PRs matching `new-password` are Input-password PRs
(#59369, #57980, #59377), unrelated. Maintainers agreed `off` is the better
default in the issue thread (yoyo837 and zombieJ, 2026-11-13). Upstream
react-component/select#1249 closed COMPLETED; upstream default unchanged, so
the fix belongs in the antd wrapper.

## Superseded 2026-11-24 — fix moved upstream

`yoyo837` requested changes on PR #59906 on 2026-11-24: "let's make the change
in rc-select and cut releases for Select, Cascader, and TreeSelect". QDyanbing
and zombieJ asked for the same in the inline thread. The wrapper patch above
is superseded; the source default now changes in rc-select.

Fork `stussysenik/select` created 2026-11-24, cloned to `~/Desktop/select`,
branch `fix/autocomplete-default-off`. One-line source change at
`src/SelectInput/Input.tsx:174` (`'new-password'` → `'off'`), plus the README
default and nine snapshots. RED at `tests/Select.test.tsx:1442`
(`Expected: "off", Received: "new-password"`), GREEN after the edit. Gates all
exit 0: 24 suites / 466 tests / 21 snapshots, `tsc`, `lint` (38 pre-existing
warnings, 0 errors), `compile`, prettier, `git diff --check`. Commit `0990851`
pushed and read back with `git ls-remote`.

Upstream PR: https://github.com/react-component/select/pull/1264 — OPEN,
`fix: default autocomplete to off`, base `master`, `Closes #1249`. npm releases
for `@rc-component/{select,cascader,tree-select}` stay maintainer-side; this
account has no publish rights. PR #59906 stays OPEN / CHANGES_REQUESTED; no
reviewer reply was posted.
