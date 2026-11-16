# Storybook #37377 — false TypeScript 7 automigration warning

Status: implemented and verified, waiting on owner to publish. 2026-11-16.
Issue: https://github.com/storybookjs/storybook/issues/37377
Base: `next` at `5aea8b6`. Publishing is an owner gate.

## Why this issue

Maintainer-written `[SB 11 QA]` issue, `sev:S3`, labels
`bug, typescript, automigrations, internal-qa, upgrade:11.0`. Open, zero
comments, zero open PRs and zero human claims at check time (re-checked
2026-11-16 immediately before work).

The issue has an exact repro and a single expected behavior: report a TypeScript 7
problem only when the project resolves TypeScript 7. Small diff, no design decision,
direct user-visible false-positive fix. Precedent: #37376 closed in four days by a
community CLI error-message PR.

## Evidence

The pinned upgrade log prints the side-by-side instruction with
`"@typescript/native": "npm:typescript@^7.0.2"`, so `unusable.version` was `7.0.2`.
The repro's root `package.json` declares `"typescript": "6.0.2"`; its Storybook
package declares `"typescript": "catalog:"`, and the default catalog resolves that
to `6.0.2`. A second named catalog installs `typescript: 7.0.2` elsewhere in the
monorepo.

- `code/lib/cli-storybook/src/automigrate/fixes/typescript-dependency.ts:63` reads
  the docgen TypeScript version through `getDocgenTypeScriptVersion`.
- `code/lib/cli-storybook/src/automigrate/helpers/docgen-typescript.ts:17` called
  `packageManager.getDeclaredVersionSpecifier('typescript')`.
- `code/core/src/common/js-package-manager/JsPackageManager.ts:337` returned
  `getInstalledVersion(name)` first.
- `JsPackageManager.ts:904` picks the first entry from `findInstallations`, which in
  a monorepo can be any workspace's copy.

## Fix

Branch `fix/storybook-37377-ts-declared-version`, commit `36200fa`
`CLI: Use the declared TypeScript version for docgen checks`. Four files, +46/−7.

1. `getDeclaredVersionSpecifier(name, { preferDeclared })` skips the installed-copy
   lookup when requested and resolves the declared range, including pnpm catalogs.
   Default behavior is unchanged for every other caller.
2. The docgen version helper passes `{ preferDeclared: true }`.
3. Two red tests: the automigration stays quiet when the declared version is 6.0.2
   and another installed copy is 7.0.2; the catalog resolver returns 6.0.2 with
   `preferDeclared` even when an installed copy is 7.0.2.

## Gates

| Gate | Result |
|---|---|
| New automigration test before fix | 37 pass / 1 fail, returned `{ version: '7.0.2' }` |
| New catalog test before fix | 31 pass / 1 fail, returned `7.0.2` |
| Both after fix | 70 passed / 2 files |
| Automigrate + js-package-manager suites | 1046 passed / 51 files |
| `yarn fmt:check` | exit 0 |
| `yarn lint` | exit 0 |
| `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` | exit 0 |
| Post-commit targeted test | 38 passed |

`tsc --noEmit -p code/core/tsconfig.json` reports six errors in untouched files
(`csf-factories.test.ts`, `globals.ts`, `renderToCanvas.tsx`). The same command on
`next` with these changes stashed reports the identical six errors, so they are
pre-existing and not from this branch.

PR body: `issues/storybook-37377-pr-body.md`.
Review map: `issues/storybook-branches.md`.
