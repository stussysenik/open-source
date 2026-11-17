# Storybook issue #37355 — eslintPlugin installs in the wrong package

Treatment date: 2026-11-16 · Status: fix local, verified, waiting on owner to publish
Canonical record: `issues/storybook/storybook-37355.md` · Issue: https://github.com/storybookjs/storybook/issues/37355

## Problem

An upgrade run from `<root>/storybook` with `--config-dir .` in the Gutenberg
monorepo installs `eslint-plugin-storybook` into
`<root>/storybook/package.json`, then prepends
`import storybook from 'eslint-plugin-storybook'` into
`<root>/eslint.config.mjs`. Node resolves bare imports from the importing file,
so the root config fails with `ERR_MODULE_NOT_FOUND`.

## Root cause

`code/core/src/cli/eslintPlugin.ts:33` `findEslintFile` uses
`find.up(..., { cwd: instanceDir, last: getProjectRoot() })`, deliberately
walking up, and returns `<root>/eslint.config.mjs`.
`code/lib/cli-storybook/src/automigrate/fixes/eslint-plugin.ts:51` calls
`addDependencies` without `packageJsonInfo`, so the dependency lands in
`packageManager.primaryPackageJson` — `<root>/storybook/package.json`.
`configureEslintPlugin` prepends the import into the root config. Node resolves
bare imports relative to the importing file, so the package is not found.

## Solution

Branch `fix/storybook-37355-eslint-plugin-package`, commit `67eeb1c` `CLI:
Install the ESLint plugin beside its config`, based on `next` at `5aea8b6`.
Two files, +66/−4. Implemented and verified, waiting on owner to publish.
Maintainer-written `[SB 11 QA]`, `sev:S3`.

- Resolve the nearest `package.json` to the discovered config file with
  `find.up('package.json', { cwd: dirname(eslintConfigFile) })` and pass it as
  `packageJsonInfo` to `addDependencies`. The idiom already exists at
  `code/lib/cli-storybook/src/util.ts:574`.
- Fall back to `primaryPackageJson` when no `package.json` is found.
- No change to `configureEslintPlugin`, `findEslintFile` or any other fix.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Config discovery | `find.up` walks up to `<root>/eslint.config.mjs` | Same — unchanged | `eslintPlugin.ts:33` |
| S2 | Dependency target package | `addDependencies` without `packageJsonInfo`; primary package | Nearest `package.json` passed beside the config | `eslint-plugin.ts:51`, `util.ts:574`; red run test |
| S3 | Bare import at runtime | Root config fails with `ERR_MODULE_NOT_FOUND` | Import resolves from root `node_modules` | `configureEslintPlugin`; new run test |
| S4 | No `package.json` near the config | Fallback to primary package | Fallback retained — unchanged | 799 pass / 39 files |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: new run test 3 pass/1 fail before the fix. `addDependencies` got
  no `packageJsonInfo`; expected `packageJsonInfo.packageJsonPath` to be the root
  `package.json`, got options with only `skipInstall` and `type`.
- Green after: 4 pass.
- `automigrate` + core `eslintPlugin` — 799 pass / 39 files.
- `yarn fmt:write` + `yarn fmt:check`, `yarn lint`,
  `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

## Named gaps

- Publishing is an owner gate. No fork, push or PR. Owner writes the PR message.
- No live Gutenberg upgrade run. Evidence is the new run test.
- The fallback to `primaryPackageJson` remains for a config with no
  `package.json` above it; that path is unchanged by the fix.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/storybook/storybook-37355.md`
- PR body: `issues/storybook/storybook-37355-pr-body.md`
- Review map: `issues/storybook/storybook-branches.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
