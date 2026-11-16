Closes #37377
Issue: https://github.com/storybookjs/storybook/issues/37377

## What I did

The docgen TypeScript check used the first installed copy, which in a monorepo can
belong to another workspace or catalog. It now resolves the project's declared
range through `{ preferDeclared: true }`, including pnpm catalogs. Other callers
are unchanged.

AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.

## Evidence

Red: `{ version: '7.0.2' }` → `null`; catalog `7.0.2` → `6.0.2`.
`yarn test code/lib/cli-storybook/src/automigrate code/core/src/common/js-package-manager` — 1046 pass / 51 files.
`yarn fmt:check`, `yarn lint`, CLI tsc — exit 0.

## Open review questions

- Greptile P1 (`JsPackageManager.ts:344`): root declarations override the app's declaration.
- Greptile P1 (`docgen-typescript.ts:21`): ranges such as `>=6` read as `6.0.0`.
- Both tests mock `getAllDependencies()`; these cases are untested.

## Merge Danger

**Door:** two-way — revert restores the installed-copy lookup.

**Blast Radius:** CLI upgrade advice in catalog and multi-manifest workspaces.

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

1. In a pnpm monorepo declaring TypeScript 6 through a catalog with TypeScript 7
   installed elsewhere, run `upgrade --yes` with this build.
2. No TypeScript 7 notice appears; a project that declares TypeScript 7 still gets one.

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update
      [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

Not applicable — warning text unchanged; only its version source changed.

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
