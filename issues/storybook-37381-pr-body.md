Closes #37381
Issue: https://github.com/storybookjs/storybook/issues/37381

## What I did

The `story-sort-to-main` failure was thrown from the main hook, so the pipeline blamed
`.storybook/main.ts` for a preview-config problem. The error now names the preview file
and links MIGRATION.md. The early throw stays in main so both configs remain untouched
on failure.

AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.

## Evidence

`yarn test code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.test.ts` — 75 pass.
`yarn test code/lib/cli-storybook/src/automigrate` — 754 pass / 38 files.
`yarn fmt:check`, `yarn lint`, CLI tsc — exit 0.

## Checklist for Contributors

### Testing

<!-- Please check (put an "x" inside the "[ ]") the applicable items below to communicate how to test your changes -->

#### The changes in this PR are covered in the following automated tests:

- [ ] stories
- [x] unit tests
- [ ] integration tests
- [ ] end-to-end tests

#### Manual testing

> [!CAUTION]
> This section is mandatory for all contributions. If you believe no manual test is necessary, please state so explicitly. Thanks!

1. In a project with `options.storySort` beside a computed key, run `upgrade --yes`
   with this build.
2. The error names `.storybook/preview.tsx`, links MIGRATION.md, and neither config
   changed.

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update
      [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

Not applicable — MIGRATION.md already documents the replacement; the error links to it.

## Checklist for Maintainers

- [ ] When this PR is ready for testing, add a `ci:focus`, `ci:normal`, or `ci:daily` GitHub label. `ci:focus` runs the typecheck, unit tests, and lint for the changed files, Chromatic on the internal Storybook, the end-to-end jobs whose paths changed, and one sandbox in full for each changed framework, renderer, builder, or library (default `react-vite/default-ts`), plus Chromatic on the other sandboxes that load it, or on every sandbox when a core or addon template story changes. `ci:normal` and `ci:daily` run the sandbox sets in `code/lib/cli-storybook/src/sandbox-templates.ts`. Add `ci:windows` to also run the Windows jobs, or on its own to iterate on Windows failures; it does not report `circleci-completion`, so a PR cannot merge on it alone.
- [ ] Declare whether manual QA will be needed for this PR during the next release, through `qa:needed` or `qa:skip`
- [ ] Make sure this PR contains **one** of the labels below:
   <details>
      <summary>Available labels</summary>

   - `bug`: Internal changes that fixes incorrect behavior.
   - `maintenance`: User-facing maintenance tasks.
   - `dependencies`: Upgrading (sometimes downgrading) dependencies.
   - `build`: Internal-facing build tooling & test updates. Will not show up in release changelog.
   - `cleanup`: Minor cleanup style change. Will not show up in release changelog.
   - `documentation`: Documentation **only** changes. Will not show up in release changelog.
   - `feature request`: Introducing a new feature.
   - `BREAKING CHANGE`: Changes that break compatibility in some way with current major version.
   - `other`: Changes that don't fit in the above categories.

   </details>
