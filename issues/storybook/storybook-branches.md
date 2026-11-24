# Storybook branch review map

2026-11-16. Five independent branches in `~/Desktop/storybook`.
All branch directly from `next` at `5aea8b6`; each is exactly one commit ahead.
No file is touched by two branches. PRs #37487 and #37488 are open for branches 1
and 4 (published outside this pass); branches 2, 3 and 5 are local and PR-ready.
No other PR was opened.

| Branch | Commit | Issue | Files | Diff | State |
|---|---|---|---|---|---|
| `fix/story-sort-error-file` | `5afe1b7` | #37381 | 2 | +24/−6 | PR #37487 open |
| `fix/storybook-37373-default-viewport` | `30e910d` | #37373 | 3 | +120/−0 | local |
| `docs/storybook-37382-skills-requirement` | `68a8842` | #37382 | 3 | +11/−1 | local |
| `fix/storybook-37377-ts-declared-version` | `36200fa` | #37377 | 4 | +46/−7 | PR #37488 open |
| `fix/storybook-37355-eslint-plugin-package` | `67eeb1c` | #37355 | 2 | +66/−4 | local |

## Review one branch

```bash
cd ~/Desktop/storybook
git checkout <branch>
git diff next...<branch>
yarn test code/lib/cli-storybook/src/automigrate
yarn fmt:check && yarn lint
./node_modules/.bin/tsc --noEmit -p code/lib/cli-storybook/tsconfig.json
```

## 1. `fix/story-sort-error-file` — #37381

Error names `main.ts` though `parameters.options.storySort` is in the preview.
Cause: the preview problem is thrown from the `kind:['main']` hook, and the
pipeline attributes failures to the executing hook's file.

Fix: keep the early throw for atomicity, name `previewConfigPath` in the
message and link the migration guide. Full record: `issues/storybook/storybook-37381.md`.
PR body: `issues/storybook/storybook-37381-pr-body.md`. Owner commands:
`issues/storybook/storybook-37381-pr.md`.

Gates: red 1/75 before source fix; green 75/75 after; automigrate 754/754;
fmt, lint, tsc exit 0.

## 2. `fix/storybook-37373-default-viewport` — #37373

`defaultViewport` was removed in 11 with no automigration or warning.

Fix: new `remove-default-viewport` fix registered in `fixes/index.ts`; removes
the parameter from preview configs and CSF meta/story objects, links the guide,
and reports files it cannot edit safely. Stub test failed 3/3 before the fix;
green 3/3 after. Automigrate 756/756; fmt, lint, tsc exit 0.

PR title: `CLI: Automigrate the removed defaultViewport parameter`
PR body: `issues/storybook/storybook-37373-pr-body.md`

## 3. `docs/storybook-37382-skills-requirement` — #37382

Skills automigration is cancelled on Angular projects without
`@storybook/angular-vite`, and the guide did not say so.

Fix: new MIGRATION.md section + TOC entry, and the cancellation warning links
to it. Red: 1/21 test failure before the link; green 21/21 after. Automigrate
753/753; fmt, lint, tsc exit 0.

PR title: `Docs: Document the Angular requirement for skills`
PR body: `issues/storybook/storybook-37382-pr-body.md`

## 4. `fix/storybook-37377-ts-declared-version` — #37377

A project declaring TypeScript 6.0.2 was told it had TypeScript 7 because
`getDeclaredVersionSpecifier` returned the first installed copy, which in the repro's
monorepo belonged to another catalog.

Fix: `getDeclaredVersionSpecifier(name, { preferDeclared: true })` resolves the
project's declared range (including pnpm catalogs) instead of an installed copy; the
docgen version helper opts in. Default behavior for other callers is unchanged.
Full record: `issues/storybook/storybook-37377.md`.

Gates: automigration test red `{ version: '7.0.2' }` → green `null`; catalog test red
`7.0.2` → green `6.0.2`; both 70/70 after. Automigrate + js-package-manager 1046/1046;
fmt, lint, CLI tsc exit 0. Core tsc has six pre-existing errors, identical on `next`.

PR title: `CLI: Use the declared TypeScript version for docgen checks`
PR body: `issues/storybook/storybook-37377-pr-body.md`

## 5. `fix/storybook-37355-eslint-plugin-package` — #37355

The `eslintPlugin` automigration found an ESLint config above the current
package but installed `eslint-plugin-storybook` into the current package's
`package.json`. The root config then failed with `ERR_MODULE_NOT_FOUND`.

Fix: resolve the nearest `package.json` to the discovered config file and pass
it as `packageJsonInfo` to `addDependencies`, following the existing idiom at
`util.ts:574`. Falls back to `primaryPackageJson` when none is found. No other
fix or core helper changed. Full record: `issues/storybook/storybook-37355.md`.

Gates: run test red (no `packageJsonInfo` in the call) → green; 4/4 after.
Automigrate + core eslintPlugin 799/799; fmt, lint, CLI tsc exit 0.

