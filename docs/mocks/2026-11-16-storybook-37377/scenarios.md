# Scenarios — Storybook issue #37377

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Declared version lookup reads the installed copy

**Setup:** The reproduction has a root `package.json` declaring `typescript`
`6.0.2`, a Storybook package declaring `typescript: "catalog:"`, and a second
named catalog installing `typescript` `7.0.2` elsewhere in the monorepo.

**Steps**

1. `code/lib/cli-storybook/src/automigrate/helpers/docgen-typescript.ts:17`
   calls `packageManager.getDeclaredVersionSpecifier('typescript')`.
2. `code/core/src/common/js-package-manager/JsPackageManager.ts:337` returns
   `getInstalledVersion(name)` before reading the declared range.
3. `JsPackageManager.ts:904` picks the first entry from `findInstallations`.
4. In a monorepo, that entry can be any workspace's copy — here `7.0.2`.

**Before:** The lookup returns `7.0.2` from the named catalog. The declared
`catalog:` range is never resolved.

**After:** The docgen helper passes `{ preferDeclared: true }`. The lookup skips
the installed-copy path and resolves the declared range through the default
catalog to `6.0.2`.

**Evidence:** `docgen-typescript.ts:17`, `JsPackageManager.ts:337`,
`JsPackageManager.ts:904`.

## S2 — Pinned upgrade log for a project declaring `6.0.2`

**Setup:** A pinned upgrade prints the side-by-side instruction next to a root
that declares `typescript` `6.0.2`.

**Steps**

1. `typescript-dependency.ts:63` calls `getDocgenTypeScriptVersion`.
2. The helper returns the looked-up version — `7.0.2` before the fix.
3. The pinned log pairs `"@typescript/native": "npm:typescript@^7.0.2"` with the
   declared `6.0.2`, so `unusable.version` is set to `7.0.2`.
4. The automigration emits the TypeScript 7 warning.

**Before:** `unusable.version` is `7.0.2`. The TypeScript 7 warning is printed
for a project that declares `6.0.2`.

**After:** The docgen check reads `6.0.2` from the declared catalog range.
`unusable.version` is `6.0.2`; the warning is absent.

**Evidence:** New automigration test, 37 pass/1 fail before the fix with value
`{ version: '7.0.2' }`, 70 pass after. Red first, then green.

## S3 — Second named catalog in the monorepo

**Setup:** The default catalog resolves `typescript` to `6.0.2`. A separate
named catalog installs `typescript` `7.0.2` in another workspace.

**Steps**

1. `findInstallations` walks the monorepo workspaces.
2. `JsPackageManager.ts:904` returns the first entry.
3. Before the fix, that entry is the named catalog's `7.0.2`.
4. The docgen check compares against `7.0.2` and warns.

**Before:** The named catalog copy wins; false TypeScript 7 warning.

**After:** `preferDeclared` resolves the Storybook package's `catalog:` through
the default catalog to `6.0.2`. The named catalog copy is not consulted.

**Evidence:** New catalog test, 31 pass/1 fail before the fix with value
`'7.0.2'`, 70 pass after.

## S4 — Other callers keep the original lookup

**Setup:** Only the docgen helper opts in. All other callers of
`getDeclaredVersionSpecifier` omit the new flag.

**Steps**

1. `getDeclaredVersionSpecifier(name)` runs without `preferDeclared`.
2. `JsPackageManager.ts:337` still returns `getInstalledVersion(name)` first.
3. `JsPackageManager.ts:904` still picks the first `findInstallations` entry.
4. Post-commit targeted suite runs on the pushed tree.

**Before:** Installed-copy lookup.

**After:** Installed-copy lookup — unchanged. The flag is opt-in; no other
caller is modified. On the exact pushed tree, reverting only the two source
files yields 2 failures (expected `{ version: '7.0.2' }` to be `null`; expected
`'7.0.2'` to be `'6.0.2'`); restoring gives 70/70.

**Evidence:** Targeted 38 pass post-commit; 2 fail on source revert, 70/70
restored; 1046 pass across `automigrate` + `js-package-manager` / 51 files.

## Boundaries

- Scope is the docgen TypeScript check and its automigration warning. Other
  `getDeclaredVersionSpecifier` callers keep installed-copy behavior.
- Core `tsc --noEmit` reports 16 errors, all in untouched files. The invariant
  is that none touch the changed files.
- Check status: Danger JS, agentscan and Greptile pending; get-branch and
  get-parameters pass; CircleCI skips fork PRs; CLA Assistant was gating
  earlier.
- No live upgrade run on a matching monorepo is recorded. Evidence is the two red
  unit tests.
