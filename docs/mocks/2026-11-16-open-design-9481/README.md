# Visual check — open-design #9481

Date: 2026-11-16. Method: real app, not a mock.

- Stack: `pnpm tools-dev start web` (daemon + web) from `~/Desktop/open-design`.
- URL: `http://127.0.0.1:52027/projects/local-visual-check/...`
- Local project `local-visual-check` created through `POST /api/projects`.
- Browser: Chrome DevTools MCP, viewport screenshot.

## Shots

- `real-before.png` — Design Files tab open, with the new "Close tab" control.
- `real-after-close.png` — tab is now a reopen entry with no close button,
  the file panel is gone, and the body shows the existing "Open a file from
  Design Files" link.

## Observed

- Clicking the tab's Close control hid the panel and switched the tab to its
  reopen form.
- Clicking the reopen tab restored the original tab, its Close control, and
  the file panel.
- Closing again and reloading the page kept the tab hidden. The persistent
  choice is per project, backed by the existing tabs state.
- No new console error appeared on the project route. A 400 on an earlier
  onboarding request is unrelated to this change.

## Large-list check (slice B1)

- Seeded 500 `.txt` files into the throwaway `local-visual-check` project.
- `real-500-rows.png` — the Text tab shows count 500 while only 48 rows render,
  with an invisible end-of-grid sentinel. Before `cbc073f` the same input
  rendered all 500 rows.
- DOM check in the running app: `rows: 48`, `sentinel: true`, `tabs: ["Text500"]`.

## Deferred load and folder exclusion

- `real-deferred-load.png` — Design Files hidden after close. A fresh page load
  in that state issued **zero** `GET /api/projects/local-visual-check/files`
  requests; the tab appears in reopen form and no file panel renders. Clicking
  it issued exactly one `/files` request and rendered 48 rows.
- `real-excluded-folder.png` — the `assets` folder was excluded from the panel.
  Its row and its file disappeared, the tab count dropped from 21 to 20, and
  `GET /tabs` returned `excludedFolders: ["assets"]`.

## Verdict

1 PASS — close, reopen, and reload persistence observed in the running app.
1 PASS — 500-file list renders 48 rows with a reveal sentinel in the real app.
1 PASS — hidden tab suppresses every file read until the user reopens it.
1 PASS — folder exclusion hides the folder and persists per project.
