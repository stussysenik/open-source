# penpot/penpot PR conventions

What `penpot/penpot` expects for a small community PR. Written 2026-11-19 from
primary sources on GitHub (no clone, no PR, issue, comment or push) and the 30
most recently merged community PRs, `2026-11-17T08:24:23Z` →
`2026-11-18T22:18:29Z`. Read this before a clone, code change or PR in
`penpot/penpot`. Our own rules live in `docs/process.md`.

Shape and depth mirror `docs/vercel-ai-pr-conventions.md` and
`docs/ant-design-pr-conventions.md`; every fact below is penpot evidence.

Structural facts:

1. All 30 mined PRs have `author_association == CONTRIBUTOR` (`user.type ==
   User`, no bots). Penpot staff are not marked MEMBER/COLLABORATOR, so this
   filter includes self-merges (#13153 sancfc; #13129, #13131, #13126
   yamila-moreno; #13106 cocotime). Genuine outside forks were #12969
   (rayen-khammar) and #13068 (rawsun007).
2. Squash is the merge method on 29/30 PRs: the merge commit has one parent
   and its subject is the PR title plus `(#N)`. #13153 was a regular
   two-parent merge (`Merge pull request #13153 from penpot/...`).
3. Base branch: `staging` 15, `develop` 13, `staging-2.19.x` 1 (#13144),
   `iop-vc-preview` 1 (#12939). The template says `develop` by default;
   confirm the real target instead of assuming.
4. `GET /repos/penpot/penpot/branches/develop/protection` returns 404 — no
   classic required-check list. The gates are the workflows below plus human
   review.
5. DCO sign-off is documented as mandatory for code, but no DCO check ran on
   the sampled heads (#12308: 17 checks; #12969: 4; #13068: 14), and
   `scripts/check-commit` does not check it. CI enforcement is UNVERIFIED
   (not found). No CLA file appears in the repo root and no CLA check ran on
   those heads; UNVERIFIED, not proven absent.
6. AI use is allowed with human review. `scripts/check-commit` rejects an AI
   or bot in `Co-authored-by:` and requires the `AI-assisted-by: <model>`
   trailer instead. No inputs/prompt disclosure was found.
7. PR open → merge: median 0.9 days, mean 6.0 days, range 0.0–36.2 days.
8. The two fork PRs (#12969, #13068) showed no `action_required` or pending
   check; 4 and 14 checks respectively, all success.

## Hard gates (checked by the repo, not by taste)

1. `./scripts/check-commit` runs on every non-draft commit via
   `.github/workflows/commit-checker.yml` (`:emoji:` subject, ≤80 chars,
   imperative, ≤80-char body lines, no AI/bot `Co-authored-by:`). Drafts skip
   it (`if: ${{ !github.event.pull_request.draft }}`).
2. `.github/workflows/require-milestone.yml`: a non-draft PR needs a
   milestone; a draft skips the check. Both milestone gates landed
   2026-11-17 (#13129, #13133).
3. `.github/workflows/require-milestone-linked-issues.yml`: every issue the PR
   closes needs a milestone; drafts skip.
4. #12308's head `720b6b7a...` showed 17 green checks: Backend, Common,
   Frontend, Exporter, Library, Integration (1–4), Plugin API, composable,
   Build Integration Bundle, Check Commit Message, Check Commit Guidelines,
   Require Milestone, Require Milestones on Linked Issues, Merge Integration
   Reports.
5. `needs triage` is auto-applied to new PRs by `auto-label.yml`; it is not a
   rejection signal.
6. One maintainer approval is the observed norm, not an enforced gate: #13068
   had zero recorded reviews, #13045 one bare APPROVED review. Bot comments
   (`github-actions` coverage, `cloudflare-workers-and-pages` deploys,
   `penpot-renovate`) are not human reviews.
7. DCO `Signed-off-by: Real Name <email>` via `git commit -s` is mandatory per
   `CONTRIBUTING.md` (lines 94, 320–325) and must match the commit author;
   CI enforcement UNVERIFIED (Structural facts 5). No CLA found (UNVERIFIED).

## Title convention

- `:emoji: Imperative capitalized subject` — no trailing period, ≤80 chars.
  `CONTRIBUTING.md`: "`:emoji: Subject line (imperative, capitalized, no
  period, <=80 chars)`".
- 30/30 mined titles carry an emoji prefix: `:bug:` 12, `:wrench:` 7,
  `:sparkles:` 6, `:recycle:` 2, `:zap:` 1, `:arrow_up:` 1, `:fire:` 1.
  Examples: ":zap: Stop resending deleted component objects on every touch"
  (#12308), ":bug: Fix shared files 500 on shapes with invalid child ids"
  (#12528).
- Documented set: bug, sparkles, tada, recycle, lipstick, ambulance, books,
  construction, boom, wrench, zap, whale, paperclip, arrow_up, arrow_down,
  fire, globe_with_meridians, rocket. The workflow regex also permits
  `:rewind:` and `:construction_worker:`.
- The squash subject is the PR title plus `(#N)`, so the title is the commit
  message that lands (29/30; #13153 is the exception).
- Branch names: `issue-NNNN` or a short dash-separated name with no slashes
  (recommended, not enforced; squash drops the name). `Merge`, `Revert` and
  `Reapply` are exempt from the 80-char subject limit (`CONTRIBUTING.md`).

## Body convention

- The template's exact headings are `### Related Ticket`, `### Summary`,
  `### Steps to reproduce ` (trailing space in the source), and `### Checklist`
  (7 boxes: target `develop` by default; brief summary; repro/verify steps;
  screenshots/video; integration tests for bugs/features; SCSS refactor; CI
  green). Footer links the `develop` `CONTRIBUTING.md`.
- The dominant real body is not the template: `## What` → `## Why` → `## How`.
  Tallies across 30: `## What` 20, `## Why` 20, `## How` 19, template
  `### Related Ticket` 5, `Closes #N` 16, any `#` token 25 (23 numeric refs),
  AI note 18, `AI-assisted-by:` trailer 12, any AI disclosure 19.
- Body length: mean 1,616 chars, median 1,270, range 163–9,082.
  Measured before/after beats adjectives — #12308: "94% of a 6.3 MB request"
  before, "382 KB" after.
- Link the issue explicitly: `python3 scripts/gh.py link-issue <ISSUE> <PR>`
  after creating or editing the PR. `.serena/memories/workflow/creating-prs.md`
  says not to rely on `Closes #NNNN` in the body (human context only). Use
  `Closes #N`, `Relates to #N` or `Taiga #N` in the body as well.
- For a no-squash merge, open the body with `> **Merge:** do not squash; each
  commit is self-contained.` (`.serena/memories/workflow/creating-prs.md`).
- AI disclosure forms: `**Note:** This PR was created with AI assistance.`
  (18 bodies) and `AI-assisted-by: <bare-model-name>` (12). Examples:
  `AI-assisted-by: space-bunny` (#12308), `AI-assisted-by: claude-opus-5-5`
  (#12528, #13120 and 6 more), `AI-assisted-by: deepseek-v4.1-flash`
  (#13144), `AI-assisted-by: inkling-2-small-free` (#13099).
  `Co-authored-by:` is for humans only.
- No `#### Manual testing` section was found in the template (contrast with
  the storybook class in `docs/oss-playbook.md` §7).

## Review dynamics and the AI reviewer

- #13027 (pabloalba → niwinz, 2026-11-17): a structured "### Blocking /
  Should fix (M1–M9) / Nits" review ending "*Reviewed with AI assistance.*";
  the author replied point by point with fix SHA `c1878bda19`, pushed back on
  M8 with reasoning, and the PR merged the same day.
- #12308 (niwinz, self-merged): `hirunatan` left an inline nit; niwinz replied
  "Reworded: the docstring now describes what the flag does to the change
  instead of listing its current callers. Fixed in the first commit of the
  branch." A separate comment says "The AI has detected some more tests that
  should be good to add. Anyway, this PR could be merged now and the tests
  added later in other one."
- #12957: 4 threads, all resolved; "This function should have a docstring
  explaining its intent. Perhaps it also have unit tests specific for it".
- #12528: 2 threads, 1 unresolved at merge — "I'm not clearly understand
  this change"; "not uuid but string uuid can be fixed by coercing them,
  maybe it is a better aproach". The fix coerces ids with `uuid/coerce`,
  not just a rename.
- #13099: 6 threads, all resolved, niwinz replied "fixed" to all six.
- #13102: "Is this accurate? , shouldn't we say the data moved to file_data
  (and that file.data / file_change.data are read-only leftovers)" → "fixed".
- #12939 (12 threads, all 12 unresolved at merge): `alvorithm` wrote
  "I won't block on it. I'll fix it right after the merge, with a test."
  Unresolved threads are acceptable only with that explicit non-blocking
  commitment and a follow-up.
- #13068 (external): `madalenapmelo-kp` welcomed the contributor, niwinz
  "Created the missing issue for this PR", EvaMarco confirmed the fix and
  test and merged. No recorded reviews on this PR.
- Ten full threads were read verbatim: #12308, #12957, #12528, #13099,
  #13102, #12939, #13027, #13068, #13129, #12947.

## Contribution scope — read before picking an issue

- No `/claim` bot was found (UNVERIFIED absence). `/take` is used by
  contributors (#12320). The grant is human and explicit:
  "Ok @mgr-punith ! go ahead! Thank you!" (#12812), "Sure, go ahead and
  pick it up. Thanks!" (#11549), "please take it :)" (#12938),
  "Nobody is working on it, so it's yours" (#12618), "Would you like to
  open a PR for it? If you do, please link it here." (#12648), "Feel free
  to pick it up." (#12500).
- `needs triage` or `internal` issues are closed to contributions until a
  maintainer confirms in the issue; `good first issue` alone is not a grant.
- An owning issue is required: #12846 was closed with "This requires an
  issue and should target `staging-2.19.x`".
- Milestone on the PR and on every issue it closes (Hard gates 2–3).

## What separates accepted from churn-prone

**Kills:**

- #12846 — no owning issue, wrong target branch.
- #12765 — closed as a duplicate of #12629; the welcome bot also warns that
  unreviewed AI-assisted PRs "may be closed without detailed review".
- #9488 — `Alotor` required TS types in
  `plugins/libs/plugin-types/index.d.ts` + `plugins/CHANGELOG.md`, widening
  the schema with `[:or ...]` instead of removing validation, renaming
  `resolve-token-set-name` → `resolve-token-set` returning a set, dropping
  the plain-object fallback, removing the `/CHANGES.md` entry, and
  "squash the commits with the same message". It landed only after rework
  as #10503 (merged 2026-07-02T11:32:17Z; #9488 closed 12:33:12Z).
- #11536 — closed 2026-09-24T15:29:58Z; the same-titled #11913 merged
  16:17:07Z (replacement inferred from title and timing).
- #12994, #13033, #12191 — closed unmerged; exact reasons UNVERIFIED
  (not captured). #12191's author is niwinz (staff filtered as CONTRIBUTOR).

**Passes:** a `## What`/`## Why`/`## How` body with measured numbers, an
explicit issue link, honest AI disclosure, a `fixed` reply and fix commit for
every thread, coercion rather than renaming when asked, a named non-blocking
follow-up when threads stay open (#12939), and squashing when asked (#9488).

## MCP-specific conventions (issue #13134)

Addendum from the sparse clone at `~/Desktop/penpot`, HEAD
`fd785b8246d41e399911a36cfd0f2d53c0500a8f`, read with `git show HEAD:<path>`;
the rest of this file came from GitHub reads only. No clone or repo was changed.

### Where the required checks live

- `GET /repos/penpot/penpot/branches/develop/protection` is 404, but
  `gh api repos/penpot/penpot/rulesets` shows two active rulesets (finding that
  sharpens Hard gates 4):
  - `1593584` "General protection" covers `main`, `staging`, `test`, `develop`:
    `required_approving_review_count: 0`, no code-owner review, no last-push
    approval, `required_review_thread_resolution: false`,
    `require_extra_approval_for_unattributed_changes: true`, merge methods
    merge/squash/rebase.
  - `14875327` "Require CI to pass before merging" covers `develop`,
    `staging`, `main`; its only required status checks are `Require Milestone`
    and `Require Milestones on Linked Issues`
    (`strict_required_status_checks_policy: false`).
- The many green checks observed on merged heads (Backend, Frontend,
  Integration 1–4, `Check Commit Message`, `Require Milestone`, etc.) are not
  in that required list. The PR template's "Check CI passes successfully" is
  still an author responsibility.

### MCP CI and local commands

- `.github/workflows/tests-mcp.yml`: workflow `CI: MCP`, job `Test MCP`, runs
  on `pull_request` opened/synchronize/ready_for_review and on `push`, bases
  `develop`/`staging`/`main`, paths `mcp/**`. It is skipped for drafts
  (`if: ${{ !github.event.pull_request.draft }}`), so a draft gets no MCP CI
  signal. Runner `penpot-extended-runner`, container `penpotapp/devenv:latest`.
- All steps use `working-directory: ./mcp`: `./scripts/setup`,
  `pnpm run fmt:check`, `pnpm -r run build`, `pnpm -r run types:check`,
  `pnpm run test`.
- `mcp/package.json`: `fmt`/`fmt:check` = `prettier --write|check packages/`;
  Node `>=20.20.2`.
- `mcp/packages/server/package.json`: `test` =
  `tsx --test "src/**/*.test.ts"`; `types:check` = `tsc --noEmit`; `build` =
  `pnpm run build:server && node ./scripts/copy-resources.js`; `build:types`
  = `tsc --emitDeclarationOnly --outDir dist`; `test:integration:export-sema`
  needs external services.
- A draft skips `commit-checker.yml` too, so do not use draft state to hide a
  failing commit subject.

### MCP error-result convention in current `develop`

- `mcp/packages/server/src/ToolResponse.ts:105-107`:
  `export class ErrorResponse extends TextResponse { readonly isError = true as const; }`.
- `mcp/packages/server/src/Tool.ts:79` returns `new ErrorResponse(...)` on task
  failure; the tool logs failures and wraps results with
  `RollbackNotices.withNotice`.
- `Feedback.test.ts:152` asserts `result.isError === true`;
  `PenpotMcpServer.http.test.ts:141` asserts `true` and `:155` asserts
  `undefined`.
- A test for #13134 should assert `isError === true` on an explicit
  `success: false` plugin reply and fail against the pre-fix code.

### MCP PR threads (verbatim, REST `issues/<N>/comments` and
`pulls/<N>/reviews`; inline `pulls/<N>/comments` was empty on all sampled PRs)

- #12450 (fork `GitNimay/penpot`, base `develop`, merged): `opcode81` wrote
  "Configuring the limit via an environment variable is fine, though I think
  it could just as well be a constant in the code." The author deferred, then
  `niwinz`: "I consider it is ok to have in the env var." Maintainer choice on
  a small implementation detail wins without blocking merge.
- #12009 (fork `robertkodra/penpot`, base `staging`, merged): `opcode81` said
  "the proper fix for this is not to relax the comparison but to ensure that a
  new npm release of the MCP package is (automatically) published alongside
  every Penpot release", then `niwinz`: "I think we can merge it independently
  of the final solution. The patch should be safe to ignore." A narrower patch
  can land while the root fix is owned by maintainers.
- #9288 (fork `ai-mountain`, base `develop`, closed 2026-06-01): `niwinz`
  questioned the premise, "I'm not clearly understand the issue", and later:
  "Fixed that inconsistencies on main … I think this PR is no longer make
  sense." A fix for a misunderstood root cause is closed even after rework.
- #12010 (fork `robertkodra`, base `staging`, closed 2026-10-02): `opcode81`:
  "PR #11927 rewrites the multi-instance task handling, so this fix for the
  old handling will no longer be required", plus a user-error diagnosis;
  `niwinz`: "ok, so i consider closing and waiting the proper fix is the way
  to go." Check for an internal rewrite before investing in a fix.
- #11989 (fork `Cleudeir`, base `develop`, closed 2026-09-30): `Alotor`:
  "thanks for your the contribution, but we're handling this internally. We
  have already a WIP branch https://github.com/penpot/penpot/pull/11927".
- Fork authors on #12009 and #12010 both reported "I couldn't request
  reviewers directly from a fork"; #12010 also said "I couldn't link the
  issue either". Use the documented CLI link path instead of the fork UI.

### Issue #13134 specifically

- `gh api repos/penpot/penpot/issues/13134` (2026-11-19): open, label
  `needs triage`, no milestone, no assignee; reproduction is on
  `penpotapp/mcp:2.19.2` and needs no design file or document mutation.
- Two sources disagree on the label: the contributing guide says PRs attached
  to `needs triage` issues are autorejected (`docs/contributing-guide/code-contributions/index.njk:21`),
  while Hard gates 5 above records `auto-label.yml` applying that label to new
  PRs. Get explicit maintainer confirmation in #13134 before opening the PR.
- Verified 2026-11-19 against penpot `develop` HEAD with
  `gh api repos/penpot/penpot/contents/mcp/packages/server/src/ToolResponse.ts?ref=develop`:
  no `ErrorResponse` there; base `fd785b8` has only `TextResponse` and
  `Tool.ts:79` returns it without `isError`. The class exists only on our
  fork branch `issue-13134`. The fix is still needed.

## Checklist for our PR

1. Find the owning issue and get an explicit maintainer go-ahead before
   coding; `needs triage`/`internal` issues are not open for claims.
2. Target `develop` by default but confirm: `staging` was the observed
   majority (15/30); a wrong target kills (#12846).
3. Title `:emoji: Imperative subject` (≤80 chars, no period) from the
   documented emoji set; it becomes the squash subject.
4. Body `## What` → `## Why` → `## How`, with `Closes #N`, measured
   before/after numbers, and `python3 scripts/gh.py link-issue <ISSUE>
   <PR>` for an explicit link.
5. Commit as `:emoji: <subject>` + blank line + 80-char-wrapped body; run
   `./scripts/check-commit`; set local identity to `stussysenik` /
   `35629779+stussysenik@users.noreply.github.com` before the first commit.
6. Add `Signed-off-by: stussysenik
   <35629779+stussysenik@users.noreply.github.com>` via `git commit -s`
   (mandatory even though no CI gate was found).
7. Disclose AI use: `**Note:** This PR was created with AI assistance.`
   and/or `AI-assisted-by: <bare-model-name>`; never an AI name in
   `Co-authored-by:`; human-review the output first.
8. Ensure a milestone on the PR and on every issue it closes; leave the
   auto-applied `needs triage` label alone.
9. Resolve every review thread with a fix and a `fixed` reply; coerce types
   instead of renaming; an open thread is acceptable only with a named
   non-blocking follow-up (#12939).
10. Squash when asked (#9488); for a no-squash merge open the body with
    `> **Merge:** do not squash; each commit is self-contained.`
11. Include screenshots/video for visual work and the template's SCSS and
    integration-test boxes where applicable; keep one concern per PR.
12. Confirm #13134 is not already fixed on the exact target branch:
    `develop` at `fd785b8` already has `ErrorResponse` and `isError: true`.
13. Reproduce the missing `isError` on `penpotapp/mcp:2.19.2` and add a focused
    test that asserts `true` on an explicit `success: false` reply and fails
    against the old code.
14. Before pushing, run all five MCP commands from `./mcp`:
    `./scripts/setup`, `pnpm run fmt:check`, `pnpm -r run build`,
    `pnpm -r run types:check`, `pnpm run test`. Keep the PR non-draft so
    `Test MCP` runs.
15. Give the PR a milestone and the linked issue a milestone; the two ruleset
    required checks are `Require Milestone` and
    `Require Milestones on Linked Issues`.

## Evidence and gaps

Read-only commands (authenticated `gh`, no clone, no writes):

```bash
gh auth status
gh api rate_limit --jq '.resources.core'
gh api repos/penpot/penpot --jq '{default_branch, full_name, pushed_at}'
gh api repos/penpot/penpot/contents --jq '.[].name'
gh api repos/penpot/penpot/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.github/PULL_REQUEST_TEMPLATE.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.serena/memories/workflow/creating-prs.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.github/workflows/<NAME>.yml --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/scripts/check-commit --jq '.content' | base64 -d
gh api repos/penpot/penpot/branches/develop/protection          # 404
gh api "repos/penpot/penpot/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..N>"
gh api repos/penpot/penpot/pulls/<N>
gh api "repos/penpot/penpot/commits/<SHA>/check-runs?per_page=100"
gh api "repos/penpot/penpot/issues/<N>/comments?per_page=100"
gh api graphql -f query='query($n:Int!){repository(owner:"penpot",name:"penpot"){pullRequest(number:$n){reviewThreads(first:100){nodes{isResolved comments(first:20){nodes{body author{login} createdAt}}}}}}}' -F n=<N>
```

- `gh pr list --json authorAssociation` is invalid; use REST
  `author_association` on `/pulls` (same correction as
  `docs/vercel-ai-pr-conventions.md`).
- First 100 closed PRs: 97 merged, 69 merged community (68 CONTRIBUTOR,
  1 NONE); the 30 mined are the most recent by `merged_at`.
- Source gaps: off-repo CoC text not fetched; close reasons for #12994,
  #13033, #12191 not captured; DCO and CLA CI enforcement UNVERIFIED
  (no check found); no `/claim` bot found; no `#### Manual testing`
  convention found.
- `CODE_OF_CONDUCT.md` is a pointer to
  `https://help.penpot.app/contributing-guide/coc/`; the full text is off-repo
  and was not fetched.
- Addendum sources (read-only, same clone): `git rev-parse HEAD`,
  `git show HEAD:<path>` for `CONTRIBUTING.md`, `tests-mcp.yml`,
  `mcp/package.json`, `mcp/packages/server/package.json`, `Tool.ts`,
  `ToolResponse.ts`, the two test files and `creating-prs.md`; plus
  `gh api repos/penpot/penpot/rulesets`, `rulesets/<ID>`,
  `issues/13134`, `pulls/<N>/reviews`, `issues/<N>/comments` and
  `commits/<MERGE_SHA>/check-runs` for #12450, #12009, #13068, #12943,
  #12873, #12988, #10158, #9288, #12010 and #11989.
- All GitHub reads went through the authenticated `gh` CLI; no web search,
  clone, PR, issue, comment or push. Only this file was written in the repo.
