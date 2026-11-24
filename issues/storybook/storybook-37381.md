# Storybook #37381 → PR #37487 — story-sort-to-main error names the wrong file

Status: PR #37487 open on `next`, review round 1 (bot) addressed in `c6974e7`, pushed to `stussysenik:fix/story-sort-error-file` 2026-11-17; bot re-review pending, author to post the replies.
Issue: https://github.com/storybookjs/storybook/issues/37381
PR: https://github.com/storybookjs/storybook/pull/37487
Repo: `storybookjs/storybook`. Base branch: `next`. Head:
`stussysenik:fix/story-sort-error-file`. Maintainer edits enabled. `Closes #37381`
in body; AI tool disclosed.

## Implementation status

Clone `~/Desktop/storybook`, branch `fix/story-sort-error-file`, commit
`5afe1b7 CLI: Name the preview file in storySort migration error`.
Two files, +24/-6. Red at 74 pass / 1 fail before the source fix; green at
75/75 after. Full automigrate suite 754/754, `fmt:check`, `lint` and
`tsc --noEmit` all exit 0. Re-verified green immediately before push on
2026-11-16: targeted 75/75, automigrate 754/754, fmt/lint/tsc exit 0.
Fork `stussysenik/storybook` created, branch pushed, PR #37487 opened against
`next`. PR draft and owner commands: `issues/storybook/storybook-37381-pr.md`, body at
`issues/storybook/storybook-37381-pr-body.md`, polished to the Storybook template in
`docs/storybook-pr-conventions.md`. Local draft only; live body unchanged.

## Review round 1 — 2026-11-17 (bot: architecture + code quality, review 5938111639)

Head `5afe1b7` → `c6974e7 CLI: Name the preview file for non-static storySort`. Both blocking items
and the optional suggestions addressed; pushed to the fork 2026-11-17 after owner approval. Replies are drafted for the author to post; the agent does not post in this repo.

- Blocking 1: `previewConfigPath` dropped from `StorySortToMainOptions` and from the `check` result;
  `transform` reads it off `TransformOptions` (`Omit<CheckOptions,'files'|'requested'>`), type-checks
  as the bot predicted (`file` arg of `fail` is optional).
- Blocking 2: every preview-side problem is decided in `check`
  (`firstProblem(preview) ?? static-readable message`); the main hook keeps only main-side checks
  and calls `fail(previewProblem, previewConfigPath)`. New test: non-static `storySort`
  (`storySort: someVariable`) asserts the preview path in the message.
- Copy: `See <MIGRATION.md#…>` dropped from the error (the runner prints the fix `link` after a failed
  automigrate and the multiselect hint repeats it); wording is now
  `Cannot automigrate storySort from <preview path>` so the main-path prefix reads unambiguously.
- Tests: preview-block failure now asserted with `toEqual` + `stringContaining(\`from ${previewConfigPath}:\`)`;
  negative check — main-side "already defines storySorts" failure does not contain the preview path;
  #37381 fixture (computed key inside `parameters` next to `options`) pinned as a success case —
  scratch run of five variants (undeclared/declared/imported computed key) all move clean today.
- Evidence: targeted 78/78, automigrate 757/757, `oxfmt`, `oxlint`, `tsc --noEmit` exit 0. Full-repo
  vitest shows failures in `@storybook/react` resolveComponents (10, verified on base `5afe1b7`),
  `@storybook/sveltekit` dev-public-env (3, verified on base), `core` component-path / resolve-meta-component
  (2–3, identical counts with and without this diff) — pre-existing, unrelated to the fix.
- Bot stage 3 (runtime verification) has not run; the branch was pushed 2026-11-17, stage 1 re-runs
  and stage 3 is pending. The author posts the four thread replies plus the triage evidence comment;
  `agent-scan:automated` requires a real person to answer in-thread.
- `expectUntouched` main-hook expectations unchanged: `expectUntouched` still sees main-prefixed failures.

## Live PR status — 2026-11-16 (after creation)

| Check | Result |
|---|---|
| targeted test | 75/75 pass |
| full automigrate suite | 754/754 pass |
| fmt / lint / tsc | exit 0 |
| get-branch / get-parameters | pass |
| agentscan | pass |
| Danger JS | pass |
| Greptile Review | pass — confidence 5/5, "safe to merge", low impact |
| Danger (aggregate) | fail — 2 failures only, both labels (see below) |
| trigger-circle-ci-workflow | skipping — CircleCI does not run fork PRs |

