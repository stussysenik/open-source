# ant-design #59805 — Carousel: off-screen slides stay keyboard-reachable

Status: screened and SKIPPED 2026-11-28. No PR opened, no fork push, no issue
comment. The working fix was reverted and the local branch deleted.

Issue: https://github.com/ant-design/ant-design/issues/59805

## The bug

`@ant-design/react-slick@2.0.0` sets `aria-hidden` on inactive and cloned slide
wrappers at `node_modules/@ant-design/react-slick/lib/track.js:116,144,167`, but
leaves focusable descendants in the tab order. Tab lands inside a slide that is
hidden from assistive technology.

## Local fix (built, verified, not published)

Antd-local `MutationObserver` in `components/carousel/index.tsx` mirrored
`aria-hidden` → `inert` on `.slick-slide`, reattached on `count` change, plus one
regression test in `components/carousel/__tests__/index.test.tsx`.

- RED: focused jest failed with `expect(element).toHaveAttribute("inert")`, received `null`.
- GREEN: focused test exit 0; Carousel 5 suites / 436 tests; vitest 36 tests.
- Gates: `tsc --noEmit`, eslint, biome all exit 0.
- 4 files, +115 lines; snapshot diff was only 55 `inert=""` additions.

## Why it was stopped

The live issue timeline carries two `cross-referenced` events that the local
antd-only PR snapshot could not see:

- `ant-design/ant-design#59806` — "fix(Carousel): keep focus out of aria-hidden
  slides", closed unmerged 2026-11-09. Its body and diff are the same inert +
  `MutationObserver` approach.
- `ant-design/react-slick#127` — "fix: make hidden slides inert so keyboard
  focus skips their controls", OPEN, `Fixes #59805`.

On #59806, maintainer QDyanbing wrote 2026-11-09: "这个问题不适合在 antd 侧修复，
应该先由上游修复，再由 antd 升级依赖。" ("This should be fixed upstream rather
than in antd. Once it's fixed, antd should update the dependency.") The author
closed it the same day and pointed at react-slick#127.

Publishing an antd wrapper fix against explicit maintainer direction is negative
value, however green the local gates. The upstream PR owns the fix; antd bumps
the dependency after it lands.

## Lesson

A zero-ref result from a target-only PR snapshot is not proof of an unclaimed
issue. Check the issue timeline for `cross-referenced` events and read
`.source.issue.repository.full_name`, then read the body and comments of any
closed PR found there. Recorded in `ULTIMATE.md` §16 as `antd-prior-art`.
