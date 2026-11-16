# Scenarios — Storybook issue #37381

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — The error names `main.ts` instead of `preview.tsx`

**Setup:** In bitwarden-clients, `.storybook/preview.tsx` declares
`parameters.options.storySort` with a computed key. `.storybook/main.ts` also
exists and holds no `storySort` key.

**Steps**

1. `story-sort-to-main.ts:28-41` `check()` calls `preview.remove(storySortPath)`.
2. The first mutation diagnostic is stored as `previewProblem`.
3. `:46-52` `transform()` throws `fail(previewProblem)` inside the hook whose
   filter is `{ kind: ['main'] }`.
4. `pipeline.ts:210-215` builds the `FileFailure` from the executing hook's
   `context.id` and `kind`, so `file` becomes `mainConfigPath`.
5. `pipeline.ts:348-352` formats the line as `file: message`.

**Before:** The printed error names `.storybook/main.ts`. The dynamic-key
message is correct; the file is not.

**After:** `fail(previewProblem, previewConfigPath)` at `:50-51` composes
`in .storybook/preview.tsx` into the message. The printed error names the
preview file.

**Evidence:** `story-sort-to-main.ts:28-41`, `:46-52`, `:50-51`;
`pipeline.ts:210-215`, `:348-352`. New test asserts `previewConfigPath` in the
message.

## S2 — Both files stay untouched

**Setup:** The pipeline writes files one at a time, so failing before any write
keeps the migration atomic.

**Steps**

1. `transform()` throws before a write is issued.
2. `pipeline.ts:189-192` `failedOnMain` stops the other files.
3. The preview hook never runs.
4. No file is written for either config.

**Before:** `.storybook/main.ts` and `.storybook/preview.tsx` both untouched.

**After:** Both untouched. The early throw is deliberately kept; only the
message and the link change.

**Evidence:** `pipeline.ts:259-263` (one file at a time); `expectUntouched`
tests, parameterized or split into `expectPreviewProblem` and
`expectMainProblem`.

## S3 — Guide link with `upgrade --yes`

**Setup:** The upgrade runs non-interactively with `--yes`, so no hint is shown.
`multi-project.ts:277-279` places `fix.link` in the interactive hint only.

**Steps**

1. `check()` returns `previewProblem`.
2. `fail()` builds the failure message.
3. Before the fix, the `MIGRATION.md#storysort` link is absent from the output.
4. After the fix, `migrationLink` is a top-level const used by `fail()` and by
   `link`.

**Before:** No migration guide link reaches the user.

**After:** The message appends `See MIGRATION.md#storysort`, and `link` carries
the same value.

**Evidence:** `multi-project.ts:277-279`; new test asserts the
`MIGRATION.md#storysort` link in the failure message.

## S4 — Main-config failures keep their file name

**Setup:** Three other failure paths in the same fix refer to main config.

**Steps**

1. Each path calls plain `fail(reason)` with no file argument.
2. `pipeline.ts:210-215` derives the file from the main hook context.
3. The printed name stays `.storybook/main.ts`.
4. Full automigrate suite runs after the change.

**Before:** `.storybook/main.ts` named on all three paths.

**After:** `.storybook/main.ts` named on all three paths. Only the preview
problem takes the optional file argument.

**Evidence:** Three plain `fail(reason)` sites; green 75/75 after the fix;
full automigrate 754/754.

## Boundaries

- Scope is the storySort automigration error message and guide link. The early
  throw and file-write order are unchanged.
- Danger aggregate fails on two maintainer-only label checks: `bug` via bot and
  `qa:skip` via human. Danger JS, agentscan, get-branch and get-parameters pass;
  Greptile 5/5 "safe to merge".
- The PR is tagged `agent-scan:automated`. A real person must respond within
  3 days or the PR auto-closes.
- No live bitwarden-clients upgrade run. Evidence is unit tests.
