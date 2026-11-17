# Storybook #37377 → PR #37488 — false TypeScript 7 automigration warning

Status: PR #37488 open on `next`, waiting on review. 2026-11-16.
Issue: https://github.com/storybookjs/storybook/issues/37377
PR: https://github.com/storybookjs/storybook/pull/37488
Base: `next` at `5aea8b6`. Head: `stussysenik:fix/storybook-37377-ts-declared-version`.
Maintainer edits enabled, `Closes #37377`, AI tool disclosed, issue
cross-reference confirmed.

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

Re-verified 2026-11-16 on the exact tree pushed: red proof by reverting only the
two source files to `next` while keeping the new tests — 2 failed
(`expected { version: '7.0.2' } to be null`, `expected '7.0.2' to be '6.0.2'`);
restored → 70/70 green; fmt/lint/CLI tsc exit 0; automigrate +
js-package-manager 1046/1046.

`tsc --noEmit -p code/core/tsconfig.json` reports 16 errors, all in untouched
files (`.storybook/preview.tsx`, `addons/docs`, `csf-factories.test.ts`, …).
None reference `JsPackageManager.ts`, `docgen-typescript.ts` or any
`js-package-manager` file, so this branch adds no new core type error. The
earlier record's "six errors" was a narrower earlier invocation; the count
varies with tsconfig state, the invariant is that none touch the changed files.

## Live PR status

Fork `stussysenik/storybook` already existed; pushed the branch and opened PR
#37488 against `next` with `Closes #37377`. Corrected the drafted body's tool
disclosure to name the actual assistant. Cross-reference confirmed on issue
#37377. Checks at creation: Danger JS, agentscan, Greptile pending;
get-branch and get-parameters pass; CircleCI skips fork PRs.

PR body: `issues/storybook/storybook-37377-pr-body.md`, polished to the Storybook template
in `docs/storybook-pr-conventions.md`.

## P1 remediation plan (2026-11-16)

```mermaid
flowchart TD
    A[Greptile P1: root overrides app] --> B[Red test: nearest declaration wins]
    C[Greptile P1: range hides installed 7] --> D[Red test: installed version wins]
    B --> E[Fix: nearest-first declaration lookup]
    D --> F[Fix: read installed TS before declared fallback]
    E --> G[Green targeted + full suites]
    F --> G
    G --> H[Commit and push for fresh Greptile review]
```

Gates: both new tests fail before the fix, then pass; all previous targeted and
broad suites stay green. Owner note: push to the fork branch is needed for a new
Greptile review.

Outcome 2026-11-16: both P1s reproduced red (2 fail / 70 pass), then green after
the fix. `a4102a2 CLI: Use app TypeScript before root declarations` on
`fix/storybook-37377-ts-declared-version`, pushed to fork. Targeted 72/72, broad
1048/1048, fmt/lint/CLI tsc exit 0; core tsc still has the same 16 pre-existing
errors in untouched files. PR body updated to say both findings are addressed.
Greptile retrigger accepted with HTTP 200, review still pending at check time.
Review map: `issues/storybook/storybook-branches.md`.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #37488 open on next; waiting on valentinpalkovic/ndelangen; labels ask pending).
