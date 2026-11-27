# FreeCAD #34384 — PR #34635

Issue: https://github.com/FreeCAD/FreeCAD/issues/34384
PR: https://github.com/FreeCAD/FreeCAD/pull/34635
State 2026-11-26: PR OPEN, MERGEABLE, head `99fce41`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/elmer-material-references`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. AI responsibility
checkbox deliberately unchecked — owner ticks after review. Clone `~/Desktop/freecad`.

## Problem

`handleHeatMaterial`, `handleFlowMaterial` and `handleStaticCurrentMaterial` give
a material with no references to `getAllBodies()`. When that material appears
after the assigned ones in the analysis tree, it writes its values over theirs.
The result depends on tree order and nothing warns the user.

## Fix

In each writer, track bodies assigned by referenced materials and let an
unreferenced material fill only unassigned bodies. 3 files, +21/−3.

## Verification 2026-11-26

- `verify-freecad-34384.py` extracts the three real methods with `ast` and runs
  them with Copper→Body1, Invar→Body2 and an unreferenced Default material last.
- Base on `upstream/main`: exit 1 on all three writers — both bodies end up Default.
- Patched: exit 0 on all three — Body1 Copper, Body2 Invar.
- `python3 -m py_compile` on all three files exit 0.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `99fce41`.

## Gates not run

No local FreeCAD runtime, no Elmer, no build, no pre-commit. The PR body says so
and leaves in-app verification open. macOS/Windows Pixi checks need a maintainer
`Approved:` label.
