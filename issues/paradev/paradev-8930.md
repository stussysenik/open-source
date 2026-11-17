# Paradev #8930 — Markdown preview loses scroll position

- Issue: https://github.com/ParadevAI/Paradev/issues/8930
- State: open; sharmis-tp claimed 2026-11-04 on the issue; no upstream PR as of 2026-11-17.
- Signal: bot triage confirms the gap in code; no maintainer comment.

## Root cause

Center-area tabs unmount on switch. `MarkdownPreviewView` owns its scroll
container and never calls `getPaneScrollState` / `savePaneScrollState`, unlike
`CodeView`. Every remount starts at `scrollTop = 0`.

## Change

- Commit `fa620737e` `fix(desktop): restore markdown scroll` on local branch
  `fix/markdown-scroll-restore`, from pristine `db5c02dd6`. No push, no PR.
- New `useMarkdownPreviewScroll` hook: restore once per key on mount, reassert
  after layout, save on scroll. Embedded previews opt out.
- `MarkdownPreviewView` wires the hook with a `markdown` view key; the cache
  type gains that view id and exports its clear helper for tests.
- Five files, 139 insertions, 3 deletions.

## Verification

- Red first: both hook tests failed before the hook existed.
- `useMarkdownPreviewScroll.test.tsx` — 2 pass, 0 fail (run from `apps/desktop`).
- `paneScrollStateCache.test.ts` — 3 pass, 0 fail.
- `bun run lint` exit 0; `bun run typecheck` 42/42.

## Scope note

The diff-view half of #8930 (one-shot restore before content settles) is not
addressed. This PR fixes the confirmed Markdown half only; keep #8930 open.

## Activity

- 2026-11-17 — Re-verified against all 739 open PRs (title/body map): no
  open PR references #8930. `sharmis-tp` commented 2026-11-04T11:08 on the
  issue ("I'd like to work on this if no one else is") with a plan matching
  the triage note. The local `fix/markdown-scroll-restore` branch is ready;
  shipping it races a claimant. Owner decides whether to ship anyway.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 0 — Triage hold (sharmis-tp claimed upstream 2026-11-04; local commit fa620737e stays unpublished while claimed).
