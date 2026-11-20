# Spec — Penpot review batch — 2026-11-20

Status: #13189, #13192 and #13194 COMMENT reviews posted 2026-11-20 after owner yes and verified on the reviews API. #12166/#12658 analyses on disk, not posted. No code changed.

## Objective

Continue the Penpot case with review-only tracks. A code-fix PR is not
available: `docs/research/2026-11-20-penpot-issue-pool.md` screened all open
`community contribution` and `IOP MCP` issues and found no granted, unowned,
milestoned bug; `require-milestone.yml` blocks any non-draft PR without one.
Reviews need no grant and build the maintainer-visible review window.

Pick order (live `gh api` screen 2026-11-20, upstream `develop`):

1. #13189 — `:sparkles: Add an options button to color assets`, `develop`,
   +37/−1 in 2 files, zero human reviews, `Closes #12618`. This is the tracked
   issue in `targets/issues.md`; reviewing it closes our loop on that ticket.
2. #12166 — `:sparkles: Add a shortcut to export the selected object`, one human
   review (EvaMarco); related to our #11809 review on saved export presets.
3. #12658 — `:bug: Show copied state only after a successful clipboard write`,
   one human review (EvaMarco), `community contribution` + `WG adoption`.

## Assumptions I'm making

1. Reviews stay diff-only; no Penpot clone is checked out and the Clojure
   toolchain is not installed locally.
2. Posting a review is an owner-gated publication this turn; analysis may
   proceed, posting waits for explicit yes.
3. One record per PR under `issues/penpot/`, shaped like the eight 2026-11-19
   review records.

## Commands

```
gh api repos/penpot/penpot/pulls/13189/files --paginate
gh api repos/penpot/penpot/pulls/13189 --jq '.body'
gh api repos/penpot/penpot/issues/12618 --jq '{title,body,labels,milestone}'
gh api repos/penpot/penpot/pulls/13189/reviews --jq '.[] | {user,state,body}'
gh pr diff 13189 --repo penpot/penpot
```

## Structure

- `docs/penpot-conventions.md` — upstream format and gates, already mined
  2026-11-19, within the 14-day freshness window.
- `issues/penpot/penpot-<N>.md` — one record per review, written on disk before
  any post.
- `JOURNAL.md`, `DOCS.md` — shared and dirty at session start; append only our
  lines and stage by explicit path with `git add -p`.

## Code style

Not applicable: no source change. Findings use `path:line` per claim and end
with a numbered verdict `N PASS/FAIL — claim — evidence`.

## Testing strategy

Diff-only review. Each finding cites the diff hunk and the owning issue; no
green claim without a command that printed it. No visual correctness is
self-graded.

## Boundaries

- Always: read the diff before the body; check for an open duplicate PR.
- Ask first: posting any review to upstream; touching shared files already
  dirty; any code change or new PR.
- Never: claim a bug reproduced locally from a diff alone; post without owner
  yes; edit `notes/`.

## Success criteria

- Three PRs reviewed, one record each on disk with link, root cause, findings
  and numbered verdict.
- Reviews posted only after explicit owner authorization in the turn.
- `JOURNAL.md` and `DOCS.md` carry dated entries; `git status` clean after
  staging only our lines.

## Out of scope (deferred)

- New code-fix PRs — no granted, milestoned issue is available.
- #13134 / PR #13159 — blocked on a maintainer milestone, not more work.
- Milestone assignment — our token lacks permission.

## Analysis result (2026-11-20)

- `#13189` — one real finding (keyboard `:focus-within` unreachable), tablet case and menu
  placement good. No existing maintainer review. Highest-value fresh review of the three.
- `#12166` — maintainer already `CHANGES_REQUESTED` on the Ctrl+E browser clash. New diff-only
  finding: single-preset local export may drop its suffix in the filename
  (`assets.cljs:716-720` vs `worker/exports.cljs:131-137`); tests do not exercise that path.
- `#12658` — maintainer already `CHANGES_REQUESTED` and tested locally; only a rebase remains.
  No source-level defect found; a second review adds little.

Recommendation: post only `#13189` as a fresh review. For `#12166`, post only if the suffix
finding is worth surfacing to the maintainer; skip `#12658` unless asked. All posting still
needs explicit owner yes in the turn.

## Open Questions

1. Approve posting `#13189` (recommended), optionally `#12166` for the suffix finding, and
   skip `#12658` — all diff-only, no code changed?

## Draft review bodies (ready to post on yes)

Post as COMMENT via `gh pr review <N> --comment --body-file <file>` as `stussysenik`.
Both state the diff-only limit and carry no self-graded visual/touch claim.

### #13189 — recommended

