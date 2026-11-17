# Paradev #9271 — Pinned hides when Projects collapses

Treatment date: 2026-11-16 · Status: fix local at `240aca093`; PR closed on owner request, no open PR
Canonical record: `issues/paradev/paradev-9271.md` · Issue: https://github.com/ParadevAI/Paradev/issues/9271

## Problem

Collapsing the Projects section in the desktop sidebar hides the entire Pinned
section — its header and rows. Pinned has its own collapse flag
(`collapsed.pinned`), so the two sections should be independent. Sessions
already behaves that way. Fix lives in `~/Desktop/paradev`.

## Root cause

`DashboardSidebar.tsx:430-436` wraps `<DashboardSidebarPinnedSection>` in
`(isCollapsed || !workspacesListCollapsed) && (...)`. Collapsing the Projects
header sets `workspacesListCollapsed` (from `collapsed.workspaces`,
`DashboardSidebar.tsx:197-199`), so the guard unmounts Pinned. Pinned already
reads its own `collapsed.pinned` at
`DashboardSidebarPinnedSection.tsx:50-52`.

Sessions at `DashboardSidebar.tsx:437-445` has no such wrapper. Commit
`961cb5a01` (Paradev PR #6871) decoupled Sessions; Pinned was left behind. The shortcut at
`useDashboardSidebarShortcuts.ts:152-158` toggles `workspaces` for a pinned
target because Pinned would otherwise not render — a workaround for the
defect, locked in by `fixtures/navigation.ts:169-189`.

## Solution

Commit `240aca093` on branch `fix/sidebar-pinned` in `~/Desktop/paradev`, parent
`db5c02dd6`. Three files, no refactor, no new component, no dependency. Paradev
PR #9821 was closed unmerged on owner request; the owner writes the next
message. No reviewer replies were posted.

- `DashboardSidebar.tsx:430-436` — render `<DashboardSidebarPinnedSection>`
  unconditionally. Both Projects gates (`:460`, `:478`) stay.
- `useDashboardSidebarShortcuts.ts:152-158` — delete the comment and the
  `collapsed.workspaces` toggle. Keep the `collapsed.pinned` toggle.
- `fixtures/navigation.ts:169-189` — invert the assertion: with
  `workspaces: true, pinned: false`, a pinned target leaves
  `collapsed.workspaces === true`.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Collapse Projects section | old guard unmounts PINNED header + row | PINNED and its row stay | `real-before-fix.png`, `real-after-fix.png` |
| S2 | Collapse one project row | its workspace row hides, PINNED stays | same — trigger is the section header | `real-project-collapsed-old-guard.png` |
| S3 | Shortcut on a pinned target | toggles `workspaces` to force render | toggle removed; `workspaces` stays true | `useDashboardSidebarShortcuts.ts:152-158`, `fixtures/navigation.ts:169-189` |
| S4 | Sessions reference pattern | Sessions independent, PINNED coupled | PINNED mirrors Sessions | commit `961cb5a01` (Paradev PR #6871), `DashboardSidebar.tsx:437-445` |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: `fixtures/navigation.ts:186` expected true, received false, exit 1.
- Three-file fix landed: targeted shortcut test green (exit 0), sidebar 218/218.
- Re-verified on `fix/sidebar-pinned`: targeted shortcut test 1 pass / 0 fail,
  `bun run lint` exit 0, `bun run typecheck` 42/42, real-screenshot re-check
  `bun test ./apps/desktop/…/fixtures/navigation.ts` → 12 pass, 0 fail.
  Working tree clean.
- `bun run build` exit 0: 2/2 tasks, arm64 DMG and zip in
  `apps/desktop/release/`. Ad-hoc signing, no notarization attempted.
- Full desktop suite 9584 pass / 51 fail, identical on unmodified `main` —
  pre-existing git fixture environment failure, not caused by this change.

### Real screenshots

- Real desktop-app screenshots captured 2026-11-16 from the local dev build
  (`bun dev`, renderer `localhost:3005`, signed in as Local Admin). One workspace
  was pinned through its real local state (`sidebarState.pinnedAt`), then the
  Projects header was collapsed with a real UI click.
- `real-before-fix.png` — original guard
  `(isCollapsed || !workspacesListCollapsed) && …`. Projects collapsed, PINNED
  section unmounted. Bug reproduced.
- `real-after-fix.png` — commit `240aca093`. Same collapsed Projects, PINNED
  section and its row still visible. Bug fixed.
- Both images show the same sidebar, same pinned workspace, same collapsed
  Projects header. The only change is the render guard.
- `real-expanded.png` — Projects expanded, for context.
- `real-precommit-before.png` — same bug from a detached checkout of the parent
  commit `db5c02dd6`, no source edit involved. To restore the fix:
  `git checkout main` in `~/Desktop/paradev`.
- `real-project-collapsed-old-guard.png` — hypothesis check: with the old guard
  restored, collapsing only the Demo Project row hides its workspace row but
  Pinned stays. The trigger is the Projects **section** header, not a single
  project's collapse.
- `real-before-fix.png` was recaptured after the fixture was in place, so the
  pinned row is present immediately before the collapse.
- Production method:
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
- `mock.html` — zero-setup browser demo of the same render guard. Logic demo,
  not the real app.

## Named gaps

- The pinned row was seeded in renderer localStorage, not created by a real UI
  click. `CONTRIBUTING.md` requires real clicks for evidence; the collapse click
  was real, the pin was not.
- No rendered component test for the visible fix — Greptile's non-blocking note
  on the prior Paradev PR #9317.
- The full desktop suite has 51 pre-existing failures on unmodified `main`, so
  suite-level green is unavailable. Windows behavior is unverified on this Mac.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16
- `real-*.png` — five real-app screenshots, described under Verification

## Links

- Canonical record: `issues/paradev/paradev-9271.md`
- Detailed review brief: `docs/reviews/2026-11-16-paradev-9271.md`
- Process and review gates: `docs/process.md`
- Decoupling reference: commit `961cb5a01` (Paradev PR #6871)
- Prior PRs: Paradev PR #9317 (closed unmerged), Paradev PR #9821 (closed on owner request)
