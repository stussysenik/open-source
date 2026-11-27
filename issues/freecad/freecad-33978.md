# FreeCAD #33978 — PR #34638

Issue: https://github.com/FreeCAD/FreeCAD/issues/33978
PR: https://github.com/FreeCAD/FreeCAD/pull/34638
State 2026-11-26: PR OPEN, MERGEABLE, head `b1a744d`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/fem-frequency-step-time`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. AI responsibility
checkbox deliberately unchecked. Clone `~/Desktop/freecad`. Related: #13887
(low eigenvalues truncated) — this fix covers the frequency half only.

## Problem

`importFrd()` in `src/Mod/Fem/feminout/importCcxFrdResults.py:152` computes
`step_time`, rounds it to two decimals, and appends it to `multistep_value`.
Frequency eigenvalues below 0.005 collapse to 0.0; close modes collide, and the
multistep pipeline rejects duplicate values ("Values need to be unique"), so
`EigenmodeFrequency` stays 0.0.

## Fix

Skip rounding when `result_analysis_type == "frequency"`. All other analysis
types keep the old two-decimal labels. One file, +2/−1.

## Verification 2026-11-26

- `verify-freecad-33978.py` extracts the exact three `step_time` statements
  from `importFrd()` with `ast` and runs them, so no hand-copied logic.
- Base on `upstream/main`: exit 1 — 0.001 → 0.0, 12.3456 → 12.35.
- Patched: exit 0 — 0.001 → 0.001, 12.3456 → 12.3456, static 0.001 → 0.0,
  non-finite → 0.
- Re-run on the real clone before commit: same RED 1 → GREEN 0.
- `python3 -m py_compile` exit 0.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `b1a744d`.

## Gates not run

No local FreeCAD runtime, no build, no pre-commit, no CalculiX solve. The PR
body says so and leaves in-app verification open. macOS/Windows Pixi checks
need a maintainer `Approved:` label.
