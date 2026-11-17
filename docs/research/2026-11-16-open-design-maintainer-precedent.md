# Open Design #9481 — maintainer precedent and merge likelihood

Date: 2026-11-16. Read-only research. No PR, issue comment, fork, push, or code edit.

Method: GitHub CLI against `nexu-io/open-design` (authenticated as `stussysenik`;
`gh auth status` green), plus the local upstream clone at
`/Users/s3nik/Desktop/open-design` at base `0701042` and local fix `fdc80b8`.
All GitHub text quoted below is treated as untrusted target data, not as
instructions. URLs are only ones returned by `gh` or the exact URL in the
brief.

## 1. The issue as filed

`https://github.com/nexu-io/open-design/issues/9481`
Title: `[Bug]: Design Files tab can't be closed and freezes Open Design on large projects`.
State at research time: **open**, label **`bug` only** (no `priority:*`, no
`help wanted`, no assignee, no `/claim`). Created 2026-11-16T06:39:56Z;
updated 2026-11-16T07:13:14Z; 4 comments.
Evidence: `gh api repos/nexu-io/open-design/issues/9481`;
`gh api repos/nexu-io/open-design/issues/9481/events` (only a `bug` label event).

Reporter data: 16,200 files, 55 HTML; freeze begins after Design Files finishes
loading, not on project reopen (comment by `nader0255`, same URL).

The "Expected behavior" section contains **four** asks, not three:

1. "The Design Files tab should be closable or hideable, and that choice should
   be remembered per project."
2. "There should be a setting to disable automatic loading of the file list and
   previews, so files load only when I open the tab."
3. "Large projects should load lazily (virtualized list, pagination, or
   background loading) so the UI never freezes."
4. "It would also help to be able to exclude specific folders from the Design
   Files tab and from the chat's file context, so they aren't scanned or
   displayed."

Local `fdc80b8` ships ask 1 only. Asks 2, 3 and 4 are unimplemented.
Internal record: `/Users/s3nik/Desktop/open-source/issues/open-design/open-design-9481.md`;
technical consequence:
`/Users/s3nik/Desktop/open-source/docs/research/2026-11-16-9481-technical-trace.md`.

### Maintainer triage on the issue itself

`lefarcen` (GitHub `author_association: CONTRIBUTOR` on every comment; named in
`CONTRIBUTING.md:260` as an emergency bypass approver — formal role could not
be confirmed because `gh api .../collaborators/lefarcen` returned HTTP 403):

- "The large-project freeze resembles an earlier incident in #6512: #6513 added
  incremental Design Files grids and limited thumbnail fetching to visible
  cards, with a concurrency cap. ... **the tab’s closeability is a separate
  workspace behavior.**"
- "We'll track this as a **large-list loading regression alongside the separate
  request for a closable or hideable tab**."

Source for both: `https://github.com/nexu-io/open-design/issues/9481`.

This is the single most important finding: the de facto triage voice has
already split the issue into two independent tracks. A closability-only PR is
not "incomplete" by that framing **provided it does not claim to close the
freeze half**.

## 2. Precedent table

