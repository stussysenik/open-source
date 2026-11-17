# Storybook issue #37373 — defaultViewport removed with no automigration

Treatment date: 2026-11-16 · Status: fix local, unsubmitted
Canonical record: `issues/storybook/storybook-branches.md` (section 2) · Issue: https://github.com/storybookjs/storybook/issues/37373

## Problem

Storybook 11 removes `parameters.viewport.defaultViewport`. The upgrade leaves
the parameter in `.storybook/preview.ts` and in CSF meta and story objects with
no signal. A user upgrades, keeps a dead key, and gets no warning. The removal
is documented in `MIGRATION.md`, but nothing in the upgrade output points there.

## Root cause

The removal shipped with a migration-guide entry at `MIGRATION.md:968-980` and
no fix in the automigrate registry. `fixes/index.ts:37-68` (`allFixes`) is the
list the upgrade runs; with no entry, no codemod scans preview configs or CSF
objects for `parameters.viewport.defaultViewport`. The key is valid syntax, so
the upgrade is a silent no-op.

## Solution

Commit `30e910d` `CLI: Automigrate the removed defaultViewport parameter` on
local branch `fix/storybook-37373-default-viewport`, based on pristine `next` at
`5aea8b6`. Three files, +120/−0. No fork, push or PR.

- `remove-default-viewport.ts` — new fix registered in `fixes/index.ts`; removes
  the parameter from preview configs and from CSF meta and story objects, leaves
  sibling parameters such as `docs` intact, and links the globals API
  replacement in `MIGRATION.md`.
- `remove-default-viewport.test.ts` — stub test covering preview, meta and story
  removal; red 3/3 before the fix, green 3/3 after.
- `fixes/index.ts` — one registry line adds the fix to `allFixes`.

Files that cannot be edited safely, for example a spread inside `viewport`, are
reported as failures and left untouched. Manual testing steps:
`issues/storybook/storybook-37373-pr-body.md:25-38`. AI assistance disclosed there:
Claude (via OpenCode) wrote the fix and regression tests; a human reviewed the
diff and gates.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Preview config key | Survives upgrade, no warning | Removed from `.storybook/preview.ts`; `docs` sibling intact | `issues/storybook/storybook-37373-pr-body.md:27-30` |
| S2 | CSF meta and story keys | Both survive | Removed from meta and story objects | red stub test 3/3 → green 3/3 |
| S3 | Guide pointer | No signal in report | Links `MIGRATION.md:968` globals replacement | `MIGRATION.md:968-980`, `issues/storybook/storybook-37373-pr-body.md:36` |
| S4 | Unsafe edit | Silent, unchanged | Reported as failure, unchanged | `issues/storybook/storybook-37373-pr-body.md:31` |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: the stub test failed 3/3 before the fix.
- `yarn test code/lib/cli-storybook/src/automigrate/fixes/remove-default-viewport.test.ts` — 3 pass.
- `yarn test code/lib/cli-storybook/src/automigrate` — 756 pass / 39 files.
- `yarn fmt:check`, `yarn lint`, `./node_modules/.bin/tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
- Manual testing drafted at `issues/storybook/storybook-37373-pr-body.md:25-38` (4 steps): removal from preview, meta and story; sibling parameters intact; spread file reported and unchanged.

## Named gaps

- Publishing is an owner gate: no fork, push or PR. The owner writes the PR message.
- No live upgrade run on a consumer project; evidence is stub tests plus gates, with manual steps drafted but not executed in this pass.
- Files with a spread inside `viewport` are reported, not migrated — a manual edit remains.
- Upstream CI and maintainer review are unverified; AI assistance is disclosed in the PR body.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/storybook/storybook-branches.md` (section 2)
- PR body: `issues/storybook/storybook-37373-pr-body.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
