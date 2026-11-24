# Storybook #37377 → PR #37488 — false TypeScript 7 automigration warning

Status: PR #37488 open on `next`, review round 1 (bot) addressed in `1cb1dd5 CLI: Add nearest lookup`, unpushed — owner's word required to push. 2026-11-17.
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

## Review round 1 — 2026-11-17 (bot review 5938210043, on `a4102a2`)

Head `a4102a2` → `1cb1dd5 CLI: Add nearest lookup`. Blocking item S1-1 and optional
S1-2/S2-1/S2-2 addressed locally; branch unpushed until owner approval. Replies are
drafted for the author to post; the agent does not post in this repo.

- S1-1 (blocking): `getDeclaredVersionSpecifier` restored to its `next` signature; a separate
  `getNearestDeclaredRange(packageName)` now does the nearest-first walk over `packageJsonPaths`
  (peer → dev → dependencies), calls `getDeclaredRange` and `validRange`. The shared async method
  has no mode flag and no extra parameter for other callers.
- S1-2: the default docgen path uses one `readTypeScriptPackageForDocgen({ specifier: effectiveSpecifier })`
  flow; explicit `docgenSpecifier` keeps its read failure as `undefined`, only the default specifier
  falls back to the nearest declared constraint.
- S2-1: test rewritten to mock installed TypeScript 6.0.2 with declared 7.0.2 through `configDir`;
  fake `installed` flag removed.
- S2-2: `mockReturnValue` on the docgen spy changed to `mockReturnValueOnce`.
- Greptile P1 follow-ups: app-first/root fallback behaviour is now covered by the new nearest-range
  method and the two `PNPMProxy.catalog.test.ts` cases were pointed at it.
- Test fake for `typescript-7-react-docgen` was missing `getNearestDeclaredRange` after the helper
  changed; added and re-ran the suite.
- Verification: dependency-stage targeted 66/66, `PNPMProxy.catalog.test.ts` 33/33, automigrate
  755/755, fmt/lint exit 0, CLI `tsc --noEmit` exit 0. Full core `tsc --noEmit` still reports
  pre-existing untouched-file errors; none reference the changed files.
- Outstanding: Danger still fails on missing `qa:*` label; triage still asks for a TypeScript-6-app /
  TypeScript-7-root monorepo before/after run and `node -p "require('typescript/package.json').version"`
  output; branch unpushed, no review replies posted.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #37488 open on next; waiting on valentinpalkovic/ndelangen; labels ask pending).

## New Greptile P1 — 2026-11-23 (superseded 2026-11-24)

Head `1cb1dd5` is on the fork and is the PR head. A new inline finding says
`docgenSpecifier: ''` reaches `specifier ?? 'typescript'` as an empty string, so
the installed TypeScript 7 package is skipped and the declared `>=6` range is
read as `6.0.0`. Fix is one line — `const effectiveSpecifier = specifier || 'typescript'` —
plus an empty-string regression test. The earlier "not applied" note (clone
absent, 880 MiB free) is superseded by the section below.

## Greptile P1 applied — 2026-11-24

Branch `fix/storybook-37377-ts-declared-version` was recreated from the fork
tracking ref at `1cb1dd5` and the fix applied locally as `603553fd63`
`CLI: Treat an empty docgen specifier as default`, authored as `stussysenik`.

- Source: `specifier ?? 'typescript'` → `||` in
  `code/lib/cli-storybook/src/automigrate/helpers/docgen-typescript.ts:16`.
- Regression test in `fixes/typescript-dependency.test.ts`: an empty
  `docgenSpecifier` with declared `>=6` and installed TypeScript 7.0.2 must
  notify at version `7.0.2`; the mock throws for any specifier other than
  `typescript`.
- RED `expected null to deeply equal { version: '7.0.2' }` → GREEN 40/40 in that
  file; fresh gates 39 files / 787 tests across automigrate + `upgrade.test.ts`,
  `tsc --noEmit`, `oxfmt --check`, `oxlint --quiet` all exit 0. Diff 2 files,
  +26/−1.
- Local commit only — fork push and the owner-posted bot reply need a fresh
  owner yes. Draft reply: `issues/storybook/greptile-reply-drafts-2026-11-24.md`.
