# Storybook branch review map

2026-11-16. Three independent PR-ready branches in `~/Desktop/storybook`.
All branch directly from `next` at `5aea8b6`; each is exactly one commit ahead.
No file is touched by two branches. Nothing was pushed and no PR was opened.

| Branch | Commit | Issue | Files | Diff |
|---|---|---|---|---|
| `fix/story-sort-error-file` | `5afe1b7` | #37381 | 2 | +24/−6 |
| `fix/storybook-37373-default-viewport` | `30e910d` | #37373 | 3 | +120/−0 |
| `docs/storybook-37382-skills-requirement` | `68a8842` | #37382 | 3 | +11/−1 |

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
message and link the migration guide. Full record: `issues/storybook-37381.md`.
PR body: `issues/storybook-37381-pr-body.md`. Owner commands:
`issues/storybook-37381-pr.md`.

Gates: red 1/75 before source fix; green 75/75 after; automigrate 754/754;
fmt, lint, tsc exit 0.

## 2. `fix/storybook-37373-default-viewport` — #37373

`defaultViewport` was removed in 11 with no automigration or warning.

Fix: new `remove-default-viewport` fix registered in `fixes/index.ts`; removes
the parameter from preview configs and CSF meta/story objects, links the guide,
and reports files it cannot edit safely. Stub test failed 3/3 before the fix;
green 3/3 after. Automigrate 756/756; fmt, lint, tsc exit 0.

PR title: `CLI: Automigrate the removed defaultViewport parameter`
PR body: `issues/storybook-37373-pr-body.md`

## 3. `docs/storybook-37382-skills-requirement` — #37382

Skills automigration is cancelled on Angular projects without
`@storybook/angular-vite`, and the guide did not say so.

Fix: new MIGRATION.md section + TOC entry, and the cancellation warning links
to it. Red: 1/21 test failure before the link; green 21/21 after. Automigrate
753/753; fmt, lint, tsc exit 0.

PR title: `Docs: Document the Angular requirement for skills`
PR body: `issues/storybook-37382-pr-body.md`

## Publishing (owner gate)

No fork exists on `stussysenik`; `origin` still points upstream. Per branch:

```bash
git checkout <branch>
git push -u fork <branch>
gh pr create --repo storybookjs/storybook --base next \
  --head stussysenik:<branch> --title "<title>" \
  --body-file /Users/s3nik/Desktop/open-source/issues/<body-file>
```

The agent made no fork, push, PR, or issue comment.
