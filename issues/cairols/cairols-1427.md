# cairols #1427 → PR #1452

Issue: https://github.com/software-mansion/cairols/issues/1427
PR: https://github.com/software-mansion/cairols/pull/1452
State 2026-11-18: PR OPEN, not draft, MERGEABLE, `REVIEW_REQUIRED`,
maintainer edits on, head `55e8845f83`, base `main`, issue cross-referenced.

## Problem

`.github/workflows/ci.yml:100-103` installed `cargo-machete` and ran it, though
the maintainer's issue says `cargo check` now covers it. No open PR referenced
the issue at selection time (rechecked directly).

## Fix

Delete the four install/run lines; regenerate `.github/workflows/actions.lock`
with `gh actions-lock` so the removed pin is not stale. Two files, −10 lines.
This is cairols only — the issue's other three repos are untouched, so the body
says `Refs #1427` rather than claiming to close it.

## Verification on the exact commit `55e8845`

- Scratch assertion: exit 1 on base, exit 0 after.
- `gh actions-lock --verify` exit 0, all 6 workflows valid. The first verify
  caught the stale `taiki-e/install-action@v2.90.3` pin; regenerating the lockfile
  fixed it.
- Ruby YAML parse of `ci.yml` succeeded.
- `cargo +1.94 check --locked` exit 0. The default 1.93 toolchain cannot build
  current dependencies, so 1.94 was installed locally.

Commit unsigned for the same unavailable SSH passphrase as the other PRs.

## Candidate-validation note

This issue survived the direct current-main code quote and open-PR check that
rejected three earlier candidates already fixed on main or already PR'd.
