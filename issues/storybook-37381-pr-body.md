Closes #37381
Issue: https://github.com/storybookjs/storybook/issues/37381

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

AI assistance: an AI assistant (Hy4 Flash Free) running in OpenCode wrote the
fix and regression test; a human reviewed the diff and gates.

## Checklist for Contributors

### Testing

- [x] unit tests

`yarn test code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.test.ts` — 75 passed.
`yarn test code/lib/cli-storybook/src/automigrate` — 754 passed / 38 files.
`yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.

#### Manual testing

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
