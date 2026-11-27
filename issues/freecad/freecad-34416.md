# FreeCAD #34416 — PR #34634

Issue: https://github.com/FreeCAD/FreeCAD/issues/34416
PR: https://github.com/FreeCAD/FreeCAD/pull/34634
State 2026-11-26: PR OPEN, MERGEABLE, head `e7af1c6`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/elmer-total-power-2d`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. AI responsibility
checkbox deliberately unchecked — owner ticks after review. Clone `~/Desktop/freecad`.

## Problem

`_outputHeatBodyForce` in `src/Mod/Fem/femsolver/elmer/equations/heat_writer.py:181`
divides total power by the referenced body's `Volume`. A 2D body is a face, so
`Volume == 0`; the writer emits `Heat Source = Real inf` and ElmerSolver refuses
to read the `.sif`. The existing guard rejects zero heat but not infinite heat.

## Fix

Guard `volume <= 0` before the division and raise `WriteError` naming the
`Total Power` mode and pointing to `Dissipation Rate` for 2D bodies. 1 file, +5.

## Verification 2026-11-26

- `verify-freecad-34416.py` extracts the real method from the checked-out file
  with `ast` and runs it against stubbed FreeCAD units and a zero-volume face.
- Base on `upstream/main`: exit 1 — no error raised.
- Patched: exit 0 — `WriteError` mentions both "volume" and "Dissipation Rate".
- `python3 -m py_compile` on the patched file exit 0.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `e7af1c6`.

## Gates not run

No local FreeCAD runtime, no Elmer, no build, no pre-commit. The PR body says so
and leaves in-app verification open. macOS/Windows Pixi checks need a maintainer
`Approved:` label.
