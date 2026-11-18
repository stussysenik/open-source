# langfuse/langfuse — outside-contributor PR conventions

Date: 2026-11-18 (UTC). Research window: merged PRs `2026-11-18T07:50:05Z` → `2026-11-18T15:48:43Z`.
Method: read-only `gh api` / `gh` CLI, authenticated as `stussysenik` (scopes `repo`, `workflow`, `read:org`, `gist`). No repo was modified; no PR/issue/comment opened; no installs run.

---

## 1. Exact written requirements

### 1.1 `CONTRIBUTING.md` (root; fetched via contents API)

- _"Before making any significant changes, please open an issue. Discussing your proposed changes ahead of time will make the contribution process smooth for everyone. Changes that were not discussed in an issue may be rejected."_
- _"Four checks gate every pull request and are cheaper to run before you open it than to discover in CI:"_
  - `pnpm run lint` — _"eslint; every package runs with `--max-warnings 0`, so a warning fails"_
  - `pnpm tc` — typecheck all packages
  - `pnpm exec knip` — unused files, exports and dependencies
  - `pnpm run test` — needs a live instance; tests _"write/delete real data from the database"_
- Cached-check caveat: _"`lint` and `typecheck` are cached, so a pass can be a replay of an earlier run. Read turbo's `Cached:` line as well as its `Tasks:` line, and re-run with `pnpm exec turbo run lint --force` if you need to be sure it executed."_
- Visual changes: _"open the affected screen in a browser and check it — every pull request gets a full preview deployment at `pr-<N>.preview.langfuse.com`."_
- Formatting: **Oxfmt**, `pnpm run format` / `pnpm run format:check`; 80-column lines; Oxfmt default Tailwind class sorting in `web`; extra `cn`/`clsx` helper sorting is not enabled.
- Size: _"If a change is too large to review in one pull request, split it into a chained stack of small PRs rather than widening one."_
- Commits/merges: _"On the main branch, we adhere to the best practices of conventional commits. All pull requests and branches are squash-merged to maintain a clean and readable history."_
- Test setup: copy `.env.test.example` → `.env.test` for isolation (Postgres `langfuse_test`, Redis DB 1, ClickHouse shared `default`). Vitest in `web` (`test`, `test-client`) and `worker`.
- OpenAPI: if API changes, edit `fern/apis/**`, run `pnpm run openapi:export`, commit `web/public/generated/`; CI runs `pnpm run openapi:check` and fails on drift.
- CLA: _"When contributing to the Langfuse codebase, you need to agree to the Contributor License Agreement"_ (cla-assistant.io/langfuse/langfuse), once only; CLA bot reminds. If stuck, comment `/check-cla`; if still stuck, commit author header lacks GitHub email:
  `git config user.email "YOUR_GITHUB_EMAIL"` and `git rebase --exec "git commit --amend --no-edit --reset-author" origin/main`.
- License: MIT except `ee/`.

### 1.2 `.github/PULL_REQUEST_TEMPLATE.md` (exact structure)

- `## What does this PR do?` with the instruction: _"PR title must follow Conventional Commits, for example `feat(web): add trace filters` or `fix: handle empty dataset names`."_
- `Fixes # (issue)`; suggested Loom video for visual changes.
- `## Type of change` boxes: Bug fix / Chore / New feature / Breaking change / Refactor / This change requires a documentation update.
- `## Mandatory Tasks`: _"Make sure you have self-reviewed the code. A decent size PR without self-review might be rejected."_
- `## Checklist` covering: contributing guide, `pnpm run format`, comments in hard-to-understand areas, documentation, `pnpm run lint`, tests proving the fix, existing unit tests passing. (Template text is written in the negative — _"I haven't read the contributing guide"_ etc. — but merged PRs tick the boxes in the affirmative; see §2.3.)

### 1.3 `REVIEW.md` — the standard reviewers apply (selected team rules)

