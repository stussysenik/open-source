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

## Full-issue plan — 2026-11-16

Owner directed a comprehensive, rigorous delivery of all four asks. Research
changed the scope model: maintainer `lefarcen` split #9481 on the issue itself
into a large-list loading regression and a separate closability request. Upstream
precedent (#6513, #703) merges one ask at a time while the parent issue stays
open, and `CONTRIBUTING.md:258` requires one concern per PR. So "full fix" means
three isolated PRs, not one wide diff.

### Context

- Ask 1: closable/hideable, remembered per project — shipped in `fdc80b8`.
- Ask 2: setting to disable automatic file-list and preview loading.
- Ask 3: lazy rendering for large lists so the UI never freezes.
- Ask 4: exclude folders from Design Files and from chat file context.
- Reporter data: 16,200 files, 55 HTML; freeze starts *after* loading finishes.
- Root cause proven red: `DesignFilesPanel.tsx:1900` renders every plain file
  row with no cap; #6513 capped only page/image grids at 48. A 500-text-file
  test rendered 500 rows (`expected 500 to be 48`).
- Precedent: `docs/research/2026-11-16-open-design-maintainer-precedent.md`.
- Static load path: `docs/research/2026-11-16-9481-technical-trace.md`.

```mermaid
mindmap
  root((9481 full fix))
    A closable tab
      done in fdc80b8
      persisted per project
    B large-list loading
      cap plain rows at 48
      cap folder rows
      cap live artifacts
      setting to defer file load
      red tests before code
    C folder exclusion
      Design Files tab
      chat file context
      persisted per project
    D delivery
      one concern per PR
      parent issue stays open
      no publishing without yes
```

### Slices

- [x] A — closable/hideable root tab with per-project persistence.
- [x] B1 — incremental rendering for plain file rows, folder rows and live
  artifacts; reuse `GRID_RENDER_BATCH`, sentinel and tab-count semantics.
  Commit `cbc073f`: red test `expected 500 to be 48`, then 230 affected tests
  pass, web typecheck and `pnpm guard` exit 0. Real app with 500 seeded text
  files renders 48 rows plus sentinel while the tab count stays 500.
- [ ] B2 — per-project setting to disable automatic file-list/preview loading,
  with an explicit "load now" affordance; gate the first-mount fetch.
- [ ] C — per-project folder exclusion, applied to both the Design Files
  listing and the chat file-context builder.
- [ ] For each slice: red test, smallest fix, affected suites, typecheck,
  `pnpm guard`, production build, real-app screenshot.
- [ ] PR bodies name the slice and keep #9481 open; no `Fixes #9481` until all
  four asks land.

### Decisions

- Three PRs, one branch per slice, one clone. No worktree, no fork until yes.
- Ask 2 and 3 share the loading PR because both govern when file data is read
  and rendered; they stay separate commits inside it.
- Ask 4 is last because it crosses daemon context building and needs its own
  red spec.
- Publishing stays an owner gate. The owner writes every PR message.
