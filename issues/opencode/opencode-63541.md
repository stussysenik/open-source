# opencode #63541 — Firefox Delete-session dialog paints under the sidebar

Status: PUBLISHED 2026-11-18 as PR #64650, open, MERGEABLE, maintainer edits on,
against `anomalyco/opencode:dev`. Local commit `fe4dc73` on
`~/Desktop/opencode` branch `dialog-zorder-fix`; fork branch of the same name
at `fe4dc73`, screenshot assets branch `pr-assets-63541`. The stale branch
`fix/firefox-delete-dialog-stacking` (`1654b7002a`) was deleted from the fork.
PR: https://github.com/anomalyco/opencode/pull/64650
Issue: https://github.com/anomalyco/opencode/issues/63541
Claim comment was never posted; the PR body carries `Closes #63541` and the
issue timeline cross-references #64650. No reviewer reply has been posted.

## Why this issue

`reproduced`, `type/bug`, `area/web`, `version/v2`, `platform/linux`. Reporter
`paperbenni`, opened 2026-11-12. Bot reproduced on 2.2.7 and dev `1a85993`;
#64025 is a closed duplicate. Re-checked 2026-11-18: issue still OPEN, zero
open or merged PRs reference #63541. Owner approved claiming on 2026-11-17;
the claim comment has not been posted.

## Root cause — established on Linux, not inferred

The Delete-session dialog is portaled to `body` behind two `position: fixed`
layers at `z-index: 50` (`packages/ui/src/context/dialog.tsx:168-222`).

On current `dev` the sidebar panel carries
`[contain:layout_style_paint]` (`packages/app/src/shell/shell.tsx:264`).
When the pointer moves after the dialog opens, Firefox composites that
contained panel (and `main`, which also has `contain: content`) above the
fixed dialog layers. The DOM is unaffected: hit-testing resolves inside the
dialog, `isVisible()` stays true, computed `display/visibility/opacity` stay
`flex/visible/1`, and a CDP page screenshot still shows the dialog. Only the
real composited screen loses the dialog and its dimmed backdrop.

Runtime A/B on Linux Firefox 159 under Xvfb (injected CSS, all else equal):

| CSS on the panel | Composited result |
|---|---|
| `contain: layout style paint` (base) | BUG |
| `contain: layout` or `contain: paint` | BUG |
| `contain: style` | FIXED |
| `contain: none` | FIXED |
| `isolation: isolate` on the sidebar `<aside>` | BUG |

Adding `isolation: isolate` to the sidebar region root, the fix proposed from
the older `1a85993` source, does **not** fix current `dev`. That candidate was
reverted. The load-bearing property is containment on the panel, not stacking
on the aside.

## Fix — 2 files, +16/−3

- `packages/app/src/shell/shell.tsx`: sidebar panel uses `[contain:style]`
  instead of `[contain:layout_style_paint]`, with one decision comment.
  `overflow-clip` and the divider bleed remain, so clipping is unchanged.
- `packages/app/e2e/regression/shell-panel-spacing.spec.ts`: regression test
  asserts the panel keeps only style containment.

## Verification

| Gate | Result |
|---|---|
| Linux Firefox 159, Xvfb, real composited `x11grab` capture, before fix | BUG — pixel at (1000,300) = `(255,255,255)`, no dialog or backdrop after pointer move |
| Same repro after fix | FIXED — pixel `(153,153,153)`, dialog and backdrop remain |
| CDP page screenshot | dialog shown in both runs, so DOM tests cannot catch this |
| New e2e regression, source reverted | RED — `expect(...).toHaveCSS("style")`, received `"content"` |
| New e2e regression, fix applied | GREEN 1/1 |
| Full `shell-panel-spacing.spec.ts` | 11/11 pass |
| `bun run typecheck:tsc` | 33/33 tasks, exit 0 |
| `oxlint` on both changed files | exit 0, no findings |

Two adjacent checks failed identically on pristine `dev` (stashed control), so
they are pre-existing and not regressions:

- `quote-comment-machine.test.ts > a rejected send fails...` — control run also
  fails it (1–2 fails per run in `packages/app` unit suite).
- `panel-edges.spec.ts > content beside a panel follows...` — control fails on
  the same heading-not-found assertion.

`bun run check` is not authoritative on this machine: it reports missing
`check` scripts in untouched packages (`http-recorder`, `data-core`) and then
turbo segfaults under bun 1.4.0 / node 24.22.0 (exit 139). The earlier fork
push used bun 1.4.4 + node 26, where `check` passed 35/35. Strict `tsc` and
targeted oxlint are the gates used here.

The 2026-11-17 fork branch `fix/firefox-delete-dialog-stacking` at `1654b7002a`
holds the superseded `isolate` fix. It must be replaced or abandoned before
any PR; no push was made in this session.

Screenshots and raw logs: `/data/tmp/opencode/63541/shots/` and
`/data/tmp/opencode/63541/*.log` (outside the repo).

## Claim draft — owner posts, agent does not

> I'd like to take this one. The bot's Firefox repro narrows it to the
> Delete-session dialog's stacking order: the dialog stays in the DOM and keeps
> receiving clicks, but Firefox paints the sidebar and chat panel over it. On
> latest dev (1a85993) the dialog sits above chat, yet the sidebar still draws
> above the backdrop. I'll trace that stacking chain and open a small fix against
> dev with before/after captures.

This draft predates the Linux finding; if the owner posts it, the wording about
`1a85993` should be updated to current `dev`.

## Review round — 2026-11-18

`opencodejr[bot]` reviewed #64650 with two points, both closed:

1. The added e2e case asserted computed `contain: style` and could not fail on
   the paint bug. Dropped in commit `b66789f test(web): drop brittle assertion`,
   with the unused `seed` import. There is no reliable e2e seam for a compositor
   fault; the real-surface screen capture is the proof. Per
   `packages/app/AGENTS.md`, a test that cannot fail must not be kept.
2. The reporter saw the dialog behind the side file preview; `side-region.tsx`
   and `panels.tsx` still use `contain-strict`. Re-ran the headed Firefox/Xvfb
   capture with `AGENTS.md` open in the file preview, comparing the real `dev`
   file against this branch via Vite HMR. No dialog: pixel (1000,300) 255 on
   base → 153 with the fix. File preview open: sidebar pixel (100,400) 250
   (undimmed) on base → 150 (dimmed) with the fix; the preview itself is 153 in
   both, so those panels need no change. Second before/after pair uploaded to
   fork branch `pr-assets-63541` as `63541-preview-before.png` and
   `63541-preview-after.png`, embedded in the PR body. Note: injecting the old
   CSS after page load did not reproduce the bug; the differential must run on
   the real base file.

PR body updated to the new evidence and a reply posted to the bot review at
https://github.com/anomalyco/opencode/pull/64650#issuecomment-6979685212.
Final PR diff is one class in `shell.tsx`. Gates: `bun run check` 35/35,
`typecheck:tsc` 33/33, `shell-panel-spacing.spec.ts` 10/10, oxlint clean.

Re-review on push 1 at 13:20 UTC: "Nothing else to raise", public API unchanged.
`gh pr merge 64650 --squash` was refused with "the base branch policy prohibits
the merge". The real cause is permissions: `gh api repos/anomalyco/opencode`
reports `push:false`, `admin:false`, `maintain:false` for `stussysenik`, so only
a maintainer with write access can merge. No admin override was used. Fork-PR
CI also needs maintainer approval (DOCS.md 2026-11-16). PR stays open.
