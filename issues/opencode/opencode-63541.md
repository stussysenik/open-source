# opencode #63541 — Firefox Delete-session dialog paints under the sidebar

Status: candidate fix applied locally in `~/Desktop/opencode` working tree, **not committed or published**. Claim comment drafted, awaiting owner post. No fork, no branch push, no PR, no issue reply. Linux visual verification was impossible on this machine. 2026-11-17.
Issue: https://github.com/anomalyco/opencode/issues/63541
Base: `dev` at `00016308be` (clone `~/Desktop/opencode`).

## Why this issue

`reproduced`, `type/bug`, `area/web`, `version/v2`, `platform/linux`. Reporter
`paperbenni`, opened 2026-11-12. Bot reproduced on Xvfb; #64025 is a closed
duplicate; no open fix PR at check time. Selected as the highest-mergeability
lane: bot-reproduced, unclaimed, owner approved claiming.

## Root cause — established from code, not yet from a Linux runtime

The Delete-session dialog is portaled to `body` with overlay and layer at
`z-index: 50` (`packages/ui/src/context/dialog.tsx:168-222`,
`packages/ui/src/overlays/dialog/dialog.css:3-17`). Hit-testing reports the
dialog on top, so this is a compositor paint-order fault, not a stacking-rule or
pointer-event fault.

The sidebar is the one region root still missing the containment the chat panel
and composer already carry:

- `<aside data-slot="vertical-tabs-sidebar" class="relative z-10 ...">` —
  `packages/app/src/shell/shell.tsx:246-258` (z-index only, no isolation).
- Its panel is `[contain:layout_style_paint]` (`:264`).
- Its mount is `contain-strict` + `will-change-[opacity]` (`:282`), with
  `style.opacity` / `style.transform` driven each frame by `paintSidebarContents`
  (`:82-93`) — a promoted compositor layer.

The chat panel was given `isolate` in `15b5948601` (`:383`) and the composer
region in `story-model.tsx:266-268` with the comment "Contain the composer
region's z-index as the app's session chat panel does, so portaled menus open
above it." The bot confirmed chat is fixed but the sidebar still paints above
the dimmed backdrop. The fix is to carry the same containment to the sidebar's
region root.

## Fix — 1 file, 2 insertions, 1 deletion

`packages/app/src/shell/shell.tsx`: add `isolate` to the sidebar `<aside>` and
one decision comment above it. Mirrors the proven chat/composer pattern at the
same region-root level; no animation or layout change (`isolate` only forces a
stacking/grouping boundary on an element that already had one via `z-10`).

## Gates

| Gate | Result |
|---|---|
| `bun run typecheck:tsc` (strict, all packages) | 33/33 passed |
| `oxlint packages/app/src/shell/shell.tsx` | exit 0, no findings |
| Firefox 150.0.2 (rev 1522) headed repro, macOS, compositor `screencapture` | dialog paints above dimmed sidebar and chat; no regression |
| `bun run check` | FAILS on missing `check` scripts in untouched `nav-menus`, `schema`, `theme` — pre-existing, unrelated to this one-file change; strict tsc above is the authoritative gate |

## Verification gap — do not present as verified

The bug does not reproduce on macOS (clean composited capture, dialog correctly
on top) and there is no Linux runtime on this machine (docker, podman, colima,
lima, qemu all absent). A DOM-level test cannot catch a compositor paint fault,
so no RED/GREEN test was fabricated. The fix is pattern-based and locally
regression-free, but **whether it actually fixes #63541 on Linux is unverified**.
Bot, CI or a maintainer with Linux must confirm the before/after there before the
claim "fixes #63541" is made.

## Claim draft — owner posts, agent does not

> I'd like to take this one. The bot's Firefox repro narrows it to the
> Delete-session dialog's stacking order: the dialog stays in the DOM and keeps
> receiving clicks, but Firefox paints the sidebar and chat panel over it. On
> latest dev (1a85993) the dialog sits above chat, yet the sidebar still draws
> above the backdrop. I'll trace that stacking chain and open a small fix against
> dev with before/after captures.
