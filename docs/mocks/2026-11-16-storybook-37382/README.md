# Storybook issue #37382 — Angular skills requirement undocumented

Treatment date: 2026-11-16 · Status: docs fix local, unsubmitted
Canonical record: `issues/storybook/storybook-branches.md` (section 3) · Issue: https://github.com/storybookjs/storybook/issues/37382

## Problem

On an Angular project still on `@storybook/angular`, the `skills` automigration
is cancelled: the skills need `@storybook/angular-vite`. The cancellation
warning prints the two commands that fix the setup, but `MIGRATION.md` did not
state the requirement. After the terminal closes, the user has no written
reference for why skills were skipped.

## Root cause

The cancellation branch at `skills.ts:52-59` emits the warning and returns
`false`. It carries no link and no durable documentation. `MIGRATION.md` has no
section for the Angular case, so the only record of the requirement is an
ephemeral CLI message. The supported path — angular-vite installed, then
`installSkills()` at `skills.ts:61-65` — was already correct.

## Solution

Commit `68a8842` `Docs: Document the Angular requirement for skills` on local
branch `docs/storybook-37382-skills-requirement`, based on pristine `next` at
`5aea8b6`. Three files, +11/−1. No fork, push or PR.

- `MIGRATION.md` — new `Storybook skills on Angular projects` section stating
  the `@storybook/angular-vite` requirement, plus a table-of-contents entry.
- `skills.ts:56-59` — the cancellation warning now links to that section and
  still prints the exact commands to run.
- `skills.test.ts` — updated assertion for the linked warning; red 1/21 before
  the link, green 21/21 after.

Manual testing steps: `issues/storybook/storybook-37382-pr-body.md:26-32`. AI assistance
disclosed there: Claude (via OpenCode) wrote the change and regression
assertion; a human reviewed the diff and gates.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Cancellation warning | Commands only, no reference | Same commands plus guide link | `skills.ts:56-59`, PR body lines 26-32 |
| S2 | Migration guide section | No section, no TOC entry | New section linked from warning | `issues/storybook/storybook-branches.md:54-64` |
| S3 | Cancellation outcome | `skills: cancelled`, no lock file, reason in terminal only | Same outcome, reason durable in guide | `issues/storybook/storybook-37382-pr-body.md:28-30` |
| S4 | Supported Angular path | Skills install | Unchanged — docs fix only | `skills.ts:51-65` |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: `skills.test.ts` failed 1/21 before the link.
- `yarn test code/lib/cli-storybook/src/automigrate/fixes/skills.test.ts` — 21 pass.
- `yarn test code/lib/cli-storybook/src/automigrate` — 753 pass / 38 files.
- `yarn fmt:check`, `yarn lint`, `./node_modules/.bin/tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
- Manual testing drafted at `issues/storybook/storybook-37382-pr-body.md:26-32` (3 steps): cancelled status, no `skills-lock.json`, warning link lands on the new section.

## Named gaps

- Publishing is an owner gate: no fork, push or PR. The owner writes the PR message.
- No live Angular 10.x upgrade was run; manual steps are drafted, not executed in this pass.
- The new anchor was not checked against a built/published Storybook site; evidence is the source section and test assertion.
- Docs-only change: the cancellation behavior itself is unchanged, so there is no new runtime coverage beyond the warning assertion.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/storybook/storybook-branches.md` (section 3)
- PR body: `issues/storybook/storybook-37382-pr-body.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
