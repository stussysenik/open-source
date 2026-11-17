# Paradev issue #9039 — Changes open target ignored for per-file clicks

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/paradev/paradev-9039.md` · Issue: https://github.com/ParadevAI/Paradev/issues/9039

## Problem

`useWorkspacePaneOpeners.ts` reads `changesOpenTarget` only in `openChangesPane`
(the top-bar button). The per-file path `openDiffPane` uses the click policy's
`openInNewTab = false` on an ordinary click, so with no existing diff pane it
falls through to `state.openPane(...)` and splits the active tab instead of
opening a new one. Setting "Changes open target: tab" is ignored for per-file
clicks. All cross-referenced PRs were closed at check time.

## Root cause

The setting has a single read site. `openChangesPane` honors it;
`openDiffPane` does not. On an ordinary click the click policy returns
`openInNewTab = false`. With no existing diff pane to reuse, the false branch
calls `state.openPane(...)`, which splits the active tab. No caller checks
`changesOpenTarget`, so the "tab" choice cannot override the click-policy
default.

## Solution

Commit `eca8284c0` `fix(desktop): honour changes open target` on local branch
`fix/changes-open-target`, based on pristine `db5c02dd6`. Three files,
+40/−1. No fork, push or PR.

- New pure helper `shouldOpenDiffInNewTab`: an explicit new-tab click OR a
  "tab" Changes open target opens a new tab. The setting wins over the click
  policy's default false.
- The per-file open path consults the helper before falling through to
  `state.openPane(...)`.
- `shouldOpenDiffInNewTab.test.ts` — 3 tests, including the case that failed
  before the helper existed.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Top-bar Changes button | Honors "tab" | Unchanged — already read the setting | baseline path |
| S2 | Per-file click, no diff pane | Active tab split | New tab opened | red helper test failed before helper existed |
| S3 | Explicit new-tab click | New tab opened | Unchanged — helper returns true | `shouldOpenDiffInNewTab.test.ts` 3 pass |
| S4 | Existing diff pane open | Pane reused | Unchanged — no split in either build | helper reuse boundary |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: the helper test failed before the helper existed.
- `bun test shouldOpenDiffInNewTab.test.ts` — 3 pass, 0 fail.
- `bun run lint` — exit 0. `bun run typecheck` — 42/42.

## Named gaps

- All cross-referenced PRs were closed at check time; no maintainer merge.
  Bot triage identified the exact code path; no maintainer comment.
- No additional behavioral gaps were recorded in the source facts.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/paradev/paradev-9039.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
