# Scenarios — Storybook issue #37382

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Cancellation warning lacks a written reference

**Setup:** Angular 10.x project on `@storybook/angular`; the angular-vite
migration is left unselected.

**Steps**

1. Run `npx storybook upgrade` with this PR's build.
2. The `skills` fix reaches the cancellation branch at `skills.ts:52-59`.
3. Read the warning in the upgrade report.

**Before:** The warning prints the two commands —
`npx storybook automigrate angular-to-angular-vite` and
`npx storybook automigrate skills` — but links nowhere. The requirement exists
only in that terminal output.

**After:** The same warning prints the same commands and links to the new
`Storybook skills on Angular projects` section. `skills: cancelled` and the
`return false` are unchanged.

**Evidence:** `skills.ts:56-59`; `issues/storybook/storybook-37382-pr-body.md:28-32`;
red assertion 1/21 → green 21/21.

## S2 — Migration guide states the requirement

**Setup:** A user follows the warning link to check why skills were skipped.

**Steps**

1. Open the warning link.
2. Find the new section in the table of contents.
3. Read the stated requirement.

**Before:** No section and no TOC entry. The link does not exist, so there is
nothing to open.

**After:** The section is listed in the TOC and states that Storybook skills on
Angular projects need `@storybook/angular-vite`.

**Evidence:** `issues/storybook/storybook-branches.md:54-64`;
`issues/storybook/storybook-37382-pr-body.md:9-11`.

## S3 — Cancellation outcome stays the same

**Setup:** The same Angular project finishes its upgrade with skills cancelled.

**Steps**

1. Read the fix status in the report — `skills: cancelled`.
2. Check the project root for `skills-lock.json`.
3. Read the reason after the terminal is closed.

**Before:** `skills: cancelled`, no `skills-lock.json`, reason present only in
the warning text.

**After:** Same status and same absence of a lock file. The reason is now also
in `MIGRATION.md`, so it survives the session.

**Evidence:** `issues/storybook/storybook-37382-pr-body.md:28-30`; manual testing steps 1-2.

## S4 — Supported Angular path is untouched

**Setup:** An Angular project where the angular-vite migration runs and its
package is installed.

**Steps**

1. The angular-vite migration adds `@storybook/angular-vite`.
2. The `skills` fix checks dependencies at `skills.ts:51-55`.
3. `installSkills()` runs at `skills.ts:61-65`.

**Before:** Skills install.

**After:** Skills install. The change is documentation plus one warning link;
the install path has no new behavior to regress.

**Evidence:** `skills.ts:51-65`; green 21/21 and 753 pass / 38 files.

## Boundaries

- Scope: the cancellation warning and `MIGRATION.md`. Install logic is unchanged.
- The new anchor was not verified against a built or published docs site.
- No live Angular 10.x upgrade was run; manual steps are drafted in the PR body.
- No fork, push or PR. Publishing needs an explicit owner yes; the owner writes
  the PR message.
- AI assistance disclosed: Claude (via OpenCode) wrote the change and assertion;
  a human reviewed the diff and gates.
