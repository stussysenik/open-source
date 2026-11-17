## Why

Opening a project auto-opens a Design Files tab with no close control. On large
projects the tab loads every file and the app hangs. Reporter data and
maintainer triage are in
[open-design#9481](https://github.com/nexu-io/open-design/issues/9481).

This PR takes the closability half only. `lefarcen` split #9481 into a
large-list loading regression and a separate request for a closable or hideable
tab. Incremental rendering and deferred loading are not in this PR.

## What users will see

- The Design Files tab gains a close control, like the other tabs.
- Closing it hides the file panel and leaves a reopen entry in the tab strip.
- The choice is stored per project, so it survives reload and leaves other
  projects alone.
- Reopening restores the tab and its file panel.

## Surface area

- [x] **UI** — close control and reopen entry on the Design Files tab
- [ ] **Keyboard shortcut** — none
- [ ] **CLI / env var** — none
- [x] **API / contract** — one optional `designFilesTabHidden` field on `ProjectTabsState`
- [ ] **Extension point** — none
- [ ] **i18n keys** — none; the close control reuses the existing tab close label
- [ ] **New top-level dependency** — none
- [x] **Default behavior change** — the Design Files tab gains a close control where none existed
- [ ] **None** — does not apply; this changes UI and the contract

## Screenshots

![Design Files tab with the new close control](https://raw.githubusercontent.com/stussysenik/open-design/pr-assets-9481/.pr-assets/9481/real-before.png)

Design Files tab open with the new close control.

![Design Files tab closed to a reopen entry](https://raw.githubusercontent.com/stussysenik/open-design/pr-assets-9481/.pr-assets/9481/real-after-close.png)

After closing: the tab is a reopen entry, the file panel is gone, and the body
shows the existing "Open a file from Design Files" link.

The first shot was captured after the fix, so it already shows the new control.
There is no true pre-fix screenshot.

## Bug fix verification

- Reproducing test: `apps/web/tests/components/FileWorkspace.test.tsx` —
  `hides closed Design Files and reopens it from the tab strip`.
- Red on base `0701042`, green on this branch: yes. On base: web 2 failed /
  219 passed / 3 skipped, daemon 1 failed / 2 passed. On this branch: web
  221 passed / 3 skipped, daemon 3 passed. The base failure is
  `expected { tabs: [], …(3) } to match object { designFilesTabHidden: true }`.
- State coverage: `apps/web/tests/state/projects.test.ts` —
  `round-trips a closed Design Files tab`.
- Daemon persistence: `apps/daemon/tests/project-tabs-state.test.ts` —
  `restores a closed Design Files tab from the daemon tabs state`.
- Route round-trip: `apps/daemon/tests/project-tabs-route.test.ts` —
  PUT persists `designFilesTabHidden`, a later PUT with `false` clears it, and a
  non-boolean value returns 400. Fails on base, passes on this branch.
- Real app: close, reopen and reload were observed on a local project.

## Adjacent issues

The remaining asks in #9481 stay tracked there and are not in this PR:

- Setting to disable automatic file-list and preview loading.
- Lazy rendering for large lists; the earlier fix in #6513 capped grids only.
- Excluding folders from Design Files and the chat file context.

#9481 stays open until those land in separate PRs.

## Validation

Fresh run on this branch (commits `fdc80b8` and `087f401`, base `0701042`):

- Web affected suites: 221 passed, 3 skipped (2 files).
- Daemon affected suites: 6 passed (2 files).
- Contracts suite: 919 passed (87 files).
- `pnpm guard`: exit 0.
- `pnpm typecheck` (whole workspace): exit 0.
- `pnpm i18n:check`: exit 0.
- Web production build: exit 0.

AI assistance: OpenCode (Hy4 Flash Free). The diff and gates were verified before posting.
