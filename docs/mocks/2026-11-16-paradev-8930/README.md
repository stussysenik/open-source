# Paradev issue #8930 — markdown preview loses scroll on tab switch

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/paradev/paradev-8930.md` · Issue: https://github.com/ParadevAI/Paradev/issues/8930

## Problem

Center-area tabs unmount on switch. `MarkdownPreviewView` owns its scroll
container and never calls `getPaneScrollState` / `savePaneScrollState`, unlike
`CodeView`. Every remount starts at `scrollTop = 0`. Scroll a long markdown
file, switch tabs, come back — the position is gone. Bot triage confirms the
gap; no maintainer comment. The diff-view half of the issue is separate.

## Root cause

Scroll persistence is per-view-key and lives in the pane scroll state cache.
`CodeView` writes its position through `savePaneScrollState` on scroll and
reads it back on mount. `MarkdownPreviewView` does neither, so the cache has no
entry for a markdown view. Unmount drops the only copy of `scrollTop` and the
remount has no restore step.

## Solution

Commit `fa620737e` `fix(desktop): restore markdown scroll` on local branch
`fix/markdown-scroll-restore`, based on pristine `db5c02dd6`. Five files,
+139/−3. No fork, push or PR.

- `useMarkdownPreviewScroll` — new hook: restore once per key on mount,
  reassert after layout, save on scroll; embedded previews opt out.
- `MarkdownPreviewView` — wires the hook with a `markdown` view key.
- Pane scroll state cache type gains the `markdown` view id and exports its
  clear helper for tests.
- `useMarkdownPreviewScroll.test.tsx` and `paneScrollStateCache.test.ts` —
  cover restore, reassert and cache behavior.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Scroll a long markdown file | No cache write for markdown | Position saved under `markdown` key | hook "saves on scroll" test |
| S2 | Switch tab, return | Remount at `scrollTop = 0` | Restored once per key, reasserted after layout | red hook tests failed before hook existed |
| S3 | Embedded preview | No cache write | Opts out; no cache entry | hook opt-out |
| S4 | Diff-view half of issue | One-shot restore still early | Unchanged — out of scope | issue stays open |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: both hook tests failed before the hook existed.
- `bun test useMarkdownPreviewScroll.test.tsx` (from `apps/desktop`) — 2 pass, 0 fail.
- `bun test paneScrollStateCache.test.ts` — 3 pass, 0 fail.
- `bun run lint` — exit 0. `bun run typecheck` — 42/42.

## Named gaps

- The diff-view half of the issue (one-shot restore before content settles) is
  not addressed. Keep the issue open.
- No maintainer comment on the upstream issue; bot triage only. No PR
  cross-reference at check time.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/paradev/paradev-8930.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
