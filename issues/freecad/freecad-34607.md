# FreeCAD #34607 — PR #34636

Issue: https://github.com/FreeCAD/FreeCAD/issues/34607
PR: https://github.com/FreeCAD/FreeCAD/pull/34636
State 2026-11-26: PR OPEN, MERGEABLE, head `d6f48a7`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/cam-comment-annotation`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. AI responsibility
checkbox deliberately unchecked. Clone `~/Desktop/freecad`.

## Problem

`Command::setFromGCode()` in `src/Mod/CAM/App/Command.cpp:184` splits at the
first `"; "`, even inside a parenthesis comment. `(a comment; with a semicolon)`
becomes the invalid name `ta comment`. `Toolpath::SaveDocFile()` writes that
name; on open `setFromGCode()` throws and the whole toolpath is discarded.

## Fix

New `findAnnotationSeparator()` helper scans with parenthesis depth and returns
only a separator at depth zero. One file, +21/−1.

## Verification 2026-11-26

- `verify-freecad-34607.py` extracts the exact `setFromGCode` body and helper
  from the checked-out C++ file and compiles them with clang++ using small
  Boost/Base stubs — no FreeCAD build.
- Base on `upstream/main`: exit 1 — `ta comment`.
- Patched: exit 0 — 5 cases pass, including two normal `"; "` annotations.
- `gh pr view` read back OPEN/MERGEABLE; `git ls-remote` matched head `d6f48a7`.

## Gates not run

No local FreeCAD runtime, no build, no pre-commit. The PR body says so and
leaves in-app verification open. macOS/Windows Pixi checks need a maintainer
`Approved:` label.