Danger initially had three failures. I fixed the one I control: the PR body now
uses the required `#### Manual testing` heading. The two remaining failures are
label checks — `bug` and `qa:skip` — and `gh pr edit --add-label` returned
"stussysenik does not have the correct permissions" because contributors cannot
label PRs. On the merged precedent #37443, `bug` was applied by
`storybook-contribution-review[bot]` and `qa:skip` by a human maintainer. These
resolve during maintainer review, not before.

The bot classified this PR `agent-scan:automated`. CONTRIBUTING.md:29 says an
AI-generated PR is auto-closed after 3 days unless a real person responds, and
that low-value AI comments may be hidden. So the following are deliberately
left to the owner, not done by the agent:

1. A real person responds on the PR within 3 days (prevents auto-close).
2. A maintainer applies `bug` and `qa:skip` (clears the last Danger failures).
3. The owner replies to any human maintainer review feedback.

## Why this has a high close probability

- The issue is part of the maintainer-written 11.0 beta QA sweep. These are
  filed with a pinned repro, exact steps and an expected result.
- 8 `[SB 11 QA]` issues closed 2026-11-11..16; five closed within 1-4 days
  of filing.
- Closest precedent: #37376 (created 11-12, closed 11-16) was closed by
  community PR #37443 `CLI: Report the real configuration error when doctor
  cannot read a project` — 3 files, +147/-30, same family of small CLI
  error-message fix. Other fast closes: #37359 (11-11 -> 11-16), #37379
  (11-12 -> 11-16), #37284 (11-09 -> 11-11).
- Labels: `bug`, `cli`, `automigrations`, `sev:S4`, `internal-qa`, `upgrade:11.0`.
  Low severity means no design decision, just correctness.
- Live check 2026-11-16: issue `open`, `comments=2` (both `github-actions[bot]`
  QA re-reports, no human claim), `updated=2026-11-16T13:11:04Z`, zero open PRs
  referencing it, no cross-referenced PR in its timeline.
- Reproduced independently on beta.2 and beta.3, Linux and Windows, plus a
  mantine Windows variant — not a one-off environment.

## Reproduction

Pinned state: `storybook-tmp/bitwarden-clients` at `a3373d14b3a68a31be2d30cba645f3c72137f66a`
(also `refs/qa/sb-11.0.0-beta.1/linux-claude-a3373d14b3`).

```text
1. git clone https://github.com/bitwarden/clients
2. cd clients && git checkout 64694bf && npm ci
3. In .storybook/preview.tsx add a parameters object containing
   options: { storySort: { order: ['A'] } } and a computed key such as
   [SOME_CONST]: value in the same parameters object.
4. npx storybook@11.0.0-beta.1 upgrade --yes
5. Observe the story-sort-to-main error naming .storybook/main.ts.
```

Observed output:

```text
/home/agent/workspace/.storybook/main.ts: Cannot automigrate
storySort: Cannot mutate parameters.options.storySort because the
target contains dynamic key. Storybook no longer reads
parameters.options.storySort from the preview. Move it to storySorts
in the main config manually and remove the preview property.
```

Expected: the error names `.storybook/preview.tsx`, the file that actually
holds `parameters.options.storySort`, and points to the migration guide's
`storySorts` section.

## Root cause (traced in `next` source on 2026-11-16)

All paths below are from `storybookjs/storybook@next`.

1. `code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.ts:28-41`
   — `check()` loads the preview config, calls `preview.remove(storySortPath)`
   and stores the first mutation diagnostic in `previewProblem`. The comment
   on line 38 states the design: the main config is visited first, so the
   main hook learns there whether the preview edit will fail.
2. Same file, `:46-52` — `transform()` throws `fail(previewProblem)` inside
   the hook whose filter is `{ kind: ['main'] }`. That is the defect: a
   preview problem is reported from the main config's edit hook.
3. `code/lib/cli-storybook/src/automigrate/pipeline.ts:210-215` — the
   runner's `fail()` builds `FileFailure` from the *currently executing*
   hook's `context.id` and `context.kind`. Since the throwing hook is the
   main one, `file` becomes `mainConfigPath` and `kind` becomes `main`.
4. `pipeline.ts:348-352` — the user-facing `HandledError` is formatted as
   `` `${file}: ${message}` ``. That produces the observed
   `.../main.ts: Cannot automigrate storySort: ...` line verbatim.
5. `pipeline.ts:189-192` — `failedOnMain` stops all other files for that fix,
   so the preview hook (`story-sort-to-main.ts:70-73`) never runs. Both files
   stay untouched, which is why the migration is safe but the message lies.
6. `code/lib/cli-storybook/src/automigrate/multi-project.ts:277-279` —
   `fix.link` is only added to the interactive multiselect hint. With
   `upgrade --yes` that hint is not shown, so the guide link never reaches
   the user despite `story-sort-to-main.ts:26` defining it.

One-line cause: a preview-config failure is thrown from the main-config hook,
and the pipeline attributes every failure to the hook's file.

## Fix plan — two files

Keep the early failure in the main hook. It is deliberate: the pipeline writes
files one at a time (`pipeline.ts:259-263`), so throwing there guarantees
neither config is changed. Correct the *message* instead of moving the throw.

In `story-sort-to-main.ts`:

1. Add `previewConfigPath: string` to `StorySortToMainOptions` (`:8-12`).
2. Return it from `check()` (`:40`), where it is already in scope from the
   destructured context.
3. Lift the link at `:26` into a top-level `const migrationLink = '...'` and
   change `fail` (`:16-20`) to accept the offending file and compose:

   ```ts
   const fail = (reason: string, file?: string): never => {
     const where = file ? ` in ${file}` : '';
     throw new HandledError(
       `Cannot automigrate storySort${where}: ${reason}. Storybook no longer reads parameters.options.storySort from the preview. Move it to storySorts in the main config manually and remove the preview property. See ${migrationLink}`
     );
   };
   ```

   Set `link: migrationLink` on the fix object so the guide URL has one home.

4. At `:50-51`, call `fail(previewProblem, previewConfigPath)`. Leave the
   three main-config failures (`:53-67`) on the plain `fail(reason)` form so
   they keep naming main.

Result: the error reads `.storybook/preview.tsx: Cannot automigrate storySort
in /project/.storybook/preview.tsx: ... See <MIGRATION.md#storysort-...>`.
The framework's own `main.ts:` prefix remains (it describes the hook, not
the user's problem), but the message now names the correct file and links
the guide, which is the issue's stated expectation.

