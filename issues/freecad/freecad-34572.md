# FreeCAD #34572 — prepared, not published

Issue: https://github.com/FreeCAD/FreeCAD/issues/34572
PR: https://github.com/FreeCAD/FreeCAD/pull/34633
State 2026-11-26: PR OPEN, MERGEABLE, head `9e7f707`, base `main`, fork
`stussysenik/FreeCAD`, branch `fix/draft-hyperlink-dashes`. Commit author
`stussysenik <35629779+stussysenik@users.noreply.github.com>`; GitHub reports
`verified: false` (reason `unsigned`, no signing key passphrase).
Record: `issues/freecad/freecad-34572.patch`,
`issues/freecad/verify-freecad-34572.py`; clone `~/Desktop/freecad`.
The responsibility checkbox in the PR body is deliberately unchecked — the
owner must tick it after review. Communication stays in the owner's hands.

## Problem

`Draft_Text` / `Draft_Label` hyperlink discovery in
`src/Mod/Draft/draftguitools/gui_hyperlink.py:95` uses the character class
`[\w\\/: ]`, which excludes `-`. A path with a dash in the basename produces no
match at all; a dash in a directory name makes the regex match only the tail
(`/UnnamedCircle.pdf`), so "Open Links" offers a relative path and fails with
`File not found`. Reporter Roy-043, open 2026-11-23, no claimant, no open PR
references #34572. Label `Status: Needs confirmation`.

## Fix

One character: add a literal `-` at the end of the class —
`[\w\\/: -]`. The prefix detector in `open_hyperlink` needs no change.

## Verification 2026-11-26

- `verify-freecad-34572.py` extracts the regex literal from the checked-out
  source with `ast`, so it tests the real pattern, not a copy.
- Base: exit 1 — `Unnamed-Circle.pdf` gives `[]`, `test-hyperlinks/...` gives
  `['/UnnamedCircle.pdf']`.
- Patched: exit 0 — both give the full absolute path.
- `python3 -m py_compile` on the patched module exit 0.

## Gates not run

No FreeCAD checkout or runtime: disk fell to 886 MiB, while Pixi build is
documented at ~103 min on CI and needs a large dependency set. Neither
`pixi run pre-commit` nor `FreeCADCmd -t <module>` was run. No GUI before/after
screenshot. The PR body must say this and label the fix unverified in-app.

## Owner gates before publication

- Confirm the reporter's two cases in a real FreeCAD build before posting, or
  publish explicitly as unverified.
- Commit trailer in every commit: `Assisted-by: Hy4 Flash Free (hy4-flash-free)`.
- PR body: natural-language AI disclosure, `Fixes #34572`, before/after images
  or the exact reproduced trace, and a note that required CI needs an
  `Approved:` label from a maintainer.
- Accept ~21.7-day median merge and Monday review cadence.
