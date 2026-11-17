# Storybook CLI bugfix PR body conventions

What `storybookjs/storybook` expects for a CLI automigration bugfix PR body.
Derived from primary sources only: the repo's `CONTRIBUTING.md` and
`.github/PULL_REQUEST_TEMPLATE.md` on `next`, `scripts/dangerfile.ts`,
`.github/workflows/agent-scan.yml`, and the live PRs cited below.
Read this before editing any Storybook PR body. Our own rules live in
`docs/process.md`.

## Hard gates (checked by the repo, not by taste)

1. PR title must match `^[A-Z].+:\s[A-Z].+$` — "Area: Summary", both capitals.
   Source: `scripts/dangerfile.ts` @ `next`; our two titles `CLI: Use ...` and
   `CLI: Name ...` already pass.
2. External contributors need a filled `#### Manual testing` heading with content.
   Danger bypasses OWNER/MEMBER and `github-actions[bot]`, so this gate applies to
   us. Source: `scripts/dangerfile.ts` (`checkManualTestingSection`) @ `next`.
3. Danger requires exactly one change-type label from
   `cleanup, BREAKING CHANGE, feature request, bug, documentation, maintenance, build, dependencies`
   and exactly one QA label from `qa:needed, qa:skip, qa:success`.
   Source: `scripts/dangerfile.ts` @ `next`; both of our PRs currently fail these
   two checks ([37488](https://github.com/storybookjs/storybook/pull/37488#issuecomment-6929317174),
   [37487](https://github.com/storybookjs/storybook/pull/37487#issuecomment-6928309434)).
4. AI assistance must be disclosed by naming the tool. Repo text: "If AI assisted
   in creating a pull request, please disclose the tool used (e.g. Claude, Codex,
   Copilot)"; fully AI-generated PRs with no human involvement are labeled and
   closed after 3 days. Source: `CONTRIBUTING.md` § "About AI contributions" @ `next`.
5. `agent-scan` reasons on the PR author (fork PRs only, non-bot authors), not on
   the body text. It labels `agent-scan:human` only for classification `organic`.
   Sources: `.github/workflows/agent-scan.yml` and
   `.github/scripts/agent-scan-label-pr.mjs` @ `next`. Our PRs carry
   `agent-scan:automated`; the accepted external bugfix analogues
   [#37394](https://github.com/storybookjs/storybook/pull/37394) and
   [#37443](https://github.com/storybookjs/storybook/pull/37443) carry
   `agent-scan:human`. Body wording cannot change this label; a real person must
   answer in-thread.

## Accepted section order

The template at `.github/PULL_REQUEST_TEMPLATE.md` @ `next` sets this order, and
the merged external CLI bugfix PRs keep it verbatim
([#37394](https://github.com/storybookjs/storybook/pull/37394),
[#37443](https://github.com/storybookjs/storybook/pull/37443)):

1. `Closes #NNNN` as the first line.
2. `## What I did` — prose, then the AI-assistance line at the end of the section.
3. `## Checklist for Contributors` → `### Testing` → checkbox block → `#### Manual testing` → `### Documentation`.
4. `## Checklist for Maintainers` — left for maintainers, but still present.
5. Canary-release section with `CANARY_RELEASE_HEADING` / `CANARY_RELEASE_SECTION`
   markers; maintained by the bot, not hand-written by the author.

Optional sections added by accepted PRs, in this position:
`### How to review` or `## How to review` after "What I did"
([#37223](https://github.com/storybookjs/storybook/pull/37223),
[#37313](https://github.com/storybookjs/storybook/pull/37313));
`## Evidence` after "What I did"
([#36799](https://github.com/storybookjs/storybook/pull/36799),
[#37004](https://github.com/storybookjs/storybook/pull/37004));
`## Merge Danger` at the end
([#36799](https://github.com/storybookjs/storybook/pull/36799),
[#37004](https://github.com/storybookjs/storybook/pull/37004)).
A maintainer's very large PR may replace the template shape entirely with
`## Summary / ## How to review / ## Evidence / ## Merge Danger`
([#37004](https://github.com/storybookjs/storybook/pull/37004)); that is not the
pattern for a small external bugfix.

## Checklist wording, verbatim

Copied from `.github/PULL_REQUEST_TEMPLATE.md` @ `next`. Use it unchanged.

```md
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

1. <one action a maintainer can run>
2. <the exact expected result>

### Documentation

<!-- Please check (put an "x" inside the "[ ]") the applicable items below to indicate which documentation has been updated. -->

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update
      [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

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
```

The template's manual-testing comment says: "Do not describe how YOU tested the
PR code, but how a separate maintainer should do so. A good manual test often
mirrors reproduction steps provided in an issue."
Source: `.github/PULL_REQUEST_TEMPLATE.md` @ `next`.

## Field-by-field conventions

Issue-closing style.

1. `Closes #NNNN` on line 1, from the template. Seen in
   [#37394](https://github.com/storybookjs/storybook/pull/37394) (`Closes #37379`),
   [#37443](https://github.com/storybookjs/storybook/pull/37443) (`Closes #37376`),
   [#36987](https://github.com/storybookjs/storybook/pull/36987) (`Closes #35792`),
   [#37289](https://github.com/storybookjs/storybook/pull/37289) (`Closes #37284`).
2. Linear IDs are used by maintainers: `Closes SB-2438` / `Part of SB-1914`
   ([#37223](https://github.com/storybookjs/storybook/pull/37223)),
   `Closes SB-2372` ([#37314](https://github.com/storybookjs/storybook/pull/37314)).
3. `Related to #NNNN` is used when the PR does not close the issue
   ([#36392](https://github.com/storybookjs/storybook/pull/36392)).
4. An unfilled `Closes #` is common drift but not the convention to copy
   ([#36786](https://github.com/storybookjs/storybook/pull/36786),
   [#36777](https://github.com/storybookjs/storybook/pull/36777),
   [#36648](https://github.com/storybookjs/storybook/pull/36648),
   [#36540](https://github.com/storybookjs/storybook/pull/36540)).

AI-disclosure style.

1. One short line at the end of "What I did": `AI assistance: Claude Code and Codex.`
   ([#37394](https://github.com/storybookjs/storybook/pull/37394),
   [#37443](https://github.com/storybookjs/storybook/pull/37443)). This is the
   closest accepted analogue for a human-opened AI-assisted CLI bugfix.
2. A footer works too: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`
   ([#37141](https://github.com/storybookjs/storybook/pull/37141),
   [#36987](https://github.com/storybookjs/storybook/pull/36987),
   [#37261](https://github.com/storybookjs/storybook/pull/37261),
   [#37004](https://github.com/storybookjs/storybook/pull/37004),
   [#37223](https://github.com/storybookjs/storybook/pull/37223),
   [#37313](https://github.com/storybookjs/storybook/pull/37313)).
3. Other accepted forms: `🔗 [Obvious Project] ...` footer
   ([#37064](https://github.com/storybookjs/storybook/pull/37064)) and
   `Co-Authored by @valentinpalkovic`
   ([#36392](https://github.com/storybookjs/storybook/pull/36392)).
4. Review replies also name the model:
   `🤖 by Claude Opus 5.5 high`
   ([#37223](https://github.com/storybookjs/storybook/pull/37223) inline replies).
5. All of these satisfy `CONTRIBUTING.md` § "About AI contributions" by naming
   the tool. Model-only text without a tool name would not.

Test commands and results.

1. The checkbox list is only checkboxes; commands live elsewhere.
   Source: template shape and
   [#37394](https://github.com/storybookjs/storybook/pull/37394),
   [#36799](https://github.com/storybookjs/storybook/pull/36799).
2. A command a maintainer should run goes into a numbered Manual testing step,
   e.g. `yarn test code/lib/cli-storybook/src/automigrate/fixes/upgrade-storybook-related-dependencies.test.ts`
   ([#36392](https://github.com/storybookjs/storybook/pull/36392), step 2).
3. The author's pass counts and lint/typecheck commands go into `## Evidence`,
   e.g. "Focused suite: `11 passed (11)`", "Full automigrate suite: `570 passed (570)`",
   "`oxlint` 0 errors", "`yarn check sb-cli` clean", core `tsc --noEmit`
   ([#36799](https://github.com/storybookjs/storybook/pull/36799));
   `yarn test <13 package paths>` with "187 files and 2,994 tests pass (12 skipped)"
   and `yarn task --task check --no-link`
   ([#37004](https://github.com/storybookjs/storybook/pull/37004)).
4. Docs-only PRs state the exception in Manual testing:
   "No manual test is necessary, this only changes MIGRATION.md"
   ([#37289](https://github.com/storybookjs/storybook/pull/37289)).
5. "Not applicable" with a reason is accepted when no docs change:
   "Documentation/MIGRATION.md: not applicable — this is a bug fix inside an
   automigration" ([#36799](https://github.com/storybookjs/storybook/pull/36799)).

Merged-PR sample (all touching `code/lib/cli-storybook/src/automigrate/` unless
noted; "h" = created→merged):

| PR | Author → merger | h | Body shape | Close / AI | Review pattern |
|---|---|---|---|---|---|
| [#37223](https://github.com/storybookjs/storybook/pull/37223) | JReinhold → JReinhold | 121.7 | What I did, How to review, Contributors, Maintainers, canary | `Closes SB-2438`; Claude footer | huang-julien asked for one pipeline; many "Fixed in <sha>" replies |
| [#37141](https://github.com/storybookjs/storybook/pull/37141) | kasperpeulen → kasperpeulen | 19.2 | What I did, Contributors, Maintainers | no close; Claude footer | self-merged, no human change requests |
| [#36799](https://github.com/storybookjs/storybook/pull/36799) | obvious-autobuild[bot] → valentinpalkovic | 43.8 | What I did, Evidence, Contributors, Merge Danger | no issue number; no AI line | `review:verified`; merged unchanged |
| [#36786](https://github.com/storybookjs/storybook/pull/36786) | obvious-autobuild[bot] → valentinpalkovic | 42.2 | What I did, Contributors, Maintainers, canary | unfilled `Closes #`; no AI line | `review:verified`; merged unchanged |
| [#36777](https://github.com/storybookjs/storybook/pull/36777) | huang-julien → huang-julien | 5.8 | full template | unfilled `Closes #` | self-merged, all test boxes unchecked |
| [#36745](https://github.com/storybookjs/storybook/pull/36745) | valentinpalkovic → valentinpalkovic | 20.2 | full template | no close | self-merged |
| [#36648](https://github.com/storybookjs/storybook/pull/36648) | huang-julien → huang-julien | 51.8 | What I did, How to review, Contributors, Maintainers, canary | unfilled `Closes #` | self-merged |
| [#36547](https://github.com/storybookjs/storybook/pull/36547) | valentinpalkovic → valentinpalkovic | 187.9 | What I did, Contributors, Maintainers | no close; Claude footer | split out of #36476 |
| [#36540](https://github.com/storybookjs/storybook/pull/36540) | valentinpalkovic → valentinpalkovic | 186.6 | What I did, Contributors, Maintainers | no close; Claude footer | CodeRabbit comments answered as "Fixed in <sha>" |
| [#36551](https://github.com/storybookjs/storybook/pull/36551) | valentinpalkovic → valentinpalkovic | 189.8 | What I did, Contributors, Maintainers | no close; Claude footer | split out of #36476 |
| [#36392](https://github.com/storybookjs/storybook/pull/36392) | storybook-contribution-review[bot] → valentinpalkovic | 643.7 | What I did, Contributors, Maintainers, canary | `Related to #36129`; Co-Authored | yannbf and Sidnioulz asked for an isolated/configurable addon-version filter; later approved |
| [#36987](https://github.com/storybookjs/storybook/pull/36987) | JReinhold → JReinhold | 120.4 | What I did, Contributors, Maintainers, canary | `Closes #35792`; Claude footer | ghengeveld/ndelangen asked for MIGRATION.md + CLI-docs edits; 3 fixes landed |
| [#37004](https://github.com/storybookjs/storybook/pull/37004) | JReinhold → JReinhold | 428.6 | Summary, How to review, Evidence, Merge Danger | no close; Claude footer | 48 inline comments; `review:changes-requested`; 20+ "Fixed in <sha>" replies |
| [#37261](https://github.com/storybookjs/storybook/pull/37261) | kasperpeulen → kasperpeulen | 70.9 | What I did, Contributors, Maintainers | no close; Claude footer | self-merged |
| [#37064](https://github.com/storybookjs/storybook/pull/37064) | obvious-autobuild[bot] → obvious-autobuild[bot] | 18.4 | What I did, Contributors, Maintainers | no close; Obvious footer | self-merged by bot |
| [#37289](https://github.com/storybookjs/storybook/pull/37289) (MIGRATION.md) | lazerg → valentinpalkovic | 32.7 | What I did, Contributors, Maintainers | `Closes #37284`; no AI line | docs-only manual-test exception, merged unchanged |

Merge covers the range 5.8h–643.7h; the closest external CLI-bugfix analogues
were 88.9h ([#37394](https://github.com/storybookjs/storybook/pull/37394)) and
39.4h ([#37443](https://github.com/storybookjs/storybook/pull/37443)).
Twelve of the fifteen automigrate samples were self-merged or bot-merged by the
author; bot-authored PRs that were not self-merged were merged by
valentinpalkovic ([#36799](https://github.com/storybookjs/storybook/pull/36799),
[#36786](https://github.com/storybookjs/storybook/pull/36786),
[#36392](https://github.com/storybookjs/storybook/pull/36392)).

## What separates an accepted body from one with churn

Accepted unchanged (only bot findings, no human change requests):

1. Full template order with the four-test checkbox block and a filled,
   maintainer-facing Manual testing section
   ([#37394](https://github.com/storybookjs/storybook/pull/37394),
   [#37443](https://github.com/storybookjs/storybook/pull/37443)).
2. A short "What I did" that names the root cause, the changed function and the
   unchanged behavior, plus the exact AI-assistance line
   ([#37394](https://github.com/storybookjs/storybook/pull/37394)).
3. Manual steps that build the base commit and the PR commit and state the exact
   expected error before and the exact success after
   ([#37394](https://github.com/storybookjs/storybook/pull/37394)).
4. `## Evidence` with before/after commands and pass counts, so nobody asks for
   proof in review ([#36799](https://github.com/storybookjs/storybook/pull/36799),
   [#36392](https://github.com/storybookjs/storybook/pull/36392)).

Churn-prone bodies:

1. Claims about "unchanged" behavior that a reviewer can contradict with a
   concrete case. Human reviewers asked for real manifests instead of mocks,
   helper functions instead of version-conditional comments, fewer verbose
   comments, and docs/CLI-flag updates
   ([#37004](https://github.com/storybookjs/storybook/pull/37004),
   [#36987](https://github.com/storybookjs/storybook/pull/36987),
   [#37223](https://github.com/storybookjs/storybook/pull/37223)).
2. No `## Evidence` / `## Merge Danger` section when the change has a revert
   story or a blast radius; the accepted big PRs record both explicitly
   ([#37004](https://github.com/storybookjs/storybook/pull/37004),
   [#36799](https://github.com/storybookjs/storybook/pull/36799)).
3. Bot P1 findings left unanswered in the body. The accepted pattern is to
   answer each finding with "Fixed in <sha>" or "Not changing this, because ..."
   in-thread and, for large PRs, mirror the decisions in the body
   ([#37004](https://github.com/storybookjs/storybook/pull/37004),
   [#37223](https://github.com/storybookjs/storybook/pull/37223),
   [#37313](https://github.com/storybookjs/storybook/pull/37313)).

Our two PRs sit on the churn-prone side only for #37488: Greptile scored it 3/5
with two P1 findings (root declarations override the app; ranges hide installed
versions) at
[37488](https://github.com/storybookjs/storybook/pull/37488), and its diff mocks
`getAllDependencies()` in both regression tests. #37487 scored 5/5 "appears safe
to merge" with no human or inline review comments
([37487](https://github.com/storybookjs/storybook/pull/37487)).

## Body checklist (usable verbatim)

Copy these lines into a Storybook CLI bugfix PR body in this order:

```md
Closes #NNNN

## What I did

<root cause in 2–4 sentences; name the changed function and what stays unchanged>

AI assistance: <tool and model>. The author reviewed the diff and CI.

## Evidence

Red first: <the assertion that failed before the fix>.
`<command>` — <pass count / exit code>.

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

1. <a reproduction a maintainer can run, base build and PR build>
2. <the exact expected result, including the error code or warning text>

### Documentation

- [ ] Add or update documentation reflecting your changes
- [ ] If you are deprecating/removing a feature, make sure to update
      [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)

<if no docs change: "Documentation/MIGRATION.md: not applicable — <reason>">

## Checklist for Maintainers

<the three-item block copied verbatim from .github/PULL_REQUEST_TEMPLATE.md @ next>
```

Optional, when a revert has a blast radius: append `## Merge Danger` with
`**Door:** two-way` and `**Blast Radius:** CLI` lines, as in
[#36799](https://github.com/storybookjs/storybook/pull/36799) and
[#37004](https://github.com/storybookjs/storybook/pull/37004).

Shortest accepted form, taken from the merged external bugfixes
([#37394](https://github.com/storybookjs/storybook/pull/37394),
[#37443](https://github.com/storybookjs/storybook/pull/37443)): fold pass counts into
`## What I did`, omit the `> [!CAUTION]` block under `#### Manual testing`, and omit
`## Merge Danger` on a small diff. Keep `## Checklist for Maintainers` verbatim; both
merged PRs carry it.

## Gaps in our two PRs — exact proposed body edits

Both PRs currently have a bare `- [x] unit tests` instead of the template's
four-checkbox block, put commands and pass counts inside `### Testing`, omit the
`## Checklist for Maintainers` block, and use a two-sentence AI paragraph where
the accepted form is one line
([37488](https://github.com/storybookjs/storybook/pull/37488),
[37487](https://github.com/storybookjs/storybook/pull/37487)).

### #37488 — "CLI: Use the declared TypeScript version for docgen checks"

1. Replace the AI paragraph.

   old:

   ```md
   AI assistance: an AI assistant (Hy4 Flash Free) running in OpenCode wrote the
   fix and regression tests; a human reviewed the diff and gates.
   ```

   new:

   ```md
   AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.
   ```

   Source for the one-line form:
   [#37394](https://github.com/storybookjs/storybook/pull/37394);
   source for the disclosure rule: `CONTRIBUTING.md` @ `next`.

2. Replace the Testing checklist header.

   old:

   ```md
   ### Testing

   - [x] unit tests
   ```

   new:

   ```md
   ### Testing

   <!-- Please check (put an "x" inside the "[ ]") the applicable items below to communicate how to test your changes -->

   #### The changes in this PR are covered in the following automated tests:

   - [ ] stories
   - [x] unit tests
   - [ ] integration tests
   - [ ] end-to-end tests
   ```

   Source: `.github/PULL_REQUEST_TEMPLATE.md` @ `next`.

3. Move the verification lines out of `### Testing` into a new `## Evidence`
   section placed after the AI line and before `## Checklist for Contributors`.
   Delete from Testing:

   ```md
   Red first: the new automigration assertion returned `{ version: '7.0.2' }` instead of
   `null`; the new catalog assertion returned `7.0.2` instead of `6.0.2`.

   `yarn test code/lib/cli-storybook/src/automigrate code/core/src/common/js-package-manager` —
   1046 passed / 51 files.
   `yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
   ```

   Insert after the AI line:

   ```md
   ## Evidence

   Red first: the new automigration assertion returned `{ version: '7.0.2' }` instead of `null`; the new catalog assertion returned `7.0.2` instead of `6.0.2`.

   `yarn test code/lib/cli-storybook/src/automigrate code/core/src/common/js-package-manager` — 1046 passed / 51 files.
   `yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
   ```

   Source for the placement:
   [#36799](https://github.com/storybookjs/storybook/pull/36799),
   [#37004](https://github.com/storybookjs/storybook/pull/37004).

4. Add an `## Open review questions` block after `## Evidence`, before the
   checklist. Keep it factual; do not claim the findings are fixed.

   ```md
   ## Open review questions

   - `getAllDependencies()` gives a root declaration precedence over the app's own declaration — Greptile P1 on `JsPackageManager.ts:344` in this PR.
   - A declared range such as `>=6` is read as `6.0.0` — Greptile P1 on `docgen-typescript.ts:21` in this PR.
   - Both regression tests mock `getAllDependencies()`; neither case is covered yet.

   ## Merge Danger

   **Door:** two-way. Reverting restores the installed-copy lookup for the docgen version check.

   **Blast Radius:** CLI upgrade advice in workspaces that declare TypeScript through another manifest or a pnpm catalog.
   ```

   Source for the review findings: the two Greptile inline comments on
   [37488](https://github.com/storybookjs/storybook/pull/37488); source for
   recording decisions/questions in-body:
   [#37004](https://github.com/storybookjs/storybook/pull/37004); source for the
   mocks: the PR diff of
   [37488](https://github.com/storybookjs/storybook/pull/37488)
   (`PNPMProxy.catalog.test.ts`, `typescript-dependency.test.ts`).

5. Use the template's MIGRATION.MD link form.

   old:

   ```md
   - [ ] If you are deprecating/removing a feature, make sure to update MIGRATION.MD
   ```

   new:

   ```md
   - [ ] If you are deprecating/removing a feature, make sure to update
         [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)
   ```

   Source: `.github/PULL_REQUEST_TEMPLATE.md` @ `next`.

6. Append the three-item `## Checklist for Maintainers` block verbatim from
   `.github/PULL_REQUEST_TEMPLATE.md` @ `next` (reproduced in "Checklist wording,
   verbatim" above). Source:
   [#37394](https://github.com/storybookjs/storybook/pull/37394).

Non-body gap: add one label `bug` and one QA label (`qa:skip` or `qa:needed`);
Danger currently fails both checks
([37488](https://github.com/storybookjs/storybook/pull/37488#issuecomment-6929317174)).
The `agent-scan:automated` label cannot be changed by a body edit.

### #37487 — "CLI: Name the preview file in storySort migration error"

1. Replace the AI paragraph with the same one line as in #37488:

   ```md
   AI assistance: OpenCode (Hy4 Flash Free). The author reviewed the diff and CI.
   ```

2. Replace the Testing checklist header with the four-checkbox block from edit
   (2) of #37488, removing the bare `- [x] unit tests`.

3. Move these three lines out of `### Testing` into a new `## Evidence` section
   after the AI line:

   ```md
   `yarn test code/lib/cli-storybook/src/automigrate/fixes/story-sort-to-main.test.ts` — 75 passed.
   `yarn test code/lib/cli-storybook/src/automigrate` — 754 passed / 38 files.
   `yarn fmt:check`, `yarn lint`, `tsc --noEmit -p code/lib/cli-storybook/tsconfig.json` — exit 0.
   ```

   Source for the placement:
   [#36799](https://github.com/storybookjs/storybook/pull/36799),
   [#36392](https://github.com/storybookjs/storybook/pull/36392).

4. Fix the contradictory documentation checkbox. It is ticked while the body
   says no documentation changed; accepted PRs untick it and say "not applicable"
   ([#36799](https://github.com/storybookjs/storybook/pull/36799)) or tick it
   only after a real MIGRATION.md edit
   ([#37289](https://github.com/storybookjs/storybook/pull/37289)).

   old:

   ```md
   - [x] If you are deprecating/removing a feature, make sure to update MIGRATION.MD
   ```

   new:

   ```md
   - [ ] If you are deprecating/removing a feature, make sure to update
         [MIGRATION.MD](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md)
   ```

   and replace the closing sentence:

   old:

   ```md
   No documentation change: MIGRATION.md already documents the replacement, the
   message now points to it.
   ```

   new:

   ```md
   Documentation/MIGRATION.md: not applicable — MIGRATION.md already documents the replacement; the error now links to it.
   ```

5. Append the three-item `## Checklist for Maintainers` block verbatim from the
   template. No `## Merge Danger` section is needed: Greptile scored this PR 5/5
   with no review comments
   ([37487](https://github.com/storybookjs/storybook/pull/37487)).

Non-body gap: add one label `bug` and one QA label; Danger currently fails both
checks ([37487](https://github.com/storybookjs/storybook/pull/37487#issuecomment-6928309434)).

## Evidence from merged community PRs (mined 2026-11-17)

Refresh of this doc against the 30 most recent merged community PRs
(span 2026-09-08→2026-11-16; raw report:
`docs/research/2026-11-17-storybook-merged-prs-raw.md`). 1003 merged PRs in
the window, ~12% community (122); our two open PRs sit inside the
`agent-scan:automated` bucket, which merged 5/30 — the label is not
merge-blocking.

- **Merge = merge commit, 47/47 detail-fetched.** Never squash.
- **Reviewers who actually review**: `valentinpalkovic` 22/30, `ndelangen` 5/30,
  `jonniebigodes` 2/30 (docs), `storybook-contribution-review[bot]` 2/30,
  `Sidnioulz` 1, `kylegach` 1. `shilman`/`yannbf`/`brendonco`: zero reviews —
  route to valentinpalkovic/ndelangen.
- **NEW gate — three-stage review bot** (`storybook-contribution-review[bot]`):
  Architecture → Thermo-nuclear code-quality → Runtime verification, as
  APPROVED/CHANGES_REQUESTED. Restarts from stage 1 per push; **can flip
  APPROVED→CHANGES_REQUESTED post-approval** when CI goes red (#36754).
  Fork PRs hit it automatically; expect every push to be a fresh cycle.
- **`review:verified` on 28/30** — maintainer-applied at merge; do not ask for
  it. Ask for `bug` + `qa:skip`/`qa:needed` instead (authors can't apply
  labels — #37044 verbatim; maintainers applied post-open).
- **9/30 merged with red Danger** — qa-label ×4, `#### Manual testing` ×3,
  title ×1, one post-hoc qa; title failures bypass freely. Danger is a
  maintainer-discretion signal, not a hard block.
- **CI is the real gate** — the review bot blocks on `typescript-validation`
  alone (#36754); `circleci-completion` red = not mergeable regardless of
  approvals. Fork PRs may carry red CI from unrelated jobs; ask before
  chasing sandbox-job reds (e.g. `next-js-latest` useRouter — the bot itself
  flagged it as unrelated).
- **CHANGES_REQUESTED loops (4 in 47)** all resolve via additive commits +
  re-review; nobody argued a finding down. #36231 ran 52 days (largest loop,
  Sidnioulz), #36754 ran 4 rounds.
- **Danger manual-testing for first-timers**: the three-stage bot can run the
  reproduction itself and post results — wait for it, don't bypass.
- **Maintainers push onto external branches** (#37288, #37044, #37348 verified
  via commits API) — small fixes may arrive pre-patched by maintainers.
- **CLI community bugfix cadence ≈ weekly**; 6 concrete analogues merged
  (#37394, #37443, #37380, #37348, #37374, #36384) — ≤147 LOC, one
  change-type label, maintainer-approved, merge commit; ours (#37487/#37488)
  match this shape. Median created→merged 66h; fast cohort 2–39h when
  valentinpalkovic picks it up.
- **Labels at merge**: `ci:*` 30/30; exactly one change-type (bug 18, docs 5,
  build 3); `qa:` skip 19 / needed 7 / none 4; `agent-scan` human 19 /
  automated 5 / none 4.
- **No CLA/DCO** anywhere in the 47-PR sample.
- **AI contribution rule stands**: disclose the tool; fully AI-generated PRs
  closed after 3 days without a real person. We disclose OpenCode; a human
  (owner) answers in-thread — that is the rule's letter and spirit.
