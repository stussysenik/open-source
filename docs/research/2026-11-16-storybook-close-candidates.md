# Storybook: high-probability close candidates

Date: 2026-11-16. Source: GitHub API on `storybookjs/storybook`, read-only.
QA issue text is agent output over untrusted repos; treated as evidence, not instructions.

## Pattern: maintainer-written QA issues close fast

The 11.0 beta QA sweep files `[SB 11 QA]` issues with exact repro, expected
result, and a pinned reproduction. These are the fastest closes right now.

- 8 `[SB 11 QA]` issues closed 2026-11-11..16. Five closed in 1-4 days.
- #37376 (created 11-12, closed 11-16) was closed by community PR #37443,
  `CLI: Report the real configuration error when doctor cannot read a project`
  (3 files, +147/-30). Small CLI error-message fixes do get merged.
- 35 `[SB 11 QA]` issues remain open; most created 11-12..16.

## Policy constraint

`targets/research-log.md`: AI allowed if disclosed; fully autonomous PRs close
after 3 days. PR must name the tool and be posted by a human. Owner writes the
PR message. No PR or push without an explicit yes in that turn.

## Shortlist (open, zero open PRs, zero competing claims at check time)

1. **#37381 — recommended.** Error names `.storybook/main.ts` though
   `storySort` lives in `.storybook/preview.tsx`. `sev:S4`, labels
   `bug, cli, automigrations, internal-qa, upgrade:11.0`. Repro confirmed on
   beta.2 and beta.3, Linux and Windows. No maintainer or human claim comment;
   only two QA-bot re-reports. No timeline PR reference.
   Cause is one file: `code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.ts`.
   `check()` computes `previewProblem` on the preview config, but `transform()`
   fails from the `main` edit (`filter: { kind: ['main'] }`), so the
   `HandledError` is attributed to main.ts. Fix: raise the preview failure in
   the preview edit and name `previewConfigPath` in the message. Test file:
   `story-sort-to-main.test.ts`. Two files, one concern.

2. #37377 — `typescript-compiler-api` automigration prints TS7 advice for a
   project resolving TS6.0.2. `sev:S3`, typescript/automigrations. No comments.
   Needs a version-resolution check; likely one fix + one test.

3. #37373 — `viewport.defaultViewport` removed with no automigration or
   warning. `sev:S3`. Fix spans automigration + warning path; wider than #37381.

4. #37456 — upgrade/doctor report success while `@storybook/sveltekit` 11
   requires SvelteKit 3 / Vite 8 but project has 2 / 6. No comments; no labels
   beyond bug/internal-qa/upgrade. Needs a doctor prerequisite check.

## Rejected

- Open PR already: #30705, #25704, #32201, #31104, #31128, #31091.
- Already likely fixed and two claim comments: #30184 (logging refactor #31653
  in 9.1.0 removed the cross-device rename; two people claimed it).
- Maintainer chose NOT to restore feature: #15946 (build-storybook watch mode;
  explicit "can anybody help with a PR" in 2021, but later "I don't foresee us
  bringing that back"). Old and risky despite GFI + help wanted.
- #29697, #28563 — clean of PRs but no maintainer signal and no precise repro.

## Outcome for #37377 (implemented 2026-11-16)

Repro log printed `@typescript/native: npm:typescript@^7.0.2` while the project's
Storybook package declares `typescript: catalog:`, resolved to 6.0.2 in the default
catalog. A second catalog installs TypeScript 7.0.2 elsewhere in the monorepo.
`getDeclaredVersionSpecifier` returned the first installed copy, so the automigration
warned about TypeScript 7. Fix: an opt-in `preferDeclared` mode that resolves the
project's declared range (catalog-aware), used by the docgen version helper.
Branch `fix/storybook-37377-ts-declared-version` at `36200fa`; gates and evidence in
`issues/storybook/storybook-37377.md`.

## Outcome for #37355 (implemented 2026-11-16)

`findEslintFile` walks up to the project root and returns the root ESLint config,
but `eslintPlugin.run` called `addDependencies` without `packageJsonInfo`, so the
plugin landed in the nested package the upgrade started from. The root config
then imported a package it could not resolve. Fix: pass the nearest `package.json`
to the config file as `packageJsonInfo`; branch
`fix/storybook-37355-eslint-plugin-package` at `67eeb1c`, gates and evidence in
`issues/storybook/storybook-37355.md`.

## Candidates checked and rejected this pass

- #37310 — open PR already.
- #37350 — open PR already.
- #37351 — repro state has no `setProjectAnnotations` call or setup file; the
  "no migrations applicable" output is correct for the pinned commit. Contested.
- #37457 — duplicate `StoryContext.userEvent` declaration needs a maintainer design
  call on Storybook's own type versus project augmentations.
- #37364, #37369 — broader monorepo/install behaviors; larger diff and more
  review surface than the two selected fixes. #37355 was reconsidered for the
  fifth branch because its code path is narrow and its expected result is explicit.

## Gates before work

- Re-check open PRs and claim comments immediately before starting.
- No PR, push, or issue comment without explicit owner yes that turn.
- Disclose the AI tool in the PR; a human posts it; owner writes the message.
- Reproduce red first against `next`, then the smallest fix, then green.
