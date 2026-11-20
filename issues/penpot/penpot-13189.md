# penpot #13189 — review: options button on color assets

Upstream: https://github.com/penpot/penpot/pull/13189
Target repo: penpot/penpot · Area: workspace sidebar color assets (`colors.cljs`, `colors.scss`) · Action: review only
Status: COMMENTED review posted 2026-11-20 after owner yes; verified on `GET /pulls/13189/reviews`

## Links

- PR: https://github.com/penpot/penpot/pull/13189 — open, base `develop`, head
  `bhardwajhimanshu2515/penpot:color-assets-options-button@6a2a669`, +37/−1 in 2 files
- Closes: https://github.com/penpot/penpot/issues/12618 — `good first issue, contribution welcome`,
  no milestone, no assignee; "Missing three-dot menu on Color Assets for tablet users"
- Issue tracked locally in `targets/issues.md`
- Local diff: `/tmp/pr13189.diff` (68 lines)
- CI: only `triage` check passes (`require-milestone.yml` gate); no build/test run
- Reviews at time of read: none

## What the PR does

Adds a three-dot `icon-button*` to each local color asset row when not read-only and not editing.
Click opens the same `assets-context-menu*` as a right-click, positioned at the button's bottom-left.
`dom/stop-propagation` keeps the click from applying the color. CSS reuses the
`element-set-actions` / `--actions-visibility` pattern from
`sidebar/options/menus/typography.scss`, adding `:focus-within` and `@media (hover: none)`.

## Findings

1. **Nit — `:focus-within` reveal cannot fire from the keyboard** (`colors.scss:53-60`,
   `colors.scss:63-71`). The button starts at `visibility: var(--actions-visibility, hidden)`.
   An element with `visibility: hidden` is removed from the tab order, and `.asset-list-item`
   has no other focusable descendant (`:254-261` is a plain `div`/`span`, `:208` has no
   `tabindex`). So no element inside the row can receive focus, and `:focus-within` at
   `:54` is dead code for keyboard users. Mouse (`:hover`) and touch (`@media (hover: none)`)
   both work, so the tablet case in #12618 is fixed — only the keyboard path the CSS claims
   to support is missing. Keep the button focusable (`visibility: visible` with `opacity: 0`,
   restore opacity on `:hover`/`:focus-within`) or drop `:focus-within`.
2. **FYI — the menu-open body is duplicated** (`colors.cljs:157-169` vs `:139-155`).
   Both handlers run the same "clear selection, then `swap! menu-state open-context-menu`"
   sequence; only `prevent-default` vs `stop-propagation` and the position source differ.
   Extract one helper taking `pos` so the selection invariant lives in one place.
3. **FYI — no test added.** Penpot has UI component tests (`frontend/test/frontend_tests/ui/`);
   the copy-button PR #12658 adds one. A test asserting the button renders only for local,
   editable, non-editing colors and that its click does not apply the color would pin this down.

## Verified good

- Reuses the existing `labels.options` string (`frontend/translations/en.po:3387` → "Options");
  no new translation key.
- Uses the reserved third grid column `$assets-button-width` (`colors.scss:21`), so adding the
  button does not shift the row.
- Position source is correct: `get-current-target` on the `icon-button*` handler is the `<button>`
  (`ds/buttons/icon_button.cljs:43-56`), `get-bounding-rect` returns viewport coords
  (`app/util/dom.cljs:476`), `open-context-menu` adds 10px x (`assets/common.cljs:103-110`),
  and `context_menu_a11y.cljs:103-120` flips the menu when it would leave the viewport.
- `stop-propagation` prevents the parent `:on-click (when-not editing? on-click)` at
  `colors.cljs:211` from applying the color.
- Same gating as the existing right-click menu (`is-local`, `not read-only?`).
- CSS modules prefix classes per file (`app/main/style.clj:62-74`), so the identical
  `.element-set-actions` class in `options/menus/typography.scss` cannot collide.

## Verdict

`1 FAIL — :focus-within reveal is unreachable by keyboard — colors.scss:63-65 hides the button from tab order; colors.scss:54 depends on focus`

`2 PASS — reported tablet case and menu placement are correct — colors.scss:68 hover:none + context_menu_a11y.cljs:103-120 viewport clamp`

## Verification limit

Diff-only review. Source reads came from raw `develop` files and the PR head via `curl`;
no ClojureScript toolchain or browser locally, so nothing was built or clicked. Visual and
touch behavior are not self-graded.

## Activity

- 2026-11-20 — Read the full 68-line diff, verified `labels.options`, the CSS-module prefixing,
  the `icon-button*` event target, `open-context-menu` positioning and viewport clamping against
  raw `develop` source; wrote this record. No code, no fork branch.
- 2026-11-20 — Owner said "Open the PR"; posted the COMMENT review via `gh pr review 13189 --repo
  penpot/penpot --comment --body-file`. Verified `GET /repos/penpot/penpot/pulls/13189/reviews`
  reports `stussysenik COMMENTED` with the posted body.
