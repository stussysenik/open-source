# opencode #64420 — removing theme from cli.json does not revert to default

Status: FIX COMPLETE 2026-11-18, gates green, NOT committed / pushed / PR'd —
owner-gated. Local commit pending on `~/Desktop/opencode` branch
`theme-config-reset`, cut from `origin/dev` `a40c6d7f6874ec10bc62985abdbcba46bab66256`.
Issue: https://github.com/anomalyco/opencode/issues/64420
No claim comment posted; no PR open for this issue as of the last live recheck.

## Why this issue

`reproduced`, `type/bug`, `area/tui`, `version/v2`, `platform/windows`.
Reporter `mezen`, opened 2026-11-17. Platform label is Windows, but the root
cause is in shared TUI context code and reproduces on macOS in a test.
Maintainer bot (`opencodejr[bot]`) reproduced on 2.3.0 and dev `a9a35b4` with
an `opencode-drive` script, screenshots and recording attached to the issue.
Re-checked 2026-11-18: issue OPEN, no cross-referenced PR, no PR search hit.

## Root cause — established in base code, not inferred

`packages/tui/src/context/theme.tsx` initialises `draft.active` to
`config.theme?.name ?? "opencode"` (line 139), but the reactive effect that
follows (lines 144–149) was:

```
const theme = config.theme?.name
if (!theme) return
setStore("active", theme)
```

When the `theme` key (or its `name`) is removed from `cli.json`, the watcher
re-applies the config, the effect re-runs, `theme` is `undefined`, and the
early return leaves `active` on the last explicitly applied theme. Init has a
default; the reactive path does not — that asymmetry is the bug. Manual
`set()` writes through to config (via `configState.update`), so the early
return guards no transient state and can be removed safely. `/reload` does not
help because it re-applies the same theme-less config.

## Fix

One line in `packages/tui/src/context/theme.tsx`:

```
const theme = config.theme?.name ?? "opencode"
// `if (!theme) return` removed
```

Same shape as the competitor's unpublished patch, but derived independently
from base code before comparing (their diff was used only as a file pointer).

## RED → GREEN evidence

Regression test in `packages/tui/test/cli/tui/theme-mode.test.tsx`, two cases
via `test.each(["theme", "name"])`: drive the real `ConfigProvider` →
`ThemeProvider` → rendered-text chain, switch to `tokyonight`, then delete
either `theme` or `theme.name` and assert the default is restored. Asserts the
resolved theme name, the resolved color, the actual rendered framebuffer
(`app.captureCharFrame()` contains `opencode <defaultColor>`), plus preserved
mode and lock.

- RED on base: both cases fail with `Expected: "opencode" / Received: "tokyonight"`; existing 5 tests pass.
- GREEN after fix: 7 pass / 0 fail, 46 expect() calls.
- Re-verified: reverted the fix → RED again (2 fail); restored → GREEN again.
- Adjacent theme/config suites (7 files): 86 pass / 0 fail, 3425 expect() calls.

## Gates (exact tree, repo-pinned toolchain)

- `bun run check` — 35/35 tasks PASS (bun 1.4.4 pinned by `packageManager`;
  local bun 1.3.12 lacks built-in `bun check`, so used the cached 1.4.4 binary
  with `/opt/homebrew/bin` (node v26.5.1) on PATH to clear a broken pnpm node shim).
- `bun run typecheck:tsc` — 33/33 PASS.
- Full TUI suite hits an unrelated OpenTUI runtime-plugin import stack overflow
  (SIGKILL); targeted suites plus `bun run check` are the gate for this change.
- `bun.lock` clean; `git status --short` shows only the two intended files.

## Competitor / claim state

Fork `1052326311` has unpublished branch `theme-config-reset` at
`0488d1cb157b5aae85047390d9b7b6d349a1d293`, based on older dev `a9a35b4`;
PR creation was blocked by a CreatePullRequest permission error. Our branch is
cut from current dev `a40c6d7f68`. Recheck live for a new PR before pushing.
