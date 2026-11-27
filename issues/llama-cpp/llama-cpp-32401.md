# llama.cpp #32401 — IQ3_S zero sub-block shifts later sub-blocks

## Links

- Issue: https://github.com/ggml-org/llama.cpp/issues/32401
- Clone: `~/Desktop/llama.cpp`, branch `fix/iq3-s-zero-subblock` off `master`
- Local diff: 2 files, +43 lines. No commit, no push, no PR.

## Root cause

`quantize_row_iq3_s_impl` in `ggml/src/ggml-quants.c` skips the `qs += bs4`
and `signs += bs8` pointer advances when a 32-element sub-block is all zero
(`if (!max) { scales[ib] = 0; continue; }` around line 4256). Every later
sub-block writes its grid indices and signs one slot early, and the last one
writes into unwritten bytes. Dequantization reads by `ib`, so those values
decode against the wrong grid and signs.

## Fix

Two lines inside the `!max` branch: advance `qs` by `bs4` and `signs` by
`bs8` before `continue`. An all-zero sub-block's grid index, qh bits and
signs are zero, so leaving its own slot zeroed is correct.

## Regression test

`tests/test-quantize-fns.cpp`: new `test_quantize_iq3_s_zero_subblock`.
A 256-value deterministic row has elements 32..63 set to zero. Each later
sub-block must have mean absolute error below 0.5. No model or GPU needed.

## Verification on Mac (2026-11-18)

- RED on unpatched source: `iq3_s IQ3_S zero sub-block: FAILED (worst mean error 2.019)`, exit 1.
- GREEN after fix: `... ok (worst mean error 0.155)`, binary exit 0.
- `ctest --test-dir build --output-on-failure -j 8`: 74/74 passed, 0 failed.
- `test-backend-ops -b MTL0 -j 8`: 19359/19359 passed, 240 FA vec slice
  cases with 0 failed, 3/3 backends passed.
- `git diff --check`: clean.

## Manual actions for the owner

llama.cpp forbids the agent from writing prose or publishing. The owner must:

- Write the PR description: link #32401, root cause, RED/GREEN numbers, the
  two-backend check, and an AI-assistance disclosure.
- Write the commit message. If the agent commits on explicit request, the
  trailer is `Assisted-by: <assistant name>`, never `Co-authored-by:`.
- Approve any commit and push; push `fix/iq3-s-zero-subblock` and open the PR.
- Reply to reviewers personally.
- Consider a short confirmation on #32401 that the bug reproduces on
  macOS/CPU - it is labeled `bug-unconfirmed`. Write it personally.
