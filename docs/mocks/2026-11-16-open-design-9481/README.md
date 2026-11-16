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

## Verdict

1 PASS — close, reopen, and reload persistence observed in the running app.
