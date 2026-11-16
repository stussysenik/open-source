# Scenarios — Paradev #9271

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what commit `240aca093` does, and the evidence that proves
it. The interactive version is `mock.html`.

## S1 — Collapse the Projects section hides Pinned

**Setup:** One workspace pinned through renderer localStorage
`sidebarState.pinnedAt`. The Projects section starts expanded. The old guard is
`(isCollapsed || !workspacesListCollapsed) && (...)` at
`DashboardSidebar.tsx:430-436`.

**Steps**

1. PINNED renders with its header and the pinned workspace row.
2. Click the Projects section header — a real click on
   `div[role="button"][aria-label="Projects"]`.
3. `collapsed.workspaces` becomes true, so `workspacesListCollapsed` is true
   (`DashboardSidebar.tsx:197-199`).
4. The guard evaluates true and the `<DashboardSidebarPinnedSection>` wrapper
   unmounts PINNED.

**Before:** PINNED header and row disappear. The screenshot `real-before-fix.png`
shows a collapsed Projects header with no PINNED section.

**After:** Commit `240aca093` renders `<DashboardSidebarPinnedSection>`
unconditionally. PINNED and its row stay visible with Projects collapsed —
`real-after-fix.png`. Both Projects row gates (`:460`, `:478`) stay intact.

**Evidence:** `real-before-fix.png`, `real-after-fix.png`; guard at
`DashboardSidebar.tsx:430-436`.

## S2 — Collapse a single project row does not hide Pinned

**Setup:** Old guard restored for the check. The pinned workspace is present.
The `Demo Project` row under Projects is expanded.

**Steps**

1. Click the `Demo Project` row header, not the Projects section header.
2. `collapsed.workspaces` stays false. Only that project's workspace row is
   hidden by the row gate at `DashboardSidebar.tsx:460`.
3. PINNED depends on `workspacesListCollapsed`, which is unchanged, so it stays.

**Before:** The `Demo Project` workspace row hides; PINNED stays visible. The
bug does not reproduce from a single-row collapse.

**After:** Same visible result — PINNED stays. The fix changes only the section
wrapper, so this scenario confirms the trigger is the Projects **section**
header, not a single project's collapse.

**Evidence:** `real-project-collapsed-old-guard.png`. The shot was taken with
the old guard restored, so the result isolates the trigger.

## S3 — Shortcut workaround toggling workspaces

**Setup:** Projects collapsed. A pinned target is activated through the sidebar
keyboard shortcut at
`hooks/useDashboardSidebarShortcuts/useDashboardSidebarShortcuts.ts:152-158`.

**Steps**

1. The shortcut resolves a pinned target.
2. Before the fix it toggles `collapsed.workspaces` as well as
   `collapsed.pinned`, because PINNED would otherwise not render.
3. The fixture at
   `hooks/useDashboardSidebarShortcuts/fixtures/navigation.ts:169-189` asserts
   that workaround, so the test protects the bug.
4. After the fix the `collapsed.workspaces` toggle and its comment are deleted;
   the `collapsed.pinned` toggle remains.

**Before:** Activating a pinned target flips `workspaces` from true to false,
force-rendering PINNED. The fixture expects that flip. Red proof:
`fixtures/navigation.ts:186` expected true, received false, exit 1 once the
assertion was inverted.

**After:** With `workspaces: true, pinned: false`, a pinned target leaves
`collapsed.workspaces === true`. PINNED renders from its own flag. Targeted
shortcut test green (exit 0) on `fix/sidebar-pinned`.

**Evidence:** `useDashboardSidebarShortcuts.ts:152-158`,
`fixtures/navigation.ts:169-189`; `navigation.ts:186` red → green.

## S4 — Sessions section as the working reference pattern

**Setup:** `DashboardSidebar.tsx:437-445` renders Sessions with no Projects
wrapper. Commit `961cb5a01` (Paradev PR #6871) decoupled Sessions from Projects; PINNED was
left coupled.

**Steps**

1. Collapse Projects.
2. Sessions keeps rendering independently with a real session row —
   `dev-session` in the demo.
3. PINNED, still wrapped at `:430-436`, unmounts on the unfixed build.
4. Commit `240aca093` applies the same decoupled pattern to PINNED.

**Before:** Sessions independent, PINNED coupled — an asymmetry between two
sections that both own a collapse flag.

**After:** PINNED renders unconditionally like Sessions and hides only its own
rows through `collapsed.pinned`. The collapsed rail still works: the guard's
`isCollapsed` branch already bypassed the Projects flag.

**Evidence:** `DashboardSidebar.tsx:437-445`; commit `961cb5a01` (Paradev PR
#6871), the maintainer-merged decoupling that validates this class of fix.

## Boundaries

- Scope is three files in `apps/desktop/src/renderer/routes/_authenticated/_dashboard/components/DashboardSidebar/`.
  No refactor, new component, dependency or generated file.
- The Projects row gate (`:460`) and hidden-projects gate (`:478`) are correct
  and stay. Only the wrapper at `:430-436` changes.
- The shortcut change removes only the `workspaces` toggle; the `collapsed.pinned`
  toggle is preserved.
- PINNED component returns null when `pinnedItems` is empty
  (`DashboardSidebarPinnedSection.tsx:107`), so an empty PINNED section does not
  render in the collapsed rail. This was the R2 strongest contrary case.
- The pinned row was seeded in localStorage, not a real click; Windows and a
  rendered component test are unverified. Full desktop suite has 51 pre-existing
  failures from the git fixture environment.