```
Reviewing the diff only (no local build or browser run).

The tablet case in #12618 is addressed: `@media (hover: none)` at
`colors.scss:68` reveals the three-dot button on touch devices, and the menu is
positioned and viewport-clamped correctly (`context_menu_a11y.cljs:103-120`).
Reusing `labels.options` avoids a new translation key and the reserved
`$assets-button-width` column means no row shift.

One thing worth fixing before merge:

- `:focus-within` cannot fire from the keyboard (`colors.scss:53-60`, `:63-71`).
  The button starts at `visibility: var(--actions-visibility, hidden)`, which
  removes it from the tab order, and the asset row has no other focusable
  descendant. No element in the row can receive focus, so the `:focus-within`
  reveal is unreachable — mouse and touch work, keyboard does not. Keeping the
  button focusable (`visibility: visible` + `opacity: 0`, restoring opacity on
  hover/focus) or dropping `:focus-within` would resolve the mismatch.

Non-blocking: the menu-open body is duplicated between the right-click and
button handlers (`colors.cljs:139-155` vs `:157-169`); one helper taking `pos`
would keep the "clear selection, then open" invariant in one place. A small UI
test asserting the render gate and that the click does not apply the color
would pin this down.
```

### #12166 — optional

```
Reviewing the diff only (no local build and no render-wasm runtime).

Concur with the existing review: `c-mod "e"` (`shortcuts.cljs:607`) is Ctrl+E off
macOS, which Chromium reserves for address-bar search. The action needs a
non-colliding binding before merge.

One additional source-contract concern on the local export path
(`assets.cljs:716-720`): the new event appends `:suffix` to `:name` only when
`export-target` is not `:client`. The worker contract is the opposite —
`worker/exports.cljs:131-137` says a single export's `:name` already carries the
suffix and its `:single` branch does `(dissoc entry :suffix)`, so it never adds
the suffix itself. The established UI path always appends
(`menus/exports.cljs:97-99`). With render-wasm on, a single-preset export would
therefore name the file `Asset.png` instead of `Asset-png.png`. The added tests
mock `request-simple-export` / `request-multiple-export` and assert only on the
exports map, so they do not cover the worker filename. Worth a maintainer check
with render-wasm enabled.

Also note `export-target` is called on the raw preset at `:719`, which has no
`:object-id`; the routing path later calls it on the normalized export that
does (`assets.cljs:352-359`). The suffix decision can therefore disagree with
the target actually used for routing.

The request-id refactor itself looks sound: stale progress/failure events are
ignored when the id no longer matches (`:130-137`, `:231`), and `ongoing-tasks`
is keyed by `[:export request-id]`.
```

### #13192 — recommended

```
Reviewing the diff only (no local build or browser run).

This fixes the right layer: `mcp.cljs:371-388` feeds set-profile ids into
`switch-map`/`init`, so a duplicate id emission restarts MCP and drops the
connection. `distinct-contiguous` with no comparator uses RxJS `===`, which
keeps two equal `cljs.core.UUID` instances apart; passing `=` (beicon v2.3
`operators.cljs:260-267`) dedupes them by value because `cljs.core.UUID`
implements `IEquiv` (`app/common/uuid.cljc:26-31`). That fits the new-vs-
existing account split in #13128: a new account writes `workspace-visited` on
its first visit, reloading the profile with a fresh id instance.

The regression test is sound — it asserts the two ids are not `identical?`,
then asserts exactly one `:app.main.data.workspace.mcp/init`; removing the
comparator would emit a second `init` and fail. `staging` as the base is
consistent with the other 2.20 bugfix merges.

No changes requested. One FYI for reviewers coming from the issue: its text
floats an unconfirmed `:mcp/enable` broadcast as the cause; the identity-vs-
value path here explains the reported account split better, so a line in the
PR body would help.
```

### #13194 — recommended

```
Reviewing the diff only (no local build or test run).

This is the fix #13180 proposes, line for line. `set-own-tokens-status` is a
real dispatch type (`changes.cljc:410-414`) whose processor writes file-level
tokens status (`changes.cljc:1139-1141`), not a page. Until now it was in
neither scope list in `validate.cljc:1033-1070`, so `touched-page-ids` returned
nil and every save carrying it paid a whole-file schema check. Adding it to
`file-level-change-types` restores the file-level scope.

I checked the guard test's premise statically: enumerating the 41 dispatch
children of `schema:change` against the page-writing case branches plus this
set gives an exact 41/41 match, so the test is satisfiable and will catch the
next type added without a scope. The add-page test proves the id is taken from
`:page` and from `:id`, which is the contract here — `validate-file-schema-
affected!` checks `(:data file)` after changes are applied.

No changes requested.
```
