Closes #37382
Issue: https://github.com/storybookjs/storybook/issues/37382

## What I did

On Angular projects that still use `@storybook/angular`, the `skills` automigration
is cancelled because the skills need `@storybook/angular-vite`. The warning gave
the two commands to fix it, but the migration guide did not state the requirement.

Added a `Storybook skills on Angular projects` section to MIGRATION.md, listed it
in the table of contents, and made the cancellation warning link to that section.
The warning still prints the exact commands to run.

AI assistance: Claude (via OpenCode) wrote the change and regression assertion; a
human reviewed the diff and gates.

## Checklist for Contributors

### Testing

- [x] unit tests

`yarn test code/lib/cli-storybook/src/automigrate/fixes/skills.test.ts` — 21 passed.
`yarn test code/lib/cli-storybook/src/automigrate` — 753 passed / 38 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

#### Manual testing

1. On an Angular 10.x project on `@storybook/angular`, run the upgrade with this
   PR's build and leave the angular-vite migration unselected.
2. Confirm `skills: cancelled`, no `skills-lock.json`, and the reason in the warning.
3. Open the link in the warning and confirm it lands on the new migration-guide
   section that states the `@storybook/angular-vite` requirement.

### Documentation

- [x] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update MIGRATION.MD
