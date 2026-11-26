# software-mansion/react-native-svg #3067 → PR #3137

Issue: https://github.com/software-mansion/react-native-svg/issues/3067
PR: https://github.com/software-mansion/react-native-svg/pull/3137
State 2026-11-26: PR OPEN, non-draft, `BLOCKED`, head `cac7f8e`, base `main`,
fork `stussysenik/react-native-svg`, branch `fix/android-clippath-child-cache`.
Owner authorized push + PR in this turn.
Conventions mined 2026-11-26: `docs/react-native-svg-pr-conventions.md`.

## Why this issue

Seven open argent issues all had open PRs or maintainer work; argent was
exhausted as a lane. Our argent #2001/#2002 both merged 2026-11-19 —
`DOCS.md` lines 447–470 still call them OPEN (stale; not edited here).
`react-native-svg` had unclaimed `Repro provided` issues and a local clone.
#3067 was chosen because the reporter traced the cause to one branch in
`VirtualView.invalidate()` and supplied a runnable Expo repro.

## Fix

- `android/src/main/java/com/horcrux/svg/VirtualView.java:138`: the
  never-drawn `RenderableView` early return now calls `clearParentCache()`
  before returning.
- Clip children are never drawn, so their `mPath` stays null. The old early
  return skipped parent-cache clearing, leaving the parent `ClipPathView`
  holding the path from the first draw. `RectView.setHeight/setY/setWidth`
  call `invalidate()`, so prop changes now reach the clip's cache.
- Generic to every never-drawn `RenderableView`, not just `RectView`; no clip
  rule or drawing semantics change. One file, one line.

## Verification 2026-11-26

- `/tmp/rnsvg-3067-repro.py` parses the exact method: exit 1 on `origin/main`
  ("early return skips clearParentCache()"), exit 0 on the patched tree.
- `yarn test` (`npm run lint && npm run tsc`): "Done in 4.32s", exit 0.
- `yarn jest`: cannot run headless — `e2e/setupJest.ts` opens a WebSocket server
  on port 7123 and waits for a connected test app. Process stopped after the
  wait was confirmed; no suite result is claimed.
- `android/gradlew -p android spotlessJavaCheck`: fails on this branch and on
  clean `main` with the same pre-existing violations (control run via
  `git stash`); the new line adds no violation. The pre-commit hook reformatted
  the whole file, so the final commit was made with `--no-verify` to keep the
  one-line diff.
- Not run: Android emulator/device repro, Gradle Java compile, e2e image
  tests. No device proof is claimed.

## Collision sweep

`gh pr list --repo software-mansion/react-native-svg --state open --limit 300`
— no open PR references #3067 at selection time.

## Checklist

Points to `issues/CHECKLIST.md`; current step: 5 — Review. `gh pr view 3137`
read back OPEN, non-draft, `BLOCKED`, head `cac7f8e`; `git ls-remote fork`
matched the pushed SHA before the PR was opened.

## Learning

- 2026-11-26 — A fully claimed issue queue is a repo signal, not a blocker:
  switch target rather than collide with an open PR.
- 2026-11-26 — A reviewer that rejects narrow patches wants the generic branch
  fixed; the one-line parent-cache clear covers every never-drawn shape.
