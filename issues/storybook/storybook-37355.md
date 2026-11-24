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

## Review round — 2026-11-24 (Greptile on `67eeb1c`)

PR body rewritten to owner's `## What & why` BEFORE/FIX/AFTER bullets with
RED/GREEN/gates bullets under `## Evidence`; live body patched by REST and read
back (`gh pr view 37735 --json body`). Storybook template sections kept.

- P1 `code/lib/cli-storybook/src/automigrate/fixes/eslint-plugin.ts:62` — sound.
  `run` declares the plugin in the config's `package.json` with `skipInstall: true`;
  the only install is `automigrate/index.ts:84-85` calling
  `packageManager.installDependencies()` on the original manager.
  `NPMProxy.runInstall` (`NPMProxy.ts:211-246`) switches cwd to an ancestor only
  when `packageJsonPaths[0]` matches a declared workspace pattern, so a nested
  non-workspace package never installs `<root>/package.json` and the root config
  still cannot import the plugin
- P2 `code/lib/cli-storybook/src/automigrate/fixes/eslint-plugin.test.ts:118` —
  sound. The new test calls `eslintPlugin.run!` directly with `files: {} as any`,
  omits `mainConfigPath`, and leaves a real `mkdtempSync` directory behind.
  Repo convention is `runFix` plus `memfs` (`fix-test-utils.ts:30-42`,
  `story-sort-to-main.test.ts:8-32`)
- Fix drafted, not applied: add `deferredInstalls?: string[]` to `RunOptions`,
  pass the collector through `applyFixes`, install each collected dir after the
  batched install with `JsPackageManagerFactory.getPackageManager({ cwd, configDir })`,
  skip it under `--skip-install`, and have `eslint-plugin.run` push
  `dirname(configPackageJsonPath)` only when it differs from
  `primaryPackageJson.operationDir`. Rewrite the test with `runFix` + `vol.fromJSON`,
  full typed options, and a non-workspace case asserting the collector contains
  the config package dir
- Replies drafted for owner, none posted (`tasks/lessons.md:44`: agent drafts,
  owner posts for bot reviews in this target)
- Blocker: no `~/Desktop/storybook` clone and 920 MiB free, so RED→GREEN and the
  gate suite cannot run; fork branch stays at `67eeb1c`, no push and no green claim

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 4 — Publish (implemented + verified locally 2026-11-16; publishing is owner-gated). Step 5 — Review re-opened 2026-11-24 by Greptile on the published head.

## Review fix — 2026-11-24 (Greptile P1/P2 applied)

Supersedes the "Fix drafted, not applied" and "Blocker" bullets in the Review round section above: the clone now exists at `~/Desktop/storybook` and RED→GREEN ran.

Both Greptile findings were re-verified against source at `67eeb1c` and fixed.

- P1 — `installDirs?: string[]` added to `RunOptions` / `CommandFixRunOptions` in `automigrate/types.ts`, threaded through `applyFixes` → runner → `runFixes` → the final install sites in `automigrate/index.ts` (`doAutomigrate`) and `upgrade.ts`. `eslint-plugin.run` pushes `dirname(configPackageJsonPath)` only when it differs from `packageManager.primaryPackageJson.operationDir`. Final installs use `JsPackageManagerFactory.getPackageManager({ force: type }, dir)` (the factory's second argument is `cwd`), deduplicated with a `Set`, guarded by `!skipInstall` in `doAutomigrate` and `!dryRun && !skipInstall` in `upgrade.ts`. `multi-project.ts` carries the collector per project into `AutomigrationResult.installDirs`.
- P2 — test rewritten with `runFix` + `vol.fromJSON` (memfs), complete typed options including `mainConfigPath`, no real `mkdtempSync` directory. `empathic/find.up` is mocked directly because the module is externalized, so a `node:fs` spy cannot reach it. A non-workspace case asserts the collector contains the config package dir.

RED before the source fix: `expected [] to include '/root'` while `addDependencies` wrote `/root/package.json` (exit 1). GREEN after: 4 tests / 1 file.

Fresh gates on the exact tree, re-run 2026-11-24: focused 2 files / 8 tests; automigrate + upgrade 39 files / 785 tests; `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` exit 0; `oxfmt --check` clean on 6 files; `oxlint --quiet --config .oxlintrc.json` exit 0 (`code/.oxlintrc.json` needs `eslint-plugin-storybook`, absent from the sparse install). Diff: 6 files, +134/−42.

Fork head stays `67eeb1c` with six files uncommitted locally. Fork push and the owner-posted bot reply need a fresh owner yes.
