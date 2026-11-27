# FreeCAD #34383 — PR #34637

Issue: https://github.com/FreeCAD/FreeCAD/issues/34383
PR: https://github.com/FreeCAD/FreeCAD/pull/34637
State 2026-11-26: PR OPEN, MERGEABLE, head `7f68781`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/elmer-equation-priority`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. AI responsibility
checkbox deliberately unchecked. Clone `~/Desktop/freecad`.

## Problem

`_equation_creator()` in `src/Mod/Fem/ObjectsFem.py:963` overwrites each
equation's dependency-encoded `Priority` with `255 - len(base_solver.Group)`,
so solver order becomes creation order. With one steady-state iteration a
dependent solver reads the initial field. PR #34413 works around this with a
warning but does not fix it.

## Fix

Keep the creator's priority; use creation order only as a fallback when the
creator left priority at 0. One file, +4/−1. Existing documents keep their
stored priorities.

## Verification 2026-11-26

- `verify-freecad-34383.py` extracts the real `_equation_creator` with `ast`.
- Base on `upstream/main`: exit 1 — Heat 20 and Electricforce 5 both stored 252.
- Patched: exit 0 — 20 stays 20, 5 stays 5, unset priority still falls back to 252.
- `python3 -m py_compile` exit 0.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `7f68781`.

## Gates not run

No local FreeCAD runtime, no build, no pre-commit, no Elmer solve. The PR body
says so and leaves in-app verification open. macOS/Windows Pixi checks need a
maintainer `Approved:` label.
