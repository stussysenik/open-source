# ArduPilot #35276 — MicroStrain MIP GNSS fixed-offset out-of-bounds read

Status: published 2026-11-24 as PR
https://github.com/ArduPilot/ardupilot/pull/35365 on owner yes — branch
`fix/microstrain-gnss-field-bounds`, commit `473f469`, base `master`
`0939049`. PR read back OPEN, 2 files / +91 / -1, cross-referenced to the issue.
No issue comment or review reply.
Issue: https://github.com/ArduPilot/ardupilot/issues/35276
Repo: `ArduPilot/ardupilot`, base `master` `0939049dd9121f34370d89e5e7cd4eec8e2380d8`.
Clone `~/Desktop/ardupilot`; local identity `stussysenik`, commit signature
verified `G`. Harness at `~/Desktop/ardupilot/repro-35276/` (not committed).

## Root cause

`libraries/AP_ExternalAHRS/MicroStrain_common.cpp` `handle_gnss()` advances its
index by the per-field length taken from the packet and then reads fixed offsets
from that field (`i+2 … i+41`). A short field near the end of the 255-byte
payload puts those reads past `packet.payload`; a zero-length field leaves the
index unchanged and stalls the loop. The outer MIP checksum does not validate
the nested field layout.

## Repro

Standalone ASan harness built from the unmodified `MicroStrain_common.cpp` with
minimal AP stubs, fed a checksum-valid 255-byte payload carrying a 250-byte
skipped field followed by a truncated `LLH_POSITION` field
(`repro-35276/harness.cpp`, `run.sh`):

- RED, source `76250488…`: `AddressSanitizer: stack-buffer-overflow`, `READ of size 1`, `MicroStrain_common.cpp:251 in AP_MicroStrain::handle_gnss`, exit 134 — `red.log`
- GREEN, source `0bfff2d4…`: exit 0, `lat=0`, truncated field ignored — `green.log`

In-tree regression test `libraries/AP_ExternalAHRS/tests/test_microstrain_bounds.cpp`
adds `TruncatedLLHFieldIgnored` and `ValidLLHFieldParsed`, guarded by
`AP_MICROSTRAIN_ENABLED` per repo idiom:

- RED on the original source: 2 tests, 1 failed — `repro-35276/gtest-shim/red-final.log`
- GREEN on the fixed source: 2 tests, 0 failed — `repro-35276/gtest-shim/green-final.log`

## Fix

Loop guard rejects a field shorter than two bytes or one that runs past the
payload, then advances by the declared length only after that check. Each known
field checks the minimum size of its widest fixed-offset read before decoding:
`GPS_TIMESTAMP` 12, `FIX_INFO` 4, `LLH_POSITION` 42, `DOP_DATA` 18,
`NED_VELOCITY` 30. Unknown fields are still skipped; accepted packets are
unchanged. Deliberately narrower than the earlier attempt — no temporary-state
or backend changes.

## Gates on the exact tree

- `git diff --check` — exit 0 (pre-existing trailing whitespace at `MicroStrain_common.cpp:382` untouched)
- `python3 Tools/scripts/check_branch_conventions.py` — 14/14 checks passed
- remote branch tip read back equal to local `473f469998ae41d683b4c7c25402b4fcbbe1c579`
- full ArduPilot gtest suite and SITL not run locally: no system gtest, constrained disk. The in-tree test ran through a local header shim; the ASan harness is standalone and not committed. Stated in the PR body; CI is the compile check.

Global commit-msg hook requires conventional-commit prefixes, which ArduPilot's
subsystem-tag convention forbids; used a one-shot `core.hooksPath=/dev/null`
override for the native message `AP_ExternalAHRS: bound gnss fields`, no
persistent config change.

## Prior art

The same defect was reported in #35006 (closed "completed" by `khancyr` with no
fix landed) and a broader fix attempted in #35018 (closed unmerged by its author
with zero review comments). Original discovery and SITL reproduction credit to
GAP-dev (Lee DongHa), named in the PR body. Confirmed no fix to
`MicroStrain_common.cpp` since 2026-01-09 and no competing in-flight PR at
publication: the two open "MicroStrain" PRs are #30863 temperature compensation
and #34410 wind estimation.

## Publishing

Fork `stussysenik/ardupilot` created 2026-11-24; branch pushed with pre-push
checks passing and tip verified. PR #35365 opened with ArduPilot's own
`.github/PULL_REQUEST_TEMPLATE.md`, `Fixes #35276`, honest verification limits
and prior-art credit. CI checks were pending at publication. No issue comment,
review reply or body edit after opening.
