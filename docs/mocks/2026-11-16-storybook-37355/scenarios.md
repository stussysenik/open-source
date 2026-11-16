# Scenarios — Storybook issue #37355

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Config discovery walks up to the root

**Setup:** The upgrade runs from `<root>/storybook` with `--config-dir .` in the
Gutenberg monorepo.

**Steps**

1. `code/core/src/cli/eslintPlugin.ts:33` calls `findEslintFile`.
2. `find.up(..., { cwd: instanceDir, last: getProjectRoot() })` walks up from
   the instance directory.
3. The discovered file is `<root>/eslint.config.mjs`.
4. `configureEslintPlugin` will prepend the bare import into that file.

**Before:** `<root>/eslint.config.mjs` discovered.

**After:** `<root>/eslint.config.mjs` discovered. Discovery is not touched by
the fix.

**Evidence:** `eslintPlugin.ts:33`.

## S2 — The dependency lands in the wrong package

**Setup:** The discovered config is at `<root>/eslint.config.mjs`. The primary
`package.json` is `<root>/storybook/package.json`.

**Steps**

1. `code/lib/cli-storybook/src/automigrate/fixes/eslint-plugin.ts:51` calls
   `addDependencies`.
2. Before the fix, no `packageJsonInfo` argument is passed.
3. `addDependencies` writes into `packageManager.primaryPackageJson`.
4. After the fix, `find.up('package.json', { cwd: dirname(eslintConfigFile) })`
   resolves `<root>/package.json` and passes it as `packageJsonInfo`.

**Before:** `eslint-plugin-storybook` is added to
`<root>/storybook/package.json`. The options seen by the test contain only
`skipInstall` and `type`.

**After:** The plugin is added to `<root>/package.json`, beside the config. The
idiom is the one already used at
`code/lib/cli-storybook/src/util.ts:574`.

**Evidence:** New run test, 3 pass/1 fail before the fix with
`packageJsonInfo.packageJsonPath` mismatched; 4 pass after.

## S3 — The root config fails to resolve the bare import

**Setup:** `configureEslintPlugin` prepends
`import storybook from 'eslint-plugin-storybook'` into `<root>/eslint.config.mjs`.
Node resolves bare imports from the importing file.

**Steps**

1. ESLint loads `<root>/eslint.config.mjs`.
2. Node looks for `eslint-plugin-storybook` from `<root>/`, not
   `<root>/storybook/`.
3. Before the fix, the package exists only under
   `<root>/storybook/node_modules`.
4. After the fix, it exists under `<root>/node_modules`.

**Before:** `ERR_MODULE_NOT_FOUND` from the root config.

**After:** The bare import resolves; the config loads.

**Evidence:** New run test on the dependency target. `configureEslintPlugin` is
unchanged.

## S4 — Fallback when no `package.json` is near the config

**Setup:** A config file with no `package.json` between it and the project root.

**Steps**

1. `find.up('package.json', { cwd: dirname(eslintConfigFile) })` returns null.
2. The fix falls back to `packageManager.primaryPackageJson`.
3. The full automigrate and core `eslintPlugin` suites run.
4. Format, lint and typecheck run.

**Before:** Dependency written to the primary package.

**After:** Dependency written to the primary package — unchanged.

**Evidence:** 799 pass / 39 files. `yarn fmt:write` + `yarn fmt:check`,
`yarn lint`, and `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` exit 0.

## Boundaries

- Scope is the package chosen by `addDependencies` for the discovered config.
  `configureEslintPlugin`, `findEslintFile` and other fixes are unmodified.
- Publishing is an owner gate. No fork, push or PR. Owner writes the PR message.
- No live Gutenberg upgrade run. Evidence is the new run test.
- The fallback to `primaryPackageJson` remains for a config with no
  `package.json` above it; that path is unchanged by the fix.
