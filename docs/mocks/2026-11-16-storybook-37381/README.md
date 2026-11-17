# Storybook issue #37381 — storySort error names the wrong file

Treatment date: 2026-11-16 · Status: fix local, Storybook PR #37487 open on `next`, review pending
Canonical record: `issues/storybook/storybook-37381.md` · Issue: https://github.com/storybookjs/storybook/issues/37381

## Problem

An upgrade prints
`/home/agent/workspace/.storybook/main.ts: Cannot automigrate storySort: Cannot
mutate parameters.options.storySort because the target contains dynamic key.
...` but `parameters.options.storySort` lives in `.storybook/preview.tsx`.
Expected: the error names the preview file and links the migration guide's
storySorts section. Reproduction in bitwarden-clients with a computed key in
the same parameters object.

## Root cause

`code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.ts:28-41`
`check()` calls `preview.remove(storySortPath)` and stores the first mutation
diagnostic as `previewProblem`. `:46-52` `transform()` throws
`fail(previewProblem)` inside the hook whose filter is `{ kind: ['main'] }`.
`code/lib/cli-storybook/src/automigrate/pipeline.ts:210-215` `fail()` builds the
`FileFailure` from the currently executing hook's `context.id`/`kind`, so the
file becomes `mainConfigPath`. `:348-352` formats `${file}: ${message}`.
`:189-192` `failedOnMain` stops the other files, so the preview hook never runs
and both files stay untouched. `multi-project.ts:277-279` adds `fix.link` only
to the interactive hint, so `upgrade --yes` never shows the guide link.

## Solution

Branch `fix/story-sort-error-file`, commit `5afe1b7` `CLI: Name the preview file
in storySort migration error`, two files, +24/−6. Storybook PR #37487 is open on
`next`, maintainer edits on, `Closes #37381`, AI tool disclosed.

- Keep the early throw for atomicity — the pipeline writes files one at a time
  (`pipeline.ts:259-263`).
- Add `previewConfigPath` to `StorySortToMainOptions`; return it from `check()`.
- Lift `link` to a top-level `migrationLink` const. `fail(reason, file?)`
  composes `in ${file}` and appends `See ${migrationLink}`.
- Call `fail(previewProblem, previewConfigPath)` at `:50-51`. Leave three
  main-config failures on plain `fail(reason)`; set `link: migrationLink`.
- Tests: parameterize `expectUntouched` (it hardcodes `file: mainConfigPath`,
  `kind: 'main'`) or split into `expectPreviewProblem` and
  `expectMainProblem`; assert the message contains `previewConfigPath` and the
  `MIGRATION.md#storysort` link; add the issue's exact shape.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | File named in the error | `.storybook/main.ts` named | `.storybook/preview.tsx` named | `story-sort-to-main.ts:28-41`, `:50-51`; `pipeline.ts:210-215`, `:348-352` |
| S2 | Both files after the failure | Untouched | Untouched — early throw kept | `pipeline.ts:189-192`, `:259-263`; `expectUntouched` test |
| S3 | Guide link with `upgrade --yes` | No link in output | `MIGRATION.md#storysort` in message and `link` | `multi-project.ts:277-279` |
| S4 | Main-config failure paths | `.storybook/main.ts` named | `.storybook/main.ts` named — unchanged | Three plain `fail(reason)` sites; 754/754 automigrate |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: new test 74 pass/1 fail before the source fix.
- Green after: 75/75; full automigrate 754/754.
- `fmt`, `lint`, `tsc` — exit 0. Re-verified green immediately before push.

## Named gaps

- Danger aggregate fails on two maintainer-only label checks: `bug` via bot and
  `qa:skip` via human. Danger JS, agentscan, get-branch and get-parameters pass;
  Greptile 5/5 "safe to merge".
- The PR is tagged `agent-scan:automated`. A real person must respond within
  3 days or the PR auto-closes.
- Owner acts: respond, get the labels applied, reply to the human review.
- No live bitwarden-clients upgrade run. Evidence is unit tests.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/storybook/storybook-37381.md`
- PR body: `issues/storybook/storybook-37381-pr-body.md`
- Owner commands: `issues/storybook/storybook-37381-pr.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