Rejected alternatives:

- Move `fail(previewProblem)` to the preview hook at `:70-73`. The main hook
  runs first and writes `storySorts` into main before the preview hook
  throws, leaving a half-migrated project. Worse than a wrong filename.
- Throw from `check()`. `index.ts:307-314` reports that as
  `failed to check fix story-sort-to-main` with a stack trace and marks the
  fix `CHECK_FAILED`; `multi-project.ts:114-122` similarly sends it to the
  error collector. No actionable automigration message.

In `story-sort-to-main.test.ts`:

- `expectUntouched` (`:51-62`) hardcodes `file: mainConfigPath, kind: 'main'`
  and is shared by two groups: preview problems (`:93`, `:221-362`) and main
  problems (`:364-396`). Parameterize it with the expected file and kind, or
  split it into `expectPreviewProblem` and `expectMainProblem`.
- For the preview-problem group, assert the message contains
  `previewConfigPath` and the `MIGRATION.md#storysort` link.
- Add one focused case using the issue's exact shape: a parameters object
  with `options.storySort` plus `[SOME_CONST]: value` (existing cases at
  `:267` and `:271` already exercise the computed-key failure).
- Keep the main-problem group asserting `mainConfigPath`.

## Verification gates

Run from the repo root on `next`, before any PR:

```bash
yarn test code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.test.ts
yarn fmt:check
yarn lint
```

Order: flip the assertion first and capture the failure (exit 1), then apply
the source change and capture the pass (exit 0). No green claimed without
watching it print.

## PR constraints

- Base `next`; PR template says bug fixes go to `next`, maintainers cherry-pick.
- Body: `Closes #37381` plus a short human-written summary.
- Disclose the AI tool in the PR; a human posts it. Fully autonomous PRs are
  auto-closed after 3 days (`targets/research-log.md`).
- No clone, fork, push, PR, or issue comment without an explicit owner yes in
  that turn. The owner writes the PR message.

## Risks

- A maintainer may fix or close the QA issue first; re-check issue state and
  open PRs immediately before starting.
- Other agents are claiming Storybook issues with templated "I'd like to take
  this one" comments. None on this issue at last check, but re-read comments.
- `sev:S4` means low urgency: a maintainer could deprioritize. The 4-day
  precedent for an equivalent small CLI message fix is the counter-evidence.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #37487 open on next; waiting on valentinpalkovic/ndelangen; labels ask pending).

## Bot review outcome — 2026-11-24

`storybook-contribution-review[bot]` marked all three stages passed on `c6974e7`:
architecture, code quality and runtime verification. It ran the CLI on fixtures
for both base and head and confirmed before/after messages and untouched files.
PR head on the fork still reads `c6974e7`. Only the `bug`/`qa:*` labels remain,
which contributors cannot apply.
