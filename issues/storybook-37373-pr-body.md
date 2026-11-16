Closes #37373
Issue: https://github.com/storybookjs/storybook/issues/37373

## What I did

Storybook 11 removes `parameters.viewport.defaultViewport`, but the upgrade left
the parameter in preview configs and CSF files with no signal. Added a
`remove-default-viewport` automigration that removes it from preview configs and
from CSF meta and story objects, and points to the migration guide's globals API
replacement. Files whose parameters cannot be edited safely are reported as
failures and left untouched.

AI assistance: Claude (via OpenCode) wrote the fix and regression tests; a human
reviewed the diff and gates.

## Checklist for Contributors

### Testing

- [x] unit tests

`yarn test code/lib/cli-storybook/src/automigrate/fixes/remove-default-viewport.test.ts` — 3 passed.
`yarn test code/lib/cli-storybook/src/automigrate` — 756 passed / 39 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

#### Manual testing

1. In a project with `parameters.viewport.defaultViewport` in `.storybook/preview.ts`
   and in a story file, run `npx storybook upgrade` with this PR's build.
2. Confirm the parameter is removed from preview, meta and story parameters.
3. Confirm sibling parameters, such as `docs`, are left intact.
4. Confirm a file with a spread in `viewport` is reported and unchanged.

### Documentation

- [ ] Add or update documentation reflecting your changes
- [x] If you are deprecating/removing a feature, make sure to update MIGRATION.MD

MIGRATION.md already documents the removal; the new automigration links to it.
