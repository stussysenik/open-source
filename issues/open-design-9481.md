# Open Design #9481 — Design Files tab cannot be closed

Status: fix committed on a local branch at `fdc80b8`; tests, build and real-app
visual check green. No fork, push or PR.
Opened: 2026-11-16 upstream. Record created: 2026-11-16.

## Links

- Issue: https://github.com/nexu-io/open-design/issues/9481
- Local clone: `~/Desktop/open-design`, branch `fix/design-files-tab-close`,
  cloned shallow from upstream at `0701042`
- Review brief: `docs/reviews/2026-11-16-open-design-9481.md`
- Target rationale: `docs/decisions/ADR-002.md`
- Process and review gates: `docs/process.md`

## Problem

Opening or creating a project auto-opens a Design Files tab that has no close
control. On large projects the tab loads every file and freezes the app.
The report asks for closability, persistence per project, and lazy loading.
This PR takes only the first two.

## Root cause

`apps/web/src/components/FileWorkspace.tsx` rendered the root tab as a bare
`<button>` with `onClick` only. Every other tab uses `<Tab onClose={...}>`.
Per-project tab state already persists in `state/projects.ts` and is relayed
through the daemon, so the hidden flag has one home.

## Change

- `packages/contracts/src/api/projects.ts` — optional `designFilesTabHidden`
  on `ProjectTabsState`
- `apps/web/src/state/projects.ts`, `apps/daemon/src/db.ts` — normalize and
  preserve the flag
- `apps/web/src/components/FileWorkspace.tsx` — reuse `<Tab>` for the root tab
  with a close control; a hidden project gets a reopen tab; activating Design
  Files clears the flag centrally
- Tests in `FileWorkspace.test.tsx`, `projects.test.ts`,
  `project-tabs-state.test.ts`

## Verification

- Red first: close control missing (component) and flag dropped (state).
- Green: both pass after the fix.
- Full affected suites: 221 passed, 3 skipped (web); 3 passed (daemon).
- Web typecheck, daemon typecheck, web production build: exit 0.
- Visual: real app via `pnpm tools-dev start web`; close, reopen and reload
  persistence observed. Shots and verdict in
  `docs/mocks/2026-11-16-open-design-9481/`.

## Activity

- 2026-11-16 — Selected under owner direction; no claim and no open PR found.
- 2026-11-16 — Cloned upstream, wrote red tests, applied the smallest fix,
  ran suites, typechecks and production build green.
- 2026-11-16 — Committed `fdc80b8` on `fix/design-files-tab-close`. No fork.
