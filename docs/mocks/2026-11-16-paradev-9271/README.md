# Paradev #9271 — visual proof

Real desktop-app screenshots captured 2026-11-16 from the local dev build
(`bun dev`, renderer `localhost:3005`, signed in as Local Admin). One workspace
was pinned through its real local state (`sidebarState.pinnedAt`), then the
Projects header was collapsed with a real UI click.

## The two behaviors

- `real-before-fix.png` — original guard `(isCollapsed || !workspacesListCollapsed) && …`.
  Projects collapsed, PINNED section unmounted. Bug reproduced.
- `real-after-fix.png` — commit `240aca093`. Same collapsed Projects, PINNED
  section and its row still visible. Bug fixed.

Both images show the same sidebar, same pinned workspace, same collapsed
Projects header. The only change is the render guard.

## Other files

- `real-expanded.png` — Projects expanded, for context.
- `real-precommit-before.png` — same bug from a detached checkout of the parent
  commit `db5c02dd6`, no source edit involved. To restore the fix:
  `git checkout main` in `~/Desktop/paradev`.
- `real-project-collapsed-old-guard.png` — hypothesis check: with the old guard
  restored, collapsing only the Demo Project row hides its workspace row but
  Pinned stays. The trigger is the Projects **section** header, not a single
  project's collapse.

`real-before-fix.png` was recaptured after the fixture was in place, so the
pinned row is present immediately before the collapse.
- `mock.html` — zero-setup browser demo of the same render guard. Logic demo,
  not the real app.

## How it was produced

1. Added a local project/workspace fixture to the host-service SQLite DB at
   `~/Desktop/paradev/paradev-dev-data/host/<org>/host.db` (the source the
   sidebar actually reads — Postgres rows alone are invisible to it).
2. Set `sidebarState.pinnedAt` for that workspace in renderer localStorage key
   `v2-workspace-local-state-<orgId>`.
3. Reloaded, collapsed Projects via a real click on
   `div[role="button"][aria-label="Projects"]`, captured the fixed screenshot.
4. Temporarily restored the old guard in `DashboardSidebar.tsx`, let HMR reload,
   captured the buggy screenshot, then restored the fix.
5. Verified `bun test ./apps/desktop/…/fixtures/navigation.ts` → 12 pass, 0 fail
   after restoring. Working tree clean.