PR title: `CLI: Install the ESLint plugin beside its config`
PR body: `issues/storybook/storybook-37355-pr-body.md`

## Publishing (owner gate)

Fork `stussysenik/storybook` and the `fork` remote now exist (added outside this
pass). Branch 1 was pushed to the fork; branches 2, 3 and 5 remain local.
Publishing each remaining branch still needs an explicit owner yes:

```bash
git checkout <branch>
git push -u fork <branch>
gh pr create --repo storybookjs/storybook --base next \
  --head stussysenik:<branch> --title "<title>" \
  --body-file /Users/s3nik/Desktop/open-source/issues/<body-file>
```

PR #37487's Danger check fails only on the `bug` and `qa:skip` labels, which
contributors cannot apply; Danger JS, agentscan, Greptile, get-branch and
get-parameters pass. PR #37488's Danger check likewise fails on labels while
Danger JS, agentscan, get-branch and get-parameters pass and Greptile is pending.
All drafted bodies use the `#### Manual testing` heading the template requires.

This pass made no fork, push, PR, or issue comment. It did not touch PRs #37487
or #37488.

## Publication pass — 2026-11-24

Live re-check: all five issues open; both existing PRs open. Fork branch heads
read back from GitHub matched every recorded commit. #37487 passed all three
contribution-bot stages and was marked verified; only maintainer labels remain.
#37488 has a new Greptile P1 from 2026-11-23 (`docgenSpecifier: ''` bypasses the
installed TypeScript version; fix is `specifier || 'typescript'` plus an empty
string test). No clone exists at `~/Desktop/storybook` and the volume has 880 MiB
free, so that fix is not attempted here.

Published branch 5 as PR #37735 `CLI: Install the ESLint plugin beside its
config` against `next`, using `issues/storybook/storybook-37355-pr-body.md`.
GitHub then rejected every further `CreatePullRequest` call with
`FORBIDDEN — stussysenik does not have the correct permissions`, including a
probe against a nonexistent branch, so branches 2 and 3 stay unpublished. No
reviewer reply or issue comment was posted. Record:
`issues/storybook/storybook-branches.md`.

## Greptile fix pass — 2026-11-24

Branch 5 (`fix/storybook-37355-eslint-plugin-package`) now carries six files,
+134/−42, committed as `181168217f` on top of `67eeb1c`; this supersedes the
2-file +66/−4 row above. Both Greptile findings on PR #37735 were verified
against source and fixed.

- P1 — an `installDirs` collector threads from `RunOptions` through `applyFixes`
  and the runners to the final install sites in `automigrate/index.ts` and
  `upgrade.ts`; `eslint-plugin.run` adds the config package dir only when it is
  not the primary operation dir, and final installs use the package-manager
  factory's `cwd` argument. Installs are skipped under `--skip-install` / `--dry-run`.
- P2 — the test uses `runFix` + memfs with full typed options; the `empathic/find`
  `up` mock is required because that module is externalized.

RED `expected [] to include '/root'` before the source fix; GREEN 4/1 after.
Fresh gates on the exact tree: 8 focused tests, 785 automigrate + upgrade tests,
`tsc --noEmit`, `oxfmt --check`, `oxlint --quiet` all exit 0. Local commit
`181168217f` only — fork push and the owner-posted bot reply need a fresh owner
yes. Full record: `issues/storybook/storybook-37355.md`.

## Greptile P1 on PR #37488 — 2026-11-24

Branch 4 (`fix/storybook-37377-ts-declared-version`) was at fork tip `1cb1dd5`
with no local branch; it was recreated from the remote tracking ref. Greptile's
P1 (2026-11-23) was verified at source: `docgen-typescript.ts:16` used
`specifier ?? 'typescript'`, so `docgenSpecifier: ''` reached
`readTypeScriptPackageForDocgen`, could not resolve `''/package.json`, and fell
back to the declared range instead of the installed TypeScript.

- Fix: `specifier || 'typescript'` — one line in
  `code/lib/cli-storybook/src/automigrate/helpers/docgen-typescript.ts`.
- RED test in `fixes/typescript-dependency.test.ts`: an empty `docgenSpecifier`
  with declared `>=6` and installed TypeScript 7.0.2 must notify at version
  `7.0.2`; the mock throws for any specifier other than `typescript`, modelling
  the real resolver. RED `expected null to deeply equal { version: '7.0.2' }`.
- GREEN 40/40 in that file; fresh gates on the exact tree: 39 files / 787 tests
  across automigrate + `upgrade.test.ts`, `tsc --noEmit`, `oxfmt --check`,
  `oxlint --quiet` all exit 0. Diff 2 files, +26/−1.
- Local commit `603553fd63` (`CLI: Treat an empty docgen specifier as default`),
  authored as `stussysenik`. Fork push and the owner-posted bot reply need a
  fresh owner yes.
