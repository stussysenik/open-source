Closes #37377
Issue: https://github.com/storybookjs/storybook/issues/37377

## What I did

The `typescript-compiler-api` automigration resolved the TypeScript version through
`getDeclaredVersionSpecifier`, which prefers the first installed copy of a package. In
a monorepo that copy can belong to another workspace or catalog: the repro declares
TypeScript 6.0.2 for its Storybook project, while another catalog installs 7.0.2, so
the upgrade printed a TypeScript 7 / side-by-side instruction for a project that
resolves TypeScript 6.0.2.

`getDeclaredVersionSpecifier` now accepts `{ preferDeclared: true }`, which skips the
installed-copy lookup and resolves the project's own declared range, including pnpm
`catalog:` references. The docgen version helper uses that option. Default behavior
for all other callers is unchanged.

AI assistance: an AI assistant (Hy4 Flash Free) running in OpenCode wrote the
fix and regression tests; a human reviewed the diff and gates.

## Checklist for Contributors

### Testing

- [x] unit tests

Red first: the new automigration assertion returned `{ version: '7.0.2' }` instead of
`null`; the new catalog assertion returned `7.0.2` instead of `6.0.2`.

`yarn test code/lib/cli-storybook/src/automigrate code/core/src/common/js-package-manager` —
1046 passed / 51 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

#### Manual testing

1. In a pnpm monorepo where the Storybook project declares TypeScript 6 through a
   catalog and another workspace installs TypeScript 7, run the upgrade with this PR's
   CLI build.
2. Confirm `typescript-compiler-api` is not reported and no TypeScript 7 instruction
   is printed.
3. In a project that really declares TypeScript 7.0, confirm the instruction still
   appears (existing tests cover Vue and Angular).

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update MIGRATION.MD

No documentation change: the warning is unchanged; only the version it is based on
is corrected.
