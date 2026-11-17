# Open Design #9481 — Design Files tab cannot be closed

Treatment date: 2026-11-16 · Status: all four asks fixed locally; no fork, push or PR
Canonical record: `issues/open-design/open-design-9481.md` · Issue: https://github.com/nexu-io/open-design/issues/9481

## Problem

Opening or creating a project auto-opens a Design Files tab with no close
control. On large projects the tab loads every file and freezes the app. The
report has four asks: (1) closable/hideable, remembered per project; (2) load
files only when the tab is opened; (3) lazy rendering so large lists never
freeze; (4) exclude folders from Design Files and from chat file context.
Fix branch `fix/design-files-tab-close` in `~/Desktop/open-design`.

## Root cause

`apps/web/src/components/FileWorkspace.tsx` rendered the root tab as a bare
`<button>` with `onClick` only; every other tab uses `<Tab onClose={...}>`.
Per-project tab state in `state/projects.ts` is relayed through the daemon, so
the hidden flag has one home.

`apps/web/src/components/DesignFilesPanel.tsx:1900` rendered every plain file
row with no cap. Open Design PR #6513 capped only page/image grids at 48. A
500-text-file test rendered 500 rows (`expected 500 to be 48`). The reporter's
16,200 files / 55 HTML froze the app after loading finished.

## Solution

Three commits, one concern per PR upstream (Open Design PRs #6513 and #703,
`CONTRIBUTING.md:258`); the parent issue stays open and no `Fixes #9481` is
claimed until all four asks land.

- `fdc80b8` — ask 1: reuse `<Tab>` for the root tab with a close control; a
  hidden project gets a reopen tab; `designFilesTabHidden` added to
  `ProjectTabsState`, normalized in `state/projects.ts`, preserved in
  `apps/daemon/src/db.ts`. Activating Design Files clears the flag centrally.
- `cbc073f` — ask 3: cap plain rows, folder rows and live artifacts at 48;
  reuse `GRID_RENDER_BATCH`, the sentinel and tab-count semantics.
- `ecd30e5` — asks 2 and 4: one registry gate on `fetchProjectFiles` so a hidden
  tab issues zero reads and reopening forces exactly one; per-project
  `excludedFolders` persisted through the daemon and filtered in one place
  before the Design Files panel and the chat prompt builders.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Close and reopen the tab | no close control; panel stays | close hides panel, reopen entry persists across reload | `real-before.png`, `real-after-close.png`; `fdc80b8` |
| S2 | 500-file text list | all 500 rows rendered | 48 rows + sentinel; tab count stays 500 | `real-500-rows.png`; `cbc073f` |
| S3 | Hidden tab file reads | hidden tab still reads files | zero `/files` while hidden, one on reopen | `real-deferred-load.png`; `ecd30e5` |
| S4 | Exclude the assets folder | folder shown, count 21 | row + file gone, count 20, `excludedFolders: ["assets"]` | `real-excluded-folder.png`; `ecd30e5` |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: close control missing (component) and flag dropped (state);
  `expected 500 to be 48`; red provider, panel and daemon route tests.
- `fdc80b8` — 221 pass, 3 skipped (web); 3 pass (daemon); web typecheck, daemon
  typecheck and web production build exit 0.
- `cbc073f` — 230 affected tests pass; web typecheck and `pnpm guard` exit 0.
- `ecd30e5` — 391 affected web tests pass; real app issued 0 `/files` requests
  while hidden and 1 on reopen; folder exclusion persisted.
- Final gates: 391 web pass / 3 skipped; 5 daemon pass; web, daemon and
  contracts typechecks exit 0; `pnpm guard` exit 0; `pnpm i18n:check` exit 0;
  web production build exit 0.
- Real-app method: `pnpm tools-dev start web` (daemon + web) from
  `~/Desktop/open-design`; URL
  `http://127.0.0.1:52027/projects/local-visual-check/...`; local project
  `local-visual-check` created through `POST /api/projects`; Chrome DevTools
  MCP viewport screenshot.

### Real screenshots

- `real-before.png` — Design Files tab open, with the new "Close tab" control.
- `real-after-close.png` — tab is now a reopen entry with no close button, the
  file panel is gone, and the body shows the existing "Open a file from Design
  Files" link.
- `real-500-rows.png` — the Text tab shows count 500 while only 48 rows render,
  with an invisible end-of-grid sentinel. Before `cbc073f` the same input
  rendered all 500 rows.
- `real-deferred-load.png` — Design Files hidden after close. A fresh page load
  in that state issued **zero** `GET /api/projects/local-visual-check/files`
  requests; the tab appears in reopen form and no file panel renders. Clicking
  it issued exactly one `/files` request and rendered 48 rows.
- `real-excluded-folder.png` — the `assets` folder was excluded from the panel.
  Its row and its file disappeared, the tab count dropped from 21 to 20, and
  `GET /tabs` returned `excludedFolders: ["assets"]`.
- Observed in the running app: clicking the tab's Close control hid the panel
  and switched the tab to its reopen form; clicking the reopen tab restored the
  original tab, its Close control, and the file panel; closing again and
  reloading kept the tab hidden. The persistent choice is per project, backed
  by the existing tabs state.
- No new console error appeared on the project route. A 400 on an earlier
  onboarding request is unrelated to this change.
- DOM check in the running app: `rows: 48`, `sentinel: true`, `tabs: ["Text500"]`.
- Verdicts:
  1 PASS — close, reopen, and reload persistence observed in the running app.
  1 PASS — 500-file list renders 48 rows with a reveal sentinel in the real app.
  1 PASS — hidden tab suppresses every file read until the user reopens it.
  1 PASS — folder exclusion hides the folder and persists per project.

## Named gaps

- Ask 2 is implemented as a deferred read while the tab is hidden, not a
  separate user-facing toggle setting for automatic file-list and preview
  loading.
- Folder exclusion covers the Design Files panel and the chat prompt builders;
  other file surfaces were not checked.
- The reporter's 16,200-file / 55-HTML project was not reproduced end to end;
  the large-list check used 500 seeded `.txt` files in a throwaway project.
- No fork, push or PR exists. Publishing remains an owner gate and the owner
  writes every PR message.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16
- `real-*.png` — five real-app screenshots, described under Verification

## Links

- Canonical record: `issues/open-design/open-design-9481.md`
- Review brief: `docs/reviews/2026-11-16-open-design-9481.md`
- Process and review gates: `docs/process.md`
- Target rationale: `docs/decisions/ADR-002.md`
