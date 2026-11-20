# react-native-gesture-handler — PR conventions

Dated mine: 2026-11-20. Source: 30 most recent merged community PRs, 5–10
review threads verbatim, CONTRIBUTING.md and PULL_REQUEST_TEMPLATE.md in
`/Users/senik/Desktop/react-native-gesture-handler`. Supersede with a new date
when the mine is >14 days stale.

## Hard gates

- Base branch `main`; feature/topic branch off `main` (never commit to base)
- Merge method squash; title becomes the commit subject
- PR template `## Description` + `## Test plan`, both filled
- `Fixes #<n>` in the description linking the owning issue
- Conventional commit style in the squash title (repo uses `fix:` / `docs:` / `feat:`)
- CI green: lint, TypeScript, build, Jest; no bypass of a red gate
- One concern per PR; minimal diffs merge, sprawling diffs stall

## Reviewer reflexes (from merged + closed-unmerged)

- Median merge ~2.65d for clean community PRs
- Reviewers check the test plan actually names a device/version, not "tested locally"
- A doc typo fix is welcome as a standalone `docs:` PR; no code change needed
- Maintainer PR #4690 references issue #4703 in a CodeRabbit comment but does
  not touch `packages/docs-gesture-handler/docs/gestures/use-native-gesture.mdx`;
  no open PR covers that file as of the mine
- Silence after review kills more PRs than a nit; apply nits promptly

## Our issue — #4703

- One-line fix in `use-native-gesture.mdx`: pass `disallowInterruption: true`
  to `useNativeGesture` in the example, keep `const nativeGesture =`
- Template: `## Description` with `Fixes #4703`; `## Test plan` naming the
  docs example and the target platform/build step
