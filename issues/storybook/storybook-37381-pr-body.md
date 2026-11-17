Closes #37381

## What I did

Fixes `storybook upgrade` blaming `.storybook/main.ts` for a `parameters.options.storySort`
problem in `.storybook/preview.tsx`. The failure was thrown from the main hook, so the
pipeline attributed it to main. The error now names the preview file and links MIGRATION.md.
The early throw stays in main so both configs remain untouched on failure.

Regression tests cover computed keys and main-config cases. 75 targeted pass, 754 automigrate
pass, fmt, lint and CLI tsc exit 0.

AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.

## Checklist for Contributors

### Testing

<!-- Please check (put an "x" inside the "[ ]") the applicable items below to communicate how to test your changes -->

#### The changes in this PR are covered in the following automated tests:

- [ ] stories
- [x] unit tests
- [ ] integration tests
- [ ] end-to-end tests

#### Manual testing

1. In a project with `options.storySort` beside a computed key, run `upgrade --yes`
   with this build.
2. Before: `.../main.ts: Cannot automigrate storySort ...`. After: the error names
   `.storybook/preview.tsx` and links MIGRATION.md; neither config changed.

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
