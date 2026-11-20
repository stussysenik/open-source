# penpot #13160 — review: fix Clear undo keys and snap labels in shortcuts docs

Upstream: https://github.com/penpot/penpot/pull/13160
Target repo: penpot/penpot · Area: user-guide docs (`docs/user-guide/first-steps/shortcuts.njk`) · Action: review only
Status: COMMENT review posted 2026-11-20 after owner yes; verified on `GET /pulls/13160/reviews` at 02:20:32Z

## Links

- PR: https://github.com/penpot/penpot/pull/13160 — open, non-draft, base `develop`, head
  `docs-shortcut-labels@a833d3199bdf99c21363e2c9af3081c26d17c38e`, +3/−3 in 1 file, 1 commit
- Reviews at time of read: none (0 review comments, 1 coverage-bot issue comment)
- Posted review body: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr13160-review.md`
- Local diff: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr13160.diff` (29 lines)
- PR body states AI-assisted (`claude-opus-5-5`) and cites #13068 as the source of the two leftovers

## What the PR does

Three cells in the shortcuts table (`Shortcut | Linux and Windows | macOS`):

1. Clear undo row (`shortcuts.njk:123-126`): removes `Ctrl Q`, keeps `Alt Q` in the Linux/Windows
   column, adds `⌥ Q` in the macOS column.
2. `'` row (`shortcuts.njk:263`): "Snap to grid" → "Snap to guides".
3. `G` row (`shortcuts.njk:268`): "Snap to guides" → "Snap to ruler guides".

## Findings

No blocking finding. All three changes match the source actions and translation labels.

- `:clear-undo` is `:command "alt+q"` with tooltip `(ds/alt "Q")` (`shortcuts.cljs:94-96`), identical
  on every platform — the removed Ctrl+Q was wrong. `Alt Q | ⌥ Q` matches the existing Alt/⌥ rows
  (`shortcuts.njk:67-93,219-220`) and the label "Clear undo" (`en.po:5093-5094`).
- `'` is `:toggle-snap-guides`: `(ds/c-mod "shift+'")`, tooltip meta-shift "'" (`shortcuts.cljs:630-636`),
  label `shortcuts.toggle-snap-guides` = "Snap to guides" (`en.po:5709-5710`).
- `G` is `:toggle-snap-ruler-guide`: `(ds/c-mod "shift+g")`, tooltip meta-shift "G"
  (`shortcuts.cljs:623-628`), label `shortcuts.toggle-snap-ruler-guide` = "Snap to ruler guides"
  (`en.po:5713-5714`).
- Both snap labels match the main-menu enable labels (`en.po:6831-6840`), and the distinct
  "Snap to pixel grid" row (`shortcuts.njk:273`) and "Snap to nodes" row (`shortcuts.njk:666`) remain.
- Docs-only: no behavior change. The PR body's only stated check is `scripts/check-commit` (file exists
  at `scripts/check-commit`); no docs render was re-run in this diff-only review.

## Verdict

`1 PASS — Clear undo is platform-independent alt+q, row now Alt Q | ⌥ Q — shortcuts.cljs:94-96; shortcuts.njk:123-126,67-93,219-220; en.po:5093-5094`

`2 PASS — ' maps to :toggle-snap-guides = "Snap to guides" — shortcuts.cljs:630-636; en.po:5709-5710; shortcuts.njk:263`

`3 PASS — G maps to :toggle-snap-ruler-guide = "Snap to ruler guides" — shortcuts.cljs:623-628; en.po:5713-5714; shortcuts.njk:268`

`4 PASS — no duplicate or orphaned snap rows — shortcuts.njk:273,666; en.po:6831-6840`
