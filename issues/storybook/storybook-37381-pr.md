# PR draft — Storybook #37381

Status: PUBLISHED 2026-11-16 as PR
https://github.com/storybookjs/storybook/pull/37487. Issue:
https://github.com/storybookjs/storybook/issues/37381. Fork created, branch
pushed, PR open on `next`, maintainer edits enabled, issue cross-reference
confirmed. Manual test steps in the body are intentionally unchecked.

## Local state

```text
clone:   ~/Desktop/storybook
branch:  fix/story-sort-error-file
base:    next
head:    5afe1b7 CLI: Name the preview file in storySort migration error
files:   2 changed, +24/-6
```

Local remote `origin` still points at `storybookjs/storybook` (upstream).
Status update 2026-11-16: fork `stussysenik/storybook` and the `fork` remote now
exist, and this branch was published as PR #37487. The commands below are kept as
the record of that flow; the PR is already open.

## Title

`CLI: Name the preview file in storySort migration error`

## Body draft

```markdown
Closes #37381

## What I did

The `story-sort-to-main` automigration fails from the main-config hook when the
preview config cannot give up `parameters.options.storySort`. The pipeline
attributes a failure to the hook's file, so users saw
`.storybook/main.ts: Cannot automigrate storySort ...` even though the
problem and the setting were in `.storybook/preview.tsx`.

The error now names the preview config path and links the migration guide.
The early failure stays in the main hook on purpose: the pipeline writes files
one at a time, so moving the throw to the preview hook would leave main with
`storySorts` while preview still holds `storySort`. Both files stay untouched
on failure, as before.

AI assistance: Claude (via OpenCode) wrote the fix and regression test; a human
reviewed the diff and gates.

## Checklist for Contributors

### Testing

- [x] unit tests

`yarn test code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.test.ts` — 75 passed.
`yarn test code/lib/cli-storybook/src/automigrate` — 754 passed / 38 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

### Manual testing

1. In a project whose preview config has `options.storySort` next to a computed key,
   run the upgrade with this PR's CLI build.
2. Confirm the refusal names `.storybook/preview.tsx`, not `.storybook/main.ts`.
3. Confirm the message ends with the `MIGRATION.md#storysort-...` link.
4. Confirm neither config file was changed by the failed migration.

### Documentation

- [ ] Add or update documentation reflecting your changes
- [x] If you are deprecating/removing a feature, make sure to update MIGRATION.MD

No documentation change: MIGRATION.md already documents the replacement, the
message now points to it.
```

## Gates already run (2026-11-16, on `next` at `5aea8b6`)

| Gate | Result |
|---|---|
| Baseline test before change | 74 passed, exit 0 |
| New assertion before source fix | 1 failed / 75, exit 1 |
| Targeted test after fix | 75 passed, exit 0 |
| Full automigrate suite | 754 passed / 38 files, exit 0 |
| `yarn fmt:check` | exit 0, 7196 files |
| `yarn lint` | exit 0 |
| `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` | exit 0 |
| Post-commit re-run of targeted test | 75 passed, exit 0 |

## Owner actions (not done)

```bash
# 1. Fork (creates stussysenik/storybook on GitHub — owner action)
gh repo fork storybookjs/storybook --clone=false

# 2. Add the fork and push the finished branch
cd ~/Desktop/storybook
git remote add fork https://github.com/stussysenik/storybook.git
git push -u fork fix/story-sort-error-file

# 3. Open the PR against next (owner writes the final message)
gh pr create --repo storybookjs/storybook --base next \
  --head stussysenik:fix/story-sort-error-file \
  --title "CLI: Name the preview file in storySort migration error" \
  --body-file /Users/s3nik/Desktop/open-source/issues/storybook/storybook-37381-pr-body.md
```

Publishing is an owner gate: no fork, push or PR was made by the agent.