- _"Review new or worsened code. Do not require unrelated legacy cleanup. New violations of team rules must be fixed before merge, even without a bug."_
- _"One responsibility and abstraction level per function. The main export reads as a linear sequence of named calls."_
- _"Use `web/src/components/design-system/` primitives and their styling rules. Add variants instead of custom `className` values."_
- Cross-component CSS selectors are banned, including `[&_button]:…`, `[&_.child]:…`, `[&>button]:…`.
- _"No nested ternaries, including JSX."_ / _"Handle every switch variant explicitly."_
- Markdown prose and list items must not be hard-wrapped.
- Tests: _"A test earns its place only when it is fast, uses few or no mocks, and fails without the change it accompanies."_; flag bare `.rejects.toThrow()` and mock-call-only assertions; test components through Storybook; use `.clienttest.tsx` for frontend unit tests.
- API routes must return status codes matching the failure; assert on resulting HTTP status, not just message.
- Security: auth/RBAC on every changed path; `ph-no-capture` on customer data; performance claims need before/after measurement — _"Missing measurements require verification before merge, not an unsupported claim of safety or regression."_
- Findings are `Defect` / `Convention` / `Nit` (at most two Nits). Defects and Conventions **require a fix before merge unless a human explicitly accepts them**.

### 1.4 PR-gating workflows in `.github/workflows/`

