Closes #37355
Issue: https://github.com/storybookjs/storybook/issues/37355

## What & why

- BEFORE — upgrading from `<root>/storybook` edits `<root>/eslint.config.mjs` to import `eslint-plugin-storybook` but declares the dependency in `<root>/storybook/package.json`, so loading the root config fails with `ERR_MODULE_NOT_FOUND`
- FIX — `run` resolves the nearest `package.json` to the discovered ESLint config and passes it as `packageJsonInfo` to `addDependencies`, using the existing `util.ts:574` idiom and falling back to `primaryPackageJson` when none is found
- AFTER — the plugin is declared beside the config that imports it and the root config loads; single-package projects keep the previous behavior

AI assistance: Claude (via OpenCode) wrote the fix and regression test; a human reviewed the diff and gates

## Evidence

- RED — the new assertion expected `packageJsonInfo.packageJsonPath` to be the root `package.json` and received an options object with only `skipInstall` and `type` (3 pass / 1 fail)
- GREEN — `yarn test code/lib/cli-storybook/src/automigrate code/core/src/cli/eslintPlugin.test.ts`: 799 passed / 39 files
- Gates — `yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json`: exit 0

## Checklist for Contributors

### Testing

<!-- Please check (put an "x" inside the "[ ]") the applicable items below to communicate how to test your changes -->

#### The changes in this PR are covered in the following automated tests:

- [ ] stories
- [x] unit tests
- [ ] integration tests
- [ ] end-to-end tests

#### Manual testing

> [!CAUTION]
> This section is mandatory for all contributions. If you believe no manual test is necessary, please state so explicitly. Thanks!

1. In a monorepo, run the upgrade from a nested package whose nearest ESLint config lives in the repository root, using this PR's CLI build
2. Confirm `eslint-plugin-storybook` is added to the root `package.json`, not to the nested package's `package.json`
3. From the repository root, run `node -e "import('./eslint.config.mjs')"` and confirm the config loads without `ERR_MODULE_NOT_FOUND`
4. In a single-package project, confirm the plugin is still added to the project's own `package.json` and the config is still updated

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

No documentation change: the automigration's behavior is unchanged except that the dependency is declared where the config can resolve it
