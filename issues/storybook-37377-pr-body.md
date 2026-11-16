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

AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.

## Evidence

Red first: the new automigration assertion returned `{ version: '7.0.2' }` instead of `null`; the new catalog assertion returned `7.0.2` instead of `6.0.2`.

`yarn test code/lib/cli-storybook/src/automigrate code/core/src/common/js-package-manager` — 1046 passed / 51 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

## Open review questions

- `getAllDependencies()` gives a root declaration precedence over the app's own declaration — Greptile P1 on `JsPackageManager.ts:344` in this PR.
- A declared range such as `>=6` is read as `6.0.0` — Greptile P1 on `docgen-typescript.ts:21` in this PR.
- Both regression tests mock `getAllDependencies()`; neither case is covered yet.

## Merge Danger

**Door:** two-way. Reverting restores the installed-copy lookup for the docgen version check.

**Blast Radius:** CLI upgrade advice in workspaces that declare TypeScript through another manifest or a pnpm catalog.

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

1. In a pnpm monorepo where the Storybook project declares TypeScript 6 through a
   catalog and another workspace installs TypeScript 7, run the upgrade with this PR's
   CLI build.
2. Confirm `typescript-compiler-api` is not reported and no TypeScript 7 instruction
   is printed.
3. In a project that really declares TypeScript 7.0, confirm the instruction still
   appears (existing tests cover Vue and Angular).

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update
      [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

Documentation/MIGRATION.md: not applicable — the warning text is unchanged; only the version it is based on is corrected.

## Checklist for Maintainers

- [ ] When this PR is ready for testing, add a `ci:focus`, `ci:normal`, or `ci:daily` GitHub label. `ci:focus` runs the typecheck, unit tests, and lint for the changed files, Chromatic on the internal Storybook, the end-to-end jobs whose paths changed, and one sandbox in full for each changed framework, renderer, builder, or library (default `react-vite/default-ts`), plus Chromatic on the other sandboxes that load it, or on every sandbox when a core or addon template story changes. `ci:normal` and `ci:daily` run the sandbox sets in `code/lib/cli-storybook/src/sandbox-templates.ts`. Add `ci:windows` to also run the Windows jobs, or on its own to iterate on Windows failures; it does not report `circleci-completion`, so a PR cannot merge on it alone.
- [ ] Declare whether manual QA will be needed for this PR during the next release, through `qa:needed` or `qa:skip`
- [ ] Make sure this PR contains **one** of the labels below:
   <details>
      <summary>Available labels</summary>

   - `bug`: Internal changes that fixes incorrect behavior.
   - `maintenance`: User-facing maintenance tasks.
   - `dependencies`: Upgrading (sometimes downgrading) dependencies.
   - `build`: Internal-facing build tooling & test updates. Will not show up in release changelog.
   - `cleanup`: Minor cleanup style change. Will not show up in release changelog.
   - `documentation`: Documentation **only** changes. Will not show up in release changelog.
   - `feature request`: Introducing a new feature.
   - `BREAKING CHANGE`: Changes that break compatibility in some way with current major version.
   - `other`: Changes that don't fit in the above categories.

   </details>
