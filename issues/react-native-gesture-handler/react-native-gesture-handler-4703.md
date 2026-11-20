# software-mansion/react-native-gesture-handler #4703 — Native gesture docs let a wrapped ScrollView fire onPress after a swipe

Status: PR open 2026-11-20 — https://github.com/software-mansion/react-native-gesture-handler/pull/4705
against `main`, head `stussysenik:docs/native-gesture-disallow-interruption`,
commit `0448babc1e2b8f5e95da3f0cf12244b323c9a210`. OPEN, not draft, base `main`,
head SHA read back via `gh pr view` and `git ls-remote origin`. No review replies.
Clone: `/Users/senik/Desktop/react-native-gesture-handler` (shallow, fork as `origin`).

## Issue

Elehiggle, filed 2026-11-19, 0 comments, 0 assignees (merged contributor #4634).
The `useNativeGesture` docs example wraps a React Native `ScrollView` in a
`GestureDetector` with `useNativeGesture({})`. On Android, a fast swipe can
scroll the list and then fire an RNGH `Pressable` row's `onPress` on release;
React Native's own `Pressable` in the same list does not. RNGH's `ScrollView`
wrapper sets `disallowInterruption: true`; setting it on the wrapped list
stopped the extra presses. Issue asks the example to set it or explain when it
is needed.

Reporter's device table — 12 fast swipes (`input swipe`, 90 ms, 6 up then 6
down) per run, `onPress` calls counted:

| Setup | Xiaomi | Emulator |
|---|---|---|
| RNGH `Pressable`, RN `FlatList` + `useNativeGesture({})` | 9, 11, 9, 9 | 6, 3, 5, 5 |
| same + `disallowInterruption: true` | 0, 0, 0, 0 | 0, 0, 0, 0 |

## Change

`packages/docs-gesture-handler/docs/gestures/use-native-gesture.mdx:67`,
one line:

```diff
-  const nativeGesture = useNativeGesture({});
+  const nativeGesture = useNativeGesture({ disallowInterruption: true });
```

The page already documents `disallowInterruption` at line 110, so the edit
follows existing guidance. Docs-only, no native build or device needed.

## Evidence

- Selection: `docs/research/2026-11-20-software-mansion-unoccupied.md` — RNGH
  top pick, unoccupied; #4703 selected (docs-only, unassigned, uncollided).
- Collision check: #4670 claimed, #4656 upstream-root-caused, #4690 a different
  file — none touch `use-native-gesture.mdx`.
- Local validators: global pre-commit hook all checks passed; commit
  `0448bab` created clean, worktree clean afterwards. No device here — the
  before/after numbers come from the reporter's table above, not a local run.
- PR body uses the repo's `## Description` + `## Test plan` template, carries
  `Fixes #4703`, and states the no-local-device caveat honestly.

## Conventions

`docs/react-native-gesture-handler-pr-conventions.md`, mined 2026-11-20:
base `main`, squash merge, `## Description` + `## Test plan`, `Fixes #<n>`,
conventional title, CI green. Median community merge ~2.65d.

## Links

- Issue: https://github.com/software-mansion/react-native-gesture-handler/issues/4703
- PR: https://github.com/software-mansion/react-native-gesture-handler/pull/4705
- Commit: https://github.com/stussysenik/react-native-gesture-handler/commit/0448babc1e2b8f5e95da3f0cf12244b323c9a210