| Workflow | Trigger | Gate it publishes |
|---|---|---|
| `pipeline.yml` (`CI/CD`) | `pull_request`, `push`, `merge_group`, `workflow_dispatch` | `all-ci-passed` roll-up + all matrix jobs (§4) |
| `validate-pr-title.yml` | `pull_request` types opened/edited/synchronize/reopened, branches `**` | `validate-pr-title`; `amannn/action-semantic-pull-request` v6.1.1; allowed types `feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert, security`; `requireScope: false`; ignores labels `bot`, `ignore-semantic-pull-request` |
| `cla-gate.yml` | `pull_request_target`, `merge_group`, `status` | commit status **`CLA gate`**; fails unless `license/cla` is `success` from CLA Assistant publisher id `2834609`; same-repo PRs whose authors all have write/maintain/admin are exempt |
| `cla-assistant.yml` | `issue_comment` exactly `/check-cla` | retriggers `cla-assistant.io/check/langfuse/langfuse` |
| `claude-code-security-review.yml` | `pull_request` opened/reopened/synchronize/ready_for_review | `Security review` — **skips drafts and forks** (`head.repo.full_name == github.repository`), `comment-pr: true`, `run-every-commit: true` |
| `claude-review-maintainer-prs.yml` | `pull_request` opened/ready_for_review | `comment` job posts `@claude review` only for same-repo, non-draft PRs by write/admin authors |
| `semgrep.yml` | `pull_request` | `Security scan` |
| `codeql.yml` | PR/push | `CodeQL`, `Analyze (javascript-typescript)`; can leave blocking threads (e.g. #18730) |
| `codespell.yml` | push / `pull_request` / `merge_group` | `Check for spelling errors` |
| `licencecheck.yml` | push / `pull_request` / `merge_group` | `license_check`, `rust_license_check` |
| `zizmor.yml` | push / `pull_request` / `merge_group` | `Check GitHub Actions security` |
| `openapi-export-check.yml` | `pull_request` + `push` | `OpenAPI Export Check` — fails on Fern/OpenAPI drift |
| `preview-build.yml` | `pull_request` opened/synchronize/reopened/labeled | AWS preview build; gated by `preview` label; same-repo only |
| `preview-autolabel.yml` | `pull_request` opened/reopened/synchronize | Applies `preview`, and `storybook` / `api-spec` / `ai-gateway-preview` from changed paths; **fork PRs explicitly skipped** |
| `label-cursor-prs.yml` | `pull_request` opened/edited/synchronize/reopened | `Apply cursor label` |

Non-blocking signal only: `Claude Code Review` (conclusion `neutral`), Cursor automation `Create Linear Issue for Community PRs`, Storybook preview, `notify-*` jobs.

**Branch protection nuance:** `GET /repos/langfuse/langfuse/branches/main/protection` returned **404** (no classic protection). Active rulesets: `default branch` id `15046987` (rules: `deletion`, `non_fast_forward` only — **no `required_status_checks` rule**), plus tag rulesets `*`/`v*`. Enforcement is therefore the `all-ci-passed` roll-up + CLA/title statuses + maintainer review, not a configured required-check list.

### 1.5 CLA / AI-assistance policy

- CLA is mandatory for every contributing author, signed once via cla-assistant; `license/cla` must be `success` and the newer `CLA gate` status mirrors it. `/check-cla` retriggers.
- No AI ban and no mandatory AI-disclosure sentence exists in `CONTRIBUTING.md` or the PR template. Agent use is documented as tooling: Codex Cloud setup, Cursor Cloud setup (`scripts/agents/*`), `.agents/AGENTS.md`.
- Cursor Cloud guidance: open a **same-repo reviewable PR (not a draft)**, apply the GitHub `cursor` label, test `pr-<N>.preview.langfuse.com`, use Linear branch names (`lfe-XXXX-short-title`), not a `cursor/` prefix, and post proof on the PR (screenshot/video/before-after), not only in chat.
- `.agents/AGENTS.md`: bot review threads (Claude, Greptile, Codex) must be resolved after a fix is pushed; skip only when sure the finding is wrong, and say so to the human; do not post `@claude review` again unasked.
- Observed attribution practice in bodies/commits: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`, `Co-authored-by: Claude Opus 5.5 <noreply@anthropic.com>`, and `<!-- CURSOR_AGENT_PR_BODY_BEGIN -->` markers. These are conventions, not enforced gates.

---

## 2. Evidence from the 30 most recently merged community PRs

Filter: `author_association == "CONTRIBUTOR"`, `user.type == "User"` (bots such as `cursor[bot]`, staff (`MEMBER`/`COLLABORATOR`) excluded), sorted by `merged_at` descending. All 30 head branches were **same-repo** (`langfuse/langfuse`), not forks.

### 2.1 Title shapes

- `type(scope): lowercase imperative description` — 30/30 match a conventional-commit type; 30/30 have a lowercase first word after the colon.
- Type mix: `fix` 12, `feat` 9, `chore` 5, `perf` 2, `docs` 2. Scope is optional (`chore:` appears) but common (`billing`, `topics`, `web`, `ci`, `mcp`, `ai-gateway`, `models`, `events`, `agents`, `annotation-queues`, `deps`, `prompts`).
- Squash commit on `main` = exact PR title + ` (#N)`; body = squashed PR body (verified on #20336, #20365, #20425).

### 2.2 Body shapes

| Feature | Count / 30 |
|---|---|
| `## What does this PR do?` | 16 |
| `## What changed` | 6 |
| `## Type of change` checkbox block (legacy template) | 15 |
| Auto-pinned `pr-<N>.preview.langfuse.com` link | 29 |
| Greptile summary comment embedded | 26 |
| `<!-- CURSOR_AGENT_PR_BODY_BEGIN -->` marker | 13 |
| `🤖 Generated with Claude Code` attribution | 4 |
| `Changeset` / `.changeset` mention | **0** |

Dominant body = pinned preview link → `## What does this PR do?` (or `## What changed`) → root cause / numbered bullets → tests & validation with exact commands and measured output → "No new test is appropriate" when true. Several bodies link stacked PRs (`Stacked on #20417`, `Rebased onto main <sha>`).

### 2.3 Changeset requirement

**None.** No `.changeset/` directory (404), no workflow mentions `changeset`, `CONTRIBUTING.md` mentions it 0 times, and 0/30 sampled bodies mention it. Releases are owned by `release-it`; `pnpm change check` only verifies root/web/worker version agreement. Do **not** add a changeset.

### 2.4 Labels, base, merge method, size

- Labels: `preview` 30/30, `storybook` 14, `cursor` 13, `ai-gateway-preview` 3, `topics-cleanup` 3, `topics-quality-push` 1. `preview`/`storybook`/`ai-gateway-preview` are auto-applied from changed paths; `cursor` is applied by workflow or author.
- Base branch: `main` 29/30. The exception, #20423, was stacked onto `cursor/gateway-spend-limits-37df`.
- Merge method: **30/30 squash** — every `merge_commit_sha` has exactly 1 parent.
- Size: median **4 files**, mean **10.0 files**, range 1–125; median **59.5** additions, mean **371.1**, range 1–8,307. One outlier (#20323, 125 files, +8,307/−762, 70 commits) pulls the means up. Commits per PR: 1–70.

| PR | files | +/− | commits | labels | title |
|---|---|---|---|---|---|
| 20336 | 4 | +114/−13 | 6 | storybook,preview,cursor | feat(billing): write Topics facet summaries to the billable_events ledger |
| 20365 | 3 | +18/−25 | 2 | preview,topics-quality-push | fix(topics): size each topic's radius from its own members only |
| 20441 | 4 | +9/−110 | 1 | storybook,preview,topics-cleanup | chore(topics): use one map wrapper for mobile and desktop |
| 20442 | 5 | +12/−16 | 1 | storybook,preview,topics-cleanup | chore(topics): name the scatter map stories and comments after the current view |
| 20437 | 12 | +65/−1202 | 2 | storybook,preview,topics-cleanup | chore(topics): remove the unreachable grid view |
| 20436 | 1 | +1/−1 | 1 | preview | perf(ci): pilot an eight-core lint runner |
| 20419 | 21 | +82/−4096 | 6 | storybook,preview | feat(topics): make Scatter the only scatter view |
| 20431 | 9 | +620/−71 | 2 | preview,cursor | fix(web): classify non-JSON tRPC gateway responses |
| 20266 | 1 | +3/−4 | 1 | preview | perf(ci): seed build caches on main pushes |
| 20300 | 32 | +119/−27 | 9 | preview,cursor | feat(models): add explicit scope column to model definitions |
| 20272 | 1 | +4/−1 | 1 | preview | fix(ci): include Storybook helper regressions |
| 20426 | 5 | +329/−364 | 3 | preview | chore(deps): bump @opentelemetry/instrumentation to 0.222.0 |
| 20332 | 4 | +7/−9 | 2 | preview,cursor | docs(agents): flag tests that only assert a mock was called |
| 20393 | 9 | +225/−107 | 8 | storybook,preview | fix(topics): one-line trace list header, open traces from the map, row height for summaries |
| 20391 | 2 | +3/−5 | 2 | storybook,preview,cursor | fix(web): align topics metric with the trace header metrics row |
| 20427 | 3 | +11/−13 | 2 | preview,cursor,ai-gateway-preview | fix(ai-gateway): list gateway api keys newest first |
| 20394 | 2 | +4/−1 | 2 | preview,cursor | docs(agents): own behavior a caller could wire wrong |
| 20425 | 6 | +150/−31 | 3 | preview | fix(mcp): reduce avoidable listObservations request errors |
| 20388 | 2 | +155/−3 | 3 | storybook,preview,cursor | feat(topics): explain new live maps and snapshots on map picker hover |
| 20390 | 1 | +2/−1 | 3 | storybook,preview,cursor | fix(topics): show a single arrow on the trace topics hover link |
| 20424 | 3 | +85/−3 | 1 | storybook,preview,cursor | feat(annotation-queues): sort queue list by name or creation time |
| 20323 | 125 | +8307/−762 | 70 | storybook,preview,cursor,ai-gateway-preview | feat(ai-gateway): per-key spend limits |
| 20420 | 1 | +3/−0 | 1 | preview | chore: add query AST code owner |
| 20423 | 6 | +75/−6 | 2 | preview,cursor,ai-gateway-preview | feat(ai-gateway): read the spend counter Redis password from LANGFUSE_AI_GATEWAY_REDIS_AUTH |
| 20418 | 6 | +83/−19 | 4 | preview,cursor | fix(mcp): clarify evaluator tool inputs and full-replace update semantics |
| 20417 | 11 | +359/−772 | 6 | preview | feat(topics): run Scatter (new) on the original map engine with the new design |
| 20204 | 2 | +54/−0 | 2 | preview | fix(prompts): cap resolved prompt size at 10M characters |
| 20384 | 4 | +203/−61 | 3 | preview | feat(mcp): serve the 2026-07-28 MCP protocol revision |
| 20399 | 2 | +6/−0 | 2 | storybook,preview | fix(web): combobox list opens from the trigger's left edge |
| 20398 | 14 | +26/−5 | 4 | storybook,preview | fix(web): list page headers match Tracing |

---

## 3. Verbatim review threads (short quotes)

### 3.1 Merged PRs (8 threads; all were `isResolved: true` before merge)

1. #20300, `claude`, migration: _"🔴 During a rolling deploy, users on old web pods get 500s when creating custom models."_ Reply: _"Fixed in 2e30fb1e66. The migration now adds a `BEFORE INSERT` trigger … Older web versions therefore keep creating models during a rolling deploy and after a rollback."_
2. #20300, `greptile-apps`, eslint rule: _"**Valid writes get lint warnings** The rule scans every argument, including write data, rather than just filters."_ Reply: _"Fixed in 86feed7f3f. The Prisma check now only inspects `where` values."_
3. #20323, `claude`, ClickHouse: _"🔴 Org members opening a key's spend limits run an unbounded ClickHouse scan for any LIFETIME limit. No measurements are given for the new query, which the review rules require before merge."_
4. #20323, `claude`, service: _"🟡 (optional) Convention: `list` adds nested ternaries, which REVIEW.md forbids ("No nested ternaries, including JSX")."_ Reply: _"Fixed in 63171bb6e6: the spend query moved behind a guard, and the two TOTAL branches moved into `readSpendFrom` and `totalBaselineUsd`."_
5. #20425, `greptile-apps`, test: _"**Capped pagination needs a test.** The updated test returns no observations, so it checks the notice but never exercises the new page boundary."_ Reply: _"Added a test that seeds 60 observations and follows the cursor with an `input` projection and `limit: 100`."_
6. #20336, `greptile-apps`, billing: _"**Paid model results go uncounted.** `insufficient_input` does not always mean the model was skipped."_
7. #20388, `claude`, design system: _"🔴 Convention: the new disabled-reason box in the create preview is a hand-styled yellow div, not a design-system warning primitive."_ Reply: _"Fixed in cd95789c71: the notice now renders through `Alert` with `variant="warning"`."_
8. #20332, `bezbac` (human) on a docs rule: _"This can be a linting rule"_ → author: _"Leaving this as review guidance. A lint on the matcher itself would also flag tests that check arguments or an outcome."_

### 3.2 Closed-unmerged PRs (4 PRs; unresolved threads are the discriminator)

- #16500 (fork `chelsealong/langfuse`), 7 threads, 3 `isResolved: false`. Human reviewer `marksalpeter`: _"I will close this PR for now. Thanks again for pinpointing this issue."_ Author had written: _"Leaving both open rather than shipping a fix I can't actually verify closes the gap"_. Remaining 🔴: _"After a webhook-enqueue failure, the following retry can send a real duplicate webhook that the base branch never sent"_.
- #18730, 12 threads, 1 unresolved — `github-advanced-security`: _"## CodeQL / Use of password hash with insufficient computational effort"_. Author close reason: _"closed as already partially done (differently)"_.
- #18178, 7 threads, **all 7 unresolved**, e.g. _"Users hitting a genuinely missing/deleted trace on the v4 events read path can get a 'Waiting for trace' spinner that never resolves to the not-found page."_
- #20343, 8 threads, **all 8 unresolved**, e.g. _"**Cluster clicks cannot select topics**"_; closed 1 day later.
- #15921 (fork `Diwak4r/langfuse`): CLAassistant posted `not_signed` twice; maintainer `hassiebp`: _"Closed as not fixing an actual issue"_.
- #17876 (fork `chelsealong/langfuse`): maintainer `nimarb`: _"closing this as fixed / CLA cannot be signed. please re-open if still relevant. thank you!"_

### 3.3 What kills vs. what passes

**Kills:** unresolved P1/🔴 threads at close; unmeasured performance claims; security/RBAC/tenant-isolation defects; auth regressions; a fix the author cannot verify; no prior issue (maintainer: _"not fixing an actual issue"_); `license/cla` pending or un-signable; PR left quiet until the preview is torn down (_"Preview environment torn down after **2 days** of inactivity … Re-add the `preview` label to redeploy."_); scope too large for review.

**Passes:** every bot **and** human thread resolved before merge, with a fix commit SHA in the reply; changing code rather than arguing; adding the one focused test the reviewer named; using design-system variants instead of custom CSS; narrowing a rule so it stops flagging valid cases; measured before/after numbers; explicit maintainer acceptance when a finding is declined (e.g. #20425: _"Keeping the 15-day validation window as is, by maintainer decision."_). Deferring a 🟡 nit as a follow-up is acceptable if the thread is resolved and the trade-off is stated (#20417: _"Will be covered as potential follow-up"_).

---

## 4. Checks that block merge + fork caveats

### 4.1 Blocking check names (observed on merged PR head SHAs and on failures)

`all-ci-passed` (the roll-up), `lint`, `typecheck and native checks`, `knip`, `format-check`, `tests-ai-gateway`, `tests-eslint-plugin`, `tests-in-app-agent-sandbox-runtime`, `tests-storybook`, `build-storybook`, `tests-shared`, `tests-web (node24, pg15, mode, otel-worker-shadow=true)` and `mode-azure`/`mode-redis-cluster` matrix variants, `tests-web-client`, `tests-worker (node24, pg15, mode)` and variants, `test-worker-llm-connections (node24, pg15)`, `test-ai-gateway-e2e`, `e2e-tests`, `e2e-server-tests`, `test-docker-build (web)`, `test-docker-build (worker)`, `tests-fips (web)`, `tests-fips (worker)`, `llm-connections-filter`, `Security review`, `Security scan`, `CodeQL` / `Analyze (javascript-typescript)`, `Check for spelling errors`, `Check GitHub Actions security`, `license_check`, `rust_license_check`, `OpenAPI Export Check`, `validate-pr-title`, `CLA gate`, `license/cla`, `Apply cursor label`.

`scripts/ci/merge-gate.mjs` names the 18 `requiredJobs` behind `all-ci-passed`: `lint, typecheck, knip, format-check, tests-ai-gateway, tests-eslint-plugin, tests-in-app-agent-sandbox-runtime, tests-storybook, build-storybook, tests-shared, tests-web, tests-web-client, tests-worker, test-worker-llm-connections, test-ai-gateway-e2e, e2e-tests, test-docker-build, e2e-server-tests`.

Concrete failures: PR #19722 (title literally `delete`) has `validate-pr-title: failure` **and** `all-ci-passed: failure`. PR #15921 has `license/cla: pending`.

### 4.2 Fork caveats

- `CI_CACHE_ALLOWED: ${{ github.event_name != 'pull_request' || github.event.pull_request.head.repo.full_name == github.repository }}` — **fork PRs run cache-cold** (`pipeline.yml:36-43`).
- `merge-gate.mjs`: `if (event === "pull_request" && fork) allowedSkips.add("test-ai-gateway-e2e")` — that one job may be skipped on forks; it is not a free pass on the other 17.
- Secrets are unavailable on forks: `SECRETS_EXPECTED` is false, and Registry1 image builds fall back to public UBI9 (`pipeline.yml:740-763`). Secret-bearing LLM-connection jobs are cache-cold.
- `Security review` and the `@claude review` comment job **skip forks**; `Claude Code Review` is `neutral` anyway. Fork PRs get no AI review safety net.
- `preview-autolabel.yml` explicitly logs _"Fork PR; auto-label is limited to same-repo branches."_ — no automatic `preview`/`storybook` labels, hence no AWS preview or Storybook preview unless manually arranged.
- CLA is **not** waived on forks; same-repo exemption in `cla-gate.yml` requires every author/permitted committer to have write/maintain/admin.
- All 30 sampled merged PRs were same-repo. A fork PR is a materially different CI path: expect less automation and no preview URL, so verify locally and say so in the body.

---

## 5. Contributor checklist (before opening the PR)

1. Open or find the owning issue first; significant changes without one may be rejected.
2. Sign the CLA; confirm `license/cla` and `CLA gate` are green (comment `/check-cla` to retrigger, fix commit author email if still stuck).
3. Title as `type(scope): lowercase imperative` from the allowed types; no non-conventional title (e.g. `delete` fails CI).
4. Fill every template section: `## What does this PR do?`, `Fixes #N`, type box, self-review confirmation, and ticked affirmative checklist items.
5. Do not add a changeset; no changeset tooling exists.
6. Run all four gates and quote output: `pnpm run lint` (warnings fail), `pnpm tc`, `pnpm exec knip`, `pnpm run test`; use `pnpm exec turbo run lint --force` to rule out replayed cache.
7. Run `pnpm run format:check`; keep Oxfmt's 80 columns. Add no new tests unless a behavior change is untested; if added, make it fail without the fix.
8. For visual changes, check the screen in a browser and post proof on the PR; expect `pr-<N>.preview.langfuse.com` only on same-repo PRs.
9. For API changes, update `fern/apis/**`, run `pnpm run openapi:export`, commit `web/public/generated/`.
10. Keep it small; split into a stacked series of small PRs instead of one large one, and state the stack base in the body.
11. If using Cursor/Claude/Codex, follow attribution practice, label `cursor` for Cursor Cloud, post proof on the PR, and resolve every bot thread after fixing.
12. After push, resolve every review thread (fix or reasoned, human-accepted skip); leave **zero** unresolved 🔴/P1 threads, since all sampled merged PRs had none.

---

## 6. Exact commands used (all read-only)

```bash
gh auth status
gh api rate_limit --jq '.resources.core'
gh api repos/langfuse/langfuse --jq '{default_branch, full_name, open_issues_count, license: .license.spdx_id, has_discussions, archived}'
gh api repos/langfuse/langfuse/contents --jq '.[].name'
gh api repos/langfuse/langfuse/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/contents/REVIEW.md --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/contents/.agents/AGENTS.md --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/contents/.github --jq '.[].name'
gh api repos/langfuse/langfuse/contents/.github/PULL_REQUEST_TEMPLATE.md --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/contents/.github/workflows --jq '.[].name'
gh api repos/langfuse/langfuse/contents/.github/workflows/<NAME>.yml --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/contents/scripts/ci/merge-gate.mjs --jq '.content' | base64 -d
gh api repos/langfuse/langfuse/branches/main/protection          # 404
gh api repos/langfuse/langfuse/rulesets
gh api repos/langfuse/langfuse/rulesets/15046987
gh api "repos/langfuse/langfuse/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..5>"
gh api repos/langfuse/langfuse/pulls/<N>
gh api "repos/langfuse/langfuse/commits/<SHA>/check-runs?per_page=100" --jq '[.check_runs[] | {name, conclusion, app: .app.slug}]'
gh api "repos/langfuse/langfuse/commits/<SHA>/status" --jq '[.statuses[] | {context, state, creator: .creator.login}]'
gh api repos/langfuse/langfuse/commits/<MERGE_SHA> --jq '{sha, message: .commit.message, parents: [.parents[].sha]}'
gh api "repos/langfuse/langfuse/issues/<N>/comments?per_page=100"
gh api graphql -f query='query($n:Int!){repository(owner:"langfuse",name:"langfuse"){pullRequest(number:$n){reviewThreads(first:100){nodes{isResolved isOutdated path comments(first:10){nodes{body author{login} createdAt}}}}}}}' -F n=<N>
```

PR lists were collected in Python via `subprocess.check_output(['gh','api',...])`, filtered on `merged_at != null`, `author_association == "CONTRIBUTOR"`, `user.type == "User"`, deduplicated by number, then sorted by `merged_at` descending. No files other than this report were written.