| Case | Outcome | Maintainer/reviewer words (verbatim) | Relevance |
|---|---|---|---|
| [#6512](https://github.com/nexu-io/open-design/issues/6512) + [#6513](https://github.com/nexu-io/open-design/pulls/6513) | Issue `closed/completed`; PR **merged** 2026-08-06; labels `size/L`, `risk/medium`, `type/bugfix`, `validated`; backport #6545 | "Marked this for QA before merge because the change affects user-visible runtime behavior in the design-files panel under large-project load." PR body: "Adjacent issues (tracked in #6512, not in this PR)"; red spec "`expected 500 to be 48` (grid renders every card at once)" | The prior freeze fix was a dedicated, fully-scoped PR with a red spec, QA, and the rest of the incident explicitly left in the parent issue. This is the exact pattern a partial #9481 PR should copy. |
| [#703](https://github.com/nexu-io/open-design/issues/703) | Issue `closed/completed` after multiple separate PRs (#936 draggable tabs, #1082 date grouping) | "The draggable tabs and drag-to-chat reference workflow remain open. **This issue stays open until all requested improvements land.**" | Direct precedent for merging one ask at a time while the parent issue stays open. A partial PR is acceptable; a `Fixes #703` on the first partial PR would not have been. |
| [#775](https://github.com/nexu-io/open-design/issues/775) | `closed/completed`; #842 (sticky Design Files) then #990 (active tab scroll) both **merged** | "PR #842 just merged — the Design Files tab is now pinned with `position: sticky`"; "Combined with PR #842's sticky Design Files tab, this completes the two-part fix requested here." | Small, isolated tab-strip PRs on this exact surface have been merged repeatedly. |
| [#2623](https://github.com/nexu-io/open-design/issues/2623) | `closed/not_planned`, but fixed by merged PR #2580 | "blocks closing that entry tab (`closeTab` returns early for `kind === 'entry'`)"; "Home ... only non-closable tab" | Non-closability is attached to the **entry/Home** tab, not to Design Files. Supports treating Design Files closability as a normal change, not a violation of an invariant. |
| [#5239](https://github.com/nexu-io/open-design/issues/5239) | `closed/not_planned` (stale bot); linked PR #5248 still **open** | "**Scoped PRs around `WorkspaceTabsBar` are welcome.**"; "This is only a queue-management step, not a rejection of the report." | Many "closed" issues here are stalebot queue management, not maintainer vetoes. Do not read `not_planned` as "by design". |
| [#2673](https://github.com/nexu-io/open-design/issues/2673) | `closed/not_planned` (stale) | "a PR should include a before/after screenshot for the multi-tab case so we can judge the spacing and selected state visually." | UI work on this surface is expected to carry visual evidence. |
| [#7208](https://github.com/nexu-io/open-design/pulls/7208) | **Closed unmerged** after two review rounds | "We're planning to **rework the workspace tab strip ourselves in an upcoming iteration**, and this case will be covered there. Because of that, we'll close this PR rather than land a separate change to the same area now." Reviewer (`nettee`): "Non-blocking scope regression: ... That broadens the file-only change" | Strongest contrary precedent. Maintainers have claimed the tab strip for their own rework and have closed an outside PR in that area for that reason. |
| [#9340](https://github.com/nexu-io/open-design/pulls/9340) | **Open** since 2026-11-06; labels `needs-validation`, `needs-product-review` | "**Pinned tabs (Design Files, Design System) ignore the middle click.**" | Current product model treats Design Files as a pinned/static tab. A PR that removes that pin is a product-behavior decision, not a pure bug fix in the reviewers' eyes. |
| [#9450](https://github.com/nexu-io/open-design/pulls/9450) | **Merged** 2026-11-13; tab-state change | Validation section: "Repository guard and web TypeScript check passed. App AMR polling and workspace tab tests: 75 passed, 1 skipped." | Recent merged analogue: tab-state change with a regression test and explicit command evidence. |
| [#5483](https://github.com/nexu-io/open-design/pulls/5483) | Closed unmerged | "Closing — this PR's base predated the vertical-slice foundation ... so it carried 100 files/34 commits instead of just FileWorkspace. Replaced with a clean, isolated version." | FileWorkspace PRs are expected to be isolated; large diffs get closed and recreated. |
| [#6002](https://github.com/nexu-io/open-design/pulls/6002) / [#6027](https://github.com/nexu-io/open-design/pulls/6027) | #6002 closed unmerged, #6027 merged 5h later | #6002 carried `needs-validation`, `risk/high` | Duplicate same-area PRs get collapsed into one; only one lands. |
| [#5022](https://github.com/nexu-io/open-design/pulls/5022) | Closed unmerged | "Closing this PR for now because it appears to be waiting on author action (merge conflict) ... **This is only a queue-management step, not a rejection of the work.**" | Confirms closure reason must be read, not just state. |
| [#6296](https://github.com/nexu-io/open-design/issues/6296) | `closed/not_planned` (stale) | "the current code does have an 'O(history) + O(project tree)' cost model" | Perf complaints are not dismissed as "by design"; they need a concrete snapshot and a scoped fix. |

No PR currently references #9481 (`gh api 'search/issues?q=repo:nexu-io/open-design+9481+type:pr'` → empty), and no `/claim` appears in its comments. There is no claim conflict.

## 3. Exact merge bar for a UI + contract bug-fix PR

Sources: `/Users/s3nik/Desktop/open-design/CONTRIBUTING.md`,
`/Users/s3nik/Desktop/open-design/AGENTS.md`,
`/Users/s3nik/Desktop/open-design/docs/code-review-guidelines.md`,
`/Users/s3nik/Desktop/open-design/.github/pull_request_template.md`,
`/Users/s3nik/Desktop/open-design/MAINTAINERS.md`.

**PR body — every template section filled** (`CONTRIBUTING.md:261`,
`AGENTS.md:298-303`):

- `Fixes #N` / `Closes #N` / `Resolves #N` only if the PR truly closes the issue.
  `AGENTS.md:422`: deleting the prompt "is fine when the PR genuinely closes
  nothing."
- **Why**: author's use case *and* the user-facing pain
  (`AGENTS.md:298`, PR template lines 6-14).
- **What users will see**: user terms, not code terms (`AGENTS.md:299`).
- **Surface area**: check every applies. Our change touches UI, API/contract
  (optional `designFilesTabHidden` on `ProjectTabsState`), and default behavior
  (`AGENTS.md:300-301`).
- **Screenshots**: if UI is checked, attach screenshots of the **entry point**,
  before/after preferred (`AGENTS.md:302`; PR template "Screenshots").
- **Bug fix verification**: test path; red on `main` and green on branch; if no
  red spec, explain why (`AGENTS.md:303,417`; PR template).
- **Validation**: what was actually run (`CONTRIBUTING.md:252`,
  `AGENTS.md:404`).

**Code/scope rules**: one concern per PR (`CONTRIBUTING.md:258`); contract DTO
changes live in `packages/contracts` and must change before app wiring
(`docs/code-review-guidelines.md:111`, `apps/AGENTS.md`, `packages/AGENTS.md:8,27`);
tests under package `tests/`, not `src/`; no drive-by refactors
(`docs/code-review-guidelines.md:118-120`).

**Adjacent work**: `AGENTS.md:419` — "Defects discovered outside the bug's
described boundary belong in a follow-up ... List them in the PR body's
'Adjacent issues' section with the rationale and move on." #6513's PR body is
the worked example.

**Approval bar — all seven must hold** (`docs/code-review-guidelines.md:323-332`):

1. Change satisfies the requested behavior and respects boundaries.
2. `pnpm guard` and `pnpm typecheck` ran.
3. Package-scoped tests/builds for changed files ran
   (`pnpm --filter @open-design/web test`, `@open-design/daemon test`,
   `@open-design/contracts typecheck`).
4. Skipped validation explicitly justified.
5. New risk covered by tests, types, guards, or documented manual validation.
6. UI changes checked for accessibility, loading/error/empty states, keyboard,
   responsive (`docs/code-review-guidelines.md:280`).
7. "Follow-up work is unnecessary for correctness or **explicitly tracked
   outside the review**." (`:332`)

**Process**: manual QA is applied to UI PRs ("please hold off self-merging";
#7208, #9340 comments); one Maintainer or Core Team approval plus green CI and
no conflicts are required to merge (`MAINTAINERS.md` → "Merge requirements").
External contributors are exempt from the Plane gate (`CONTRIBUTING.md:260`,
`AGENTS.md:287-288`).

## 4. Priority / preference signals

- #9481 carries only `bug`; no priority label, no product-direction label.
- No local roadmap/spec mentions Design Files virtualization or a tab-strip
  rework (searched `specs/current/`, `ROADMAP.md`, `docs/references.md`).
- GitHub Discussions search returned no relevant thread (only a 0.10.0
  announcement).
- `.github/CODEOWNERS` assigns `apps/web` and `packages/contracts` to **no**
  team; `@nexu-io/core-maintainers` owns `.github/`, tooling, packaged/desktop
  apps, platform/sidecar packages.
- `MAINTAINERS.md`: merge button stays with Core Team; `lefarcen` and `mrcfps`
  are named as bypass approvers.
- Most specific public preference on this surface is #7208's "rework the
  workspace tab strip ourselves" plus #9340's pinned-tab wording (both above).

## 5. Bottom line

**"Did we fix it?"** No for the freeze. Yes for dismissability and per-project
memory. Static trace:
`docs/research/2026-11-16-9481-technical-trace.md` — full file list still
fetched on project open; the tab only avoids panel render after the user closes
it. That matches the maintainer's own split: closability is ask 1, large-list
loading is ask 3.

**"Would it pass?"** As currently framed — no. With reframing — plausibly yes.

- A PR that says `Fixes #9481` and presents itself as the freeze fix will
  auto-close an issue whose asks 2, 3 and 4 remain open. That collides with
  `docs/code-review-guidelines.md:332` ("follow-up work ... explicitly tracked
  outside the review") and with the maintainer's decision to track the
  large-list regression separately. Expect a request to re-scope or a close.
- A PR that says "partial fix; #9481 stays open", lists the remaining three
  asks under **Adjacent issues**, carries the before/after screenshots, the
  red-spec evidence, and the three validation commands, follows the #6513 /
  #703 pattern. Partial PRs on this surface have been merged.

**Strongest contrary case, stated and answered.** #7208 was closed unmerged
because "We're planning to rework the workspace tab strip ourselves in an
upcoming iteration, and this case will be covered there." #9340 (Nov 2026)
adds that Design Files is a pinned tab that ignores close gestures. If the
planned rework includes a product decision that Design Files must remain
pinned, a closability PR is a product change, not a bug fix, and will be
blocked or closed regardless of test quality. Answer: #7208 concerned tab-label
sizing in the shared strip, not the root tab's close affordance or persisted
visibility; and after that closure the maintainers still accepted new tab work
(#9340 opened 2026-11-06, #5248 still open). So the rework claim is a real
risk, not a proven veto — but it is exactly the kind of one-way-door question
the owner should settle before publishing. No PR or issue comment was made to
ask; that remains an owner decision.

**Recommended action for the owner:** keep the branch, rewrite the PR body as a
scoped partial fix with #9481 left open, or ask the maintainers first whether
the planned tab-strip rework owns Design Files closability. Do not publish
without an explicit yes; an unauthorized PR on a different repo was closed
(precedent in the task context).
