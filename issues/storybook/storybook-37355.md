# Storybook #37355 — eslintPlugin installs the plugin in the wrong package

Status: PR #37735 open on `next`, published 2026-11-24.
Issue: https://github.com/storybookjs/storybook/issues/37355
PR: https://github.com/storybookjs/storybook/pull/37735
Base: `next` at `5aea8b6`. Fork head at publish: `67eeb1c` (match).

## Why this issue

Maintainer-written `[SB 11 QA]` issue, `sev:S3`, labels
`bug, cli, automigrations, internal-qa, upgrade:11.0`. Open, two bot comments,
zero open PRs and zero maintainer comments at check time (re-checked
2026-11-16 immediately before work).

Exact repro in a monorepo (Gutenberg), a stated expected result, and a narrow
code path. The failure is a hard `ERR_MODULE_NOT_FOUND` in the user's ESLint
config after upgrade. Precedent: #37376 closed in four days by a community CLI
automigration PR.

## Evidence

Repro: upgrade is run from `<root>/storybook` with `--config-dir .`.

- `code/core/src/cli/eslintPlugin.ts:33` `findEslintFile` uses
  `find.up(..., { cwd: instanceDir, last: getProjectRoot() })`. It deliberately
  walks up, so it returns `<root>/eslint.config.mjs`.
- `code/lib/cli-storybook/src/automigrate/fixes/eslint-plugin.ts:51` called
  `packageManager.addDependencies({ type: 'devDependencies', skipInstall: true }, ...)`
  with no `packageJsonInfo`, so the dependency landed in
  `packageManager.primaryPackageJson` (`<root>/storybook/package.json`).
- `configureEslintPlugin` prepends `import storybook from 'eslint-plugin-storybook'`
  into `<root>/eslint.config.mjs`. Node resolves bare imports from the importing
  file, so the root config cannot find a package declared only in the child
  package.

## Fix

Branch `fix/storybook-37355-eslint-plugin-package`, commit `67eeb1c`
`CLI: Install the ESLint plugin beside its config`. Two files, +66/−4.

Resolve the nearest `package.json` to the discovered config file with
`find.up('package.json', { cwd: dirname(eslintConfigFile) })` and pass it as
`packageJsonInfo` to `addDependencies`, using the existing repo idiom from
`code/lib/cli-storybook/src/util.ts:574`. Falls back to `primaryPackageJson`
when no `package.json` is found, so previous behavior is preserved at the edge.

No change to `configureEslintPlugin`, to `findEslintFile`, or to any other fix.

## Gates

| Gate | Result |
|---|---|
| New run test before fix | 3 pass / 1 fail; `addDependencies` got no `packageJsonInfo` |
| After fix | 4 passed / 1 file |
| Automigrate + core eslintPlugin suites | 799 passed / 39 files |
| `yarn fmt:write` + `yarn fmt:check` | exit 0 / "all matched files use the correct format" |
| `yarn lint` | exit 0 |
| `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` | exit 0 |

Red proof: the new test expected `packageJsonInfo.packageJsonPath` to be the
root `package.json` and received an options object with only `skipInstall` and
`type`.

PR body: `issues/storybook/storybook-37355-pr-body.md`.
Review map: `issues/storybook/storybook-branches.md`.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 4 — Publish (implemented + verified locally 2026-11-16; publishing is owner-gated).
