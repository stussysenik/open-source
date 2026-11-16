# Scenarios — Open Design #9481

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`. All four asks are implemented on
`fix/design-files-tab-close` in `~/Desktop/open-design`.

## S1 — Close and reopen the Design Files tab

**Setup:** Project `local-visual-check`, created through `POST /api/projects`.
The Design Files tab auto-opens when the project route loads. Real app run with
`pnpm tools-dev start web` from `~/Desktop/open-design` at
`http://127.0.0.1:52027/projects/local-visual-check/...`.

**Steps**

1. Open the project route. The Design Files tab is present with its Close
   control (`apps/web/src/components/FileWorkspace.tsx`, now `<Tab onClose>`).
2. Click Close. The file panel hides and the tab becomes a reopen entry with no
   close button.
3. Click the reopen tab. The original tab, its Close control and the file panel
   return.
4. Close again and reload the page. The tab stays hidden.

**Before:** `FileWorkspace.tsx` rendered the root tab as a bare `<button>` with
`onClick` only — no close control, no hidden state. `real-before.png`.

**After:** Commit `fdc80b8`. The close control hides the panel, the reopen entry
persists through `designFilesTabHidden` on `ProjectTabsState`, normalized in
`state/projects.ts` and relayed through the daemon to `apps/daemon/src/db.ts`.
`real-after-close.png` shows the reopen form, the gone panel and the existing
"Open a file from Design Files" link.

**Evidence:** `real-before.png`, `real-after-close.png`; red test close-control
missing → green; daemon route round-trip test; 221 pass / 3 skipped (web), 3
pass (daemon) at `fdc80b8`.

## S2 — 500-file list never freezes the UI

**Setup:** 500 `.txt` files seeded into the throwaway `local-visual-check`
project. Before the fix the same input rendered all 500 rows at
`apps/web/src/components/DesignFilesPanel.tsx:1900`.

**Steps**

1. Open the Text tab on the 500-file project.
2. The tab badge reports the full count, 500.
3. Only a batch of rows mounts, followed by an invisible end-of-grid sentinel.
4. DOM check in the running app: `rows: 48`, `sentinel: true`,
   `tabs: ["Text500"]`.

**Before:** All 500 plain file rows render with no cap. The red test reported
`expected 500 to be 48`. The reporter's 16,200 files froze the app after
loading finished.

**After:** Commit `cbc073f` caps plain rows, folder rows and live artifacts at
48, reusing `GRID_RENDER_BATCH`, the sentinel and tab-count semantics. The tab
count stays 500 while 48 rows mount. `real-500-rows.png`.

**Evidence:** `real-500-rows.png`; red `expected 500 to be 48`; 230 affected
tests pass; web typecheck and `pnpm guard` exit 0.

## S3 — Hidden tab suppresses every file read

**Setup:** This is ask 2. The Design Files tab was closed in S1. All
`fetchProjectFiles` callers share one registry gate.

**Steps**

1. Close the Design Files tab so it sits in reopen form.
2. Load the project route fresh (`pnpm tools-dev start web`, URL above).
3. Observe `GET /api/projects/local-visual-check/files` requests in the browser.
4. Click the reopen tab and observe the requests again.

**Before:** The hidden tab still issued a `/files` request on page load and
rendered a file panel.

**After:** Commit `ecd30e5`. A fresh load with the tab hidden issued **zero**
`GET /api/projects/local-visual-check/files` requests, showed the reopen form
and rendered no file panel. Clicking the tab issued exactly one `/files`
request and rendered 48 rows. `real-deferred-load.png`.

**Evidence:** `real-deferred-load.png`; red provider test → green; 391 affected
web tests pass at `ecd30e5`.

## S4 — Exclude a folder from files and chat context

**Setup:** This is ask 4. Per-project `excludedFolders` lives on
`ProjectTabsState`, persisted through the daemon route and filtered before the
Design Files panel and the chat prompt builders.

**Steps**

1. Exclude the `assets` folder for `local-visual-check`.
2. Observe the panel: the folder row and its file disappear.
3. Observe the tab count: 21 → 20.
4. Read `GET /tabs`: `excludedFolders: ["assets"]`.

**Before:** The folder and its file appeared in the panel and in chat file
context; no persisted exclusion existed.

**After:** Commit `ecd30e5` hides the folder row and its file, drops the count
to 20, and returns `excludedFolders: ["assets"]` from `GET /tabs`. The exclusion
persists per project. `real-excluded-folder.png`.

**Evidence:** `real-excluded-folder.png`; red panel test and red daemon route
test → green; final gates 391 web pass / 3 skipped, 5 daemon pass, all
typechecks and `pnpm guard` / `pnpm i18n:check` / production build exit 0.

## Boundaries

- Four asks, three commits, one concern per PR upstream (Open Design PRs #6513
  and #703, `CONTRIBUTING.md:258`). The parent issue stays open; no `Fixes #9481` until
  all four asks are accepted. No fork, push or PR exists.
- Ask 2 is a deferred read while the tab is hidden, not a separate user-facing
  toggle for automatic file-list and preview loading.
- Folder exclusion covers the Design Files panel and chat prompt builders;
  other file surfaces were not checked.
- The large-list check used 500 seeded `.txt` files, not the reporter's
  16,200-file / 55-HTML project.
- A 400 on an earlier onboarding request appears in the console on the project
  route and is unrelated to this change.
