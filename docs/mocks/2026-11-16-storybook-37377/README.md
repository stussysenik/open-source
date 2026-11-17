# Storybook issue #37377 — false TypeScript 7 warning

Treatment date: 2026-11-16 · Status: fix local, Storybook PR #37488 open on `next`, review pending
Canonical record: `issues/storybook/storybook-37377.md` · Issue: https://github.com/storybookjs/storybook/issues/37377

## Problem

The pinned upgrade log prints a side-by-side instruction containing
`"@typescript/native": "npm:typescript@^7.0.2"`, so `unusable.version` becomes
`7.0.2`. The reproduction declares `typescript` `6.0.2` in its root
`package.json`. Its Storybook package declares `typescript: "catalog:"` and the
default catalog resolves to `6.0.2`. A second named catalog installs
`typescript` `7.0.2` elsewhere in the monorepo. The upgrade emits a TypeScript 7
warning for a project that declares `6.0.2`.

## Root cause

`code/lib/cli-storybook/src/automigrate/fixes/typescript-dependency.ts:63` reads
the docgen TypeScript version through `getDocgenTypeScriptVersion`.
`code/lib/cli-storybook/src/automigrate/helpers/docgen-typescript.ts:17` calls
`packageManager.getDeclaredVersionSpecifier('typescript')`.
`code/core/src/common/js-package-manager/JsPackageManager.ts:337` returns
`getInstalledVersion(name)` first; `:904` picks the first entry from
`findInstallations`. In a monorepo that first entry can be any workspace's copy
— here the named catalog's `7.0.2`. The declared range is never read.

## Solution

Branch `fix/storybook-37377-ts-declared-version`, commit `36200fa` `CLI: Use the
declared TypeScript version for docgen checks`, based on `next` at `5aea8b6`.
Four files, +46/−7. Storybook PR #37488 is open on `next`, maintainer edits on,
`Closes #37377`, AI tool disclosed.

- `JsPackageManager.ts` — `getDeclaredVersionSpecifier(name, { preferDeclared })`
  skips the installed-copy lookup when requested and resolves the declared
  range, including pnpm catalogs. Default behavior unchanged for other callers.
- `docgen-typescript.ts` — passes `{ preferDeclared: true }`.
- Two red tests — automigration and catalog resolution.

## Scenarios

| # | Scenario | Before | After | Evidence |
|---|---|---|---|---|
| S1 | Declared version lookup | `getInstalledVersion` first copy wins — `7.0.2` | `preferDeclared` resolves `catalog:` to `6.0.2` | `JsPackageManager.ts:337`, `:904`, `docgen-typescript.ts:17` |
| S2 | Pinned upgrade log for a `6.0.2` project | `unusable.version` `7.0.2`; warning printed | Docgen check reads `6.0.2`; warning absent | `typescript-dependency.ts:63`; automigration test |
| S3 | Second named catalog in the monorepo | First installed copy is the named catalog's `7.0.2` | Default catalog's `6.0.2` used | Catalog test, 31 pass/1 fail → 70 pass |
| S4 | Other callers of `getDeclaredVersionSpecifier` | Installed-copy lookup | Installed-copy lookup — unchanged | Targeted 38 pass; opt-in flag only |

Full step-by-step: `scenarios.md`. Interactive replay: `mock.html`.

## Verification

- Red first: new automigration test 37 pass/1 fail (returned `{ version: '7.0.2' }`); new catalog test 31 pass/1 fail (returned `'7.0.2'`).
- Both targeted runs after fix: 70 pass; post-commit targeted 38 pass.
- `automigrate` + `js-package-manager` — 1046 pass / 51 files.
- `yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
- Re-verified on the exact pushed tree by reverting only the two source files: 2 failed (expected `{ version: '7.0.2' }` to be `null`; expected `'7.0.2'` to be `'6.0.2'`); restored 70/70.

## Named gaps

- Core `tsc --noEmit` reports 16 errors, all in untouched files. Invariant: none touch the changed files.
- Check status: Danger JS, agentscan and Greptile pending; get-branch and get-parameters pass; CircleCI skips fork PRs; CLA Assistant was gating earlier.
- No live upgrade run on a matching monorepo is recorded. Evidence is the two red tests.

## Folder

- `README.md` — problem, cause, solution, verification, gaps
- `scenarios.md` — four full scenarios with before/after results
- `mock.html` — zero-setup browser replay of the four scenarios
- `shot.png` — browser capture of the mock, rendered 2026-11-16

## Links

- Canonical record: `issues/storybook/storybook-37377.md`
- PR body: `issues/storybook/storybook-37377-pr-body.md`
- Process and gates: `docs/process.md`
- Review protocol: `docs/process.md` (R1/R2/R3)
