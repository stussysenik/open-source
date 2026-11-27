# Open Design #9481 → PR #9490 — Design Files tab cannot be closed

Status: PR open — [#9490](https://github.com/nexu-io/open-design/pull/9490)
(`fix/design-files-tab-close-pr1`, commits `fdc80b8` + `087f401`, 9 files,
+285/−25). `nettee` (Looper) APPROVED `087f401` with `outcome=clean`; all 34
check runs on that head are success or skipped. Merge waits on manual QA,
product sign-off and the duplicate-PR comparison — not on code.
No `Fixes #9481`; the issue stays open.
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
- 2026-11-17 — Pushed `087f401` fixing the `nettee` review (dropped
  `designFilesTabHidden` in the tabs PUT handler) and updated the PR body.
- 2026-11-17 — Split off the closability slice as PR1 for a one-squash merge:
  branch `fix/design-files-tab-close-pr1` at `fdc80b8`, body on the upstream
  template, screenshots embedded via raw URLs. Owner gave the publishing yes;
  PR #9490 opened with one commit, 7 files, +131/−24, maintainer edits
  enabled, zero reviewers. `cbc073f` and `ecd30e5` remain local on the
  original branch; `ecd30e5` still needs the `df-row-exclude` CSS and a
  read-suppression note.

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
- [x] B2 — closing the Design Files tab persists a "do not scan" choice. All
  `fetchProjectFiles` callers share one registry gate; reopening forces exactly
  one fresh load. Commit `ecd30e5`: red provider test, 391 affected web tests
  pass, real app with the tab hidden issued zero `/files` requests and one on
  reopen.
- [x] C — per-project `excludedFolders` on `ProjectTabsState`, persisted through
  the daemon route, filtered in one place before the Design Files panel and the
  chat prompt builders. Commit `ecd30e5`: red panel test, red daemon route test,
  real app excluded a folder and persisted `excludedFolders: ["assets"]`.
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

## Final state — 2026-11-16

All four asks are implemented on `fix/design-files-tab-close`:

| Ask | Commit | Evidence |
|---|---|---|
| 1 closable + remembered per project | `fdc80b8` | real-app close/reopen/reload; daemon route round-trip test |
| 2 load only when tab opened | `ecd30e5` | hidden: 0 `/files` requests; reopen: 1 request, 48 rows |
| 3 large lists never freeze | `cbc073f` | red `expected 500 to be 48`; 500-file app renders 48 rows |
| 4 exclude folders from files and chat | `ecd30e5` | red panel + daemon tests; live exclusion persisted |

Final gates: 391 web tests pass / 3 skipped; 5 daemon tests pass; web, daemon
and contracts typechecks exit 0; `pnpm guard` exit 0; `pnpm i18n:check` exit 0;
web production build exit 0.

### Delivery note

Upstream still requires one concern per PR (#6513, #703, `CONTRIBUTING.md:258`).
The three commits are ordered so they can be split into three isolated PRs if
the owner prefers; publishing any of them needs an explicit yes, and none may
claim `Fixes #9481` until all four asks are accepted. Since 2026-11-17 the
closability slice is open as PR #9490; the other two commits remain local.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #9490 open; nettee APPROVED; CI green; merge waits on QA + product sign-off + duplicate comparison + merge-party).

## Duplicate PR comparison — 2026-11-18

`lefarcen` asked both authors to compare #9490 with #9542 before either lands.

- #9542 (xxiaoxiong, opened 2026-11-18 11:45): 36 files, +501/−59, 12 commits.
  `CHANGES_REQUESTED` from `nettee` on three P1 findings; `Validate workspace`
  and `Web workspace tests (1/2)` failing; `needs-design-review`.
- Two of its P1s are outside #9481: OpenRouter BYOK model routing in
  `apps/daemon/src/runtimes/byok-opencode.ts` and nested zero-byte exclusion in
  `apps/daemon/src/collab/vela-cli-resource-adapter.ts`. The third — hidden tab
  still rendered and selectable — is handled in #9490 by swapping in a reopen
  `Tab` with `data-testid="design-files-tab-reopen"`.
- #9490 keeps `designFilesTabHidden` in the daemon tabs API as a validated
  boolean with a route round-trip test. #9542's body describes per-project
  localStorage.
- Verdict: #9490 is the focused closability slice (9 files, APPROVED, green).
  #9542 bundles unrelated daemon changes and is red.

### Waiting on — 2026-11-18

- Manual QA pass: `lefarcen` said hold off self-merging until QA is looped in.
- Product sign-off: `needs-product-review` on #9490; `design-approved` already set.
- Duplicate resolution: comparison above; owner posts it, agent does not.
- Maintainer merge: only ivy-ting/gg, nettee and AmyShang-alt merge, via merge queue.
- GitHub still reports `mergeable_state: unstable` though every check is success
  or skipped. Repo gate, not a code failure.

### Draft for owner to post on #9490 — not posted

> Compared #9542 with #9490 as requested. #9490 is the focused closability
> slice (9 files, +285/−25, nettee APPROVED, all checks green) and persists the
> hidden state through the daemon tabs API with a route round-trip test. #9542
> carries 36 files and three P1 findings — two unrelated to #9481 (BYOK
> OpenRouter routing, nested zero-byte exclusion) and one where the hidden
> Design Files tab stays selectable. Please let #9490 be the one that lands;
> QA and product sign-off can proceed here.
