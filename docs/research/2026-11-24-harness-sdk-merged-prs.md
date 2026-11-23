# strands-agents/harness-sdk merged PRs — raw evidence (2026-11-24)

Raw mining of the 30 most recently merged PRs in `strands-agents/harness-sdk`,
plus its contribution docs and workflow gates. This is the evidence behind
`docs/harness-sdk-conventions.md`. No clone, fork, PR, issue, comment, review or
push; all data came from read-only `gh api` / `gh graphql` calls on 2026-11-24.

## Sources

- `gh api repos/strands-agents/harness-sdk --jq '{default_branch, license, open_issues_count, pushed_at}'` → `main`, `Apache-2.0`, 1356 open issues, `pushed_at=2026-11-23T21:23:35Z`
- `gh api graphql` with 30 aliases `r1..r30`, each `repository.pullRequest(number:$n)` requesting `number, title, body, authorAssociation, createdAt, mergedAt, updatedAt, author, mergedBy, mergeCommit{parents{oid}}, additions, deletions, changedFiles, commits, baseRefName, headRefName, isCrossRepository, labels, reviews, comments, reviewThreads, statusCheckRollup` → `hsdk_pr_data.json` (~978 KB, saved outside the repo)
- `gh api "repos/strands-agents/harness-sdk/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..N>"` → merge window and PR list
- `gh api repos/strands-agents/harness-sdk/contents/<PATH> --jq .content | base64 -d` → `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `team/PR.md`, `team/AI_USAGE_POLICY.md`, `team/API_BAR_RAISING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`, `.github/CODEOWNERS`, `.github/labeler.yml`
- Same contents call for `.github/workflows/{pr-title,api-review-label,bot-pr-review-gate,auto-strands-review,strands-command,ci}.yml`
- `gh api repos/strands-agents/harness-sdk/pulls/<N>` for cross-checks of `additions/deletions/changed_files/merge_commit_sha`
- Saved inputs under `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/` with prefix `hsdk_`

**CLI deviations (source facts).** `gh pr list --json authorAssociation` fails
with `Unknown JSON field: "authorAssociation"`; association was taken from REST
`author_association` / GraphQL `authorAssociation`. GraphQL
`parents { nodes { oid } }` fails with `Field 'oid' doesn't exist on type
'CommitConnection'` in the old form; the working form is
`parents(first:3) { nodes { oid } }`. Neither failure affected the data set.

## Scope and judgment calls

- Window: merged `2026-11-20T05:21:45Z` → `2026-11-23T21:23:35Z`, 30 PRs:
  `6502 6507 6498 6497 6499 6500 6399 6494 6459 6486 6219 6398 6397 6450 6473
  6477 6478 6141 6088 6412 6386 6413 6401 6421 6428 6411 5699 6046 6391 5903`
  (newest merged first in the table below).
- Association: 15 `CONTRIBUTOR`, 11 `MEMBER`, 4 `COLLABORATOR`; no `BOT`
  association. `author_association` is the staff/community signal because
  `MEMBER` authors also open PRs from personal forks — association alone does
  not mark a staff self-merge.
- Origin: 27 cross-repository forks, 3 same-repository. The three same-repo PRs
  are `6473` (dependabot, base `main`), `6141` (nicolas-m-romero, base
  `agent-tasks/6067`, head `agent-tasks/6138`) and `5903` (kevin-orellana, base
  `main`).
- Base: `main` 29, `agent-tasks/6067` 1 (#6141). Confirm the target before
  opening: the task-branch base is the exception, not the rule.
- Merge method: all 30 merge commits have `parents.nodes | length == 1` →
  **squash merge** on every sampled PR.
- Turnaround (`mergedAt − createdAt`): median **7.5 h**, mean **71.1 h**, range
  **0.1 h** (#6500) to **504 h** (#5699). Long tail: #5903 333.4 h, #6141
  235 h, #6046 226.2 h, #6088 196.3 h, #6219 145.9 h, #6397/#6398 ~95 h.
- Title prefixes: `feat` 10, `fix` 9, `docs` 8, `test` 1, `ci` 1, `refactor` 1;
  0 nonconforming. Breaking-change `!:` on #6088 and #6386.
- Status rollup on merged heads: several `FAILURE` rollups are historical,
  not merge failures. `check-api-review-label` is FAILURE on 5 heads that also
  carry `api/needs-review` + `api/review-complete`; `2 Approvers for Bots` is
  FAILURE on 12 heads (bot-gated authors), and the same check names also have
  SUCCESS entries. Named FAILURE contexts observed: `CI Gate` 1,
  `check-api-review-label` 5, `2 Approvers for Bots` 12, `Run integration tests -
  Python 3.10 - all` 1, `Run integration tests` 1. Treat a stale rollup as a
  context, not a verdict.
- Human Overview in the PR body: 18 filled, 9 empty (`6502 6507 6498 6219 6477
  6088 6046 6391 5903`), 3 without the section (`6500 6473 6411`). The empty
  field is an observed rule/practice gap, not an enforced gate — several empty
  ones merged. It is still called out by human reviewers (#5699, #6399).

## Per-PR table (all 30, newest merged first)

`h` = `mergedAt − createdAt` in hours. `+/−/files` = additions / deletions /
changed files. `#labels` is the REST/GraphQL label count. `rev/th` is review
submissions / review threads. `mergedBy` is the GraphQL `mergedBy.login`, which
can equal the author on same-repo PRs.

| PR | Title | Author (association, origin) | Opened→Merged | h | +/−/files | #labels | rev/th | mergedBy |
|---|---|---|---|---|---|---|---|---|
| [#6502](https://github.com/strands-agents/harness-sdk/pull/6502) | fix(context): replay the summary with the tools the agent's last call sent (python) | lizradway (MEMBER, fork) | 11-23→11-23 | 0.8 | +117/−4/6 | 6 | 1/0 | lizradway |
| [#6507](https://github.com/strands-agents/harness-sdk/pull/6507) | test(harness): drop the dated OpenAI id from the SDK parity tests, with a TODO | JackYPCOnline (CONTRIBUTOR, fork) | 11-23→11-23 | 0.2 | +3/−2/3 | 5 | 4/1 | JackYPCOnline |
| [#6498](https://github.com/strands-agents/harness-sdk/pull/6498) | feat(context): accept float shares like 0.7 for context_utilization (python) | liramon2 (CONTRIBUTOR, fork) | 11-23→11-23 | 1.5 | +69/−38/3 | 7 | 7/2 | liramon2 |
| [#6497](https://github.com/strands-agents/harness-sdk/pull/6497) | fix(model-info): resolve OpenAI dated snapshot ids to their model | JackYPCOnline (CONTRIBUTOR, fork) | 11-23→11-23 | 1.0 | +29/−7/9 | 3 | 4/2 | JackYPCOnline |
| [#6499](https://github.com/strands-agents/harness-sdk/pull/6499) | fix(site): show both Nov 23 launch posts in the homepage banner | zastrowm (MEMBER, fork) | 11-23→11-23 | 0.3 | +173/−17/8 | 3 | 7/3 | zastrowm |
| [#6500](https://github.com/strands-agents/harness-sdk/pull/6500) | docs(blog): drop the preview wording from the Box CLI post | zastrowm (MEMBER, fork) | 11-23→11-23 | 0.1 | +1/−1/1 | 4 | 1/0 | zastrowm |
| [#6399](https://github.com/strands-agents/harness-sdk/pull/6399) | feat(cost): per-model usage and a plugin that streams cost estimates (python) | strandly-the-agent (COLLABORATOR, fork) | 11-19→11-23 | 93.2 | +1917/−28/28 | 10 | 28/10 | mkmeral |
| [#6494](https://github.com/strands-agents/harness-sdk/pull/6494) | docs(blog): introduce Strands Decider v2 open, calibrated system one models | Albertozhao (CONTRIBUTOR, fork) | 11-23→11-23 | 0.8 | +131/−0/6 | 3 | 10/10 | Albertozhao |
| [#6459](https://github.com/strands-agents/harness-sdk/pull/6459) | docs(blog): add the Strands Box CLI launch post | zastrowm (MEMBER, fork) | 11-22→11-23 | 41.0 | +206/−0/6 | 3 | 14/8 | zastrowm |
| [#6486](https://github.com/strands-agents/harness-sdk/pull/6486) | fix(site): prioritize the Box install command | tmoreton (CONTRIBUTOR, fork) | 11-23→11-23 | 1.4 | +86/−56/5 | 3 | 5/4 | tmoreton |
| [#6219](https://github.com/strands-agents/harness-sdk/pull/6219) | docs(evals): document typed rubric evaluator | mehtarac (MEMBER, fork) | 11-17→11-23 | 145.9 | +505/−3/4 | 2 | 4/3 | mehtarac |
| [#6398](https://github.com/strands-agents/harness-sdk/pull/6398) | docs(caching): add prompt caching overview page | jimbrub (CONTRIBUTOR, fork) | 11-19→11-23 | 94.4 | +203/−0/6 | 3 | 17/14 | jimbrub |
| [#6397](https://github.com/strands-agents/harness-sdk/pull/6397) | fix(litellm): place cache points through the litellm provider and stop sending rejected prompt_cache_key | jimbrub (CONTRIBUTOR, fork) | 11-19→11-23 | 95.0 | +1505/−103/9 | 5 | 38/13 | jimbrub |
| [#6450](https://github.com/strands-agents/harness-sdk/pull/6450) | docs(site): publish the Box CLI user guide | zastrowm (MEMBER, fork) | 11-21→11-23 | 60.6 | +131/−16/10 | 2 | 7/2 | zastrowm |
| [#6473](https://github.com/strands-agents/harness-sdk/pull/6473) | ci: bump astral-sh/setup-uv from 10.0.1 to 10.4.0 | dependabot (CONTRIBUTOR, same) | 11-23→11-23 | 8.8 | +3/−3/3 | 6 | 2/0 | JackYPCOnline |
| [#6477](https://github.com/strands-agents/harness-sdk/pull/6477) | docs(decision-models): add TypeSafe Jev, Decisions API, and SageMaker AI provider pages | mehtarac (MEMBER, fork) | 11-23→11-23 | 3.0 | +927/−3/12 | 3 | 7/3 | mehtarac |
| [#6478](https://github.com/strands-agents/harness-sdk/pull/6478) | feat(site): add standalone Box landing page | tmoreton (CONTRIBUTOR, fork) | 11-23→11-23 | 1.7 | +3048/−109/36 | 3 | 9/8 | tmoreton |
| [#6141](https://github.com/strands-agents/harness-sdk/pull/6141) | feat(decisions): add OpenAIDecisionModel for the OpenAI Decisions API (TypeScript) | nicolas-m-romero (CONTRIBUTOR, same) | 11-13→11-23 | 235.0 | +480/−5/12 | 7 | 32/15 | mehtarac |
| [#6088](https://github.com/strands-agents/harness-sdk/pull/6088) | refactor(harness)!: use the SDK's vended subagent tool | strandly-the-agent (COLLABORATOR, fork) | 11-12→11-20 | 196.3 | +528/−4200/23 | 6 | 23/5 | mkmeral |
| [#6412](https://github.com/strands-agents/harness-sdk/pull/6412) | feat(context): summarize with the agent's model instead of aux_model | jimbrub (CONTRIBUTOR, fork) | 11-20→11-20 | 6.2 | +46/−43/11 | 4 | 15/5 | jimbrub |
| [#6386](https://github.com/strands-agents/harness-sdk/pull/6386) | feat(context-manager)!: graduate out of experimental and rename stash to archive (TS) | lizradway (MEMBER, fork) | 11-19→11-20 | 29.6 | +980/−703/55 | 6 | 22/13 | lizradway |
| [#6413](https://github.com/strands-agents/harness-sdk/pull/6413) | feat(sandbox): stop running shell and python_repl commands on agent.cancel() | strandly-the-agent (COLLABORATOR, fork) | 11-20→11-20 | 4.5 | +556/−78/30 | 7 | 9/4 | mkmeral |
| [#6401](https://github.com/strands-agents/harness-sdk/pull/6401) | fix(test): fixed the integration tests | poshinchen (CONTRIBUTOR, fork) | 11-19→11-20 | 20.3 | +32/−7/4 | 4 | 6/2 | mkmeral |
| [#6421](https://github.com/strands-agents/harness-sdk/pull/6421) | fix: stop defaulting to Llama 3.2, which reached end of life on Bedrock | JackYPCOnline (CONTRIBUTOR, fork) | 11-20→11-20 | 2.1 | +30/−26/8 | 5 | 7/3 | JackYPCOnline |
| [#6428](https://github.com/strands-agents/harness-sdk/pull/6428) | feat(site): widen the docs content column to 55rem | zastrowm (MEMBER, fork) | 11-20→11-20 | 0.3 | +5/−3/2 | 3 | 2/0 | zastrowm |
| [#6411](https://github.com/strands-agents/harness-sdk/pull/6411) | fix(site): point Decider's hub Quickstart CTA at /quickstart/ | Unshure (MEMBER, fork) | 11-20→11-20 | 3.0 | +30/−22/5 | 3 | 6/2 | Unshure |
| [#5699](https://github.com/strands-agents/harness-sdk/pull/5699) | feat(context-manager): add dynamic tool loading | JackYPCOnline (CONTRIBUTOR, fork) | 10-30→11-20 | 504.0 | +2685/−108/49 | 8 | 38/30 | JackYPCOnline |
| [#6046](https://github.com/strands-agents/harness-sdk/pull/6046) | feat: add opt-in cancel_background_tasks / cancelBackgroundTasks to agent.cancel() | strandly-the-agent (COLLABORATOR, fork) | 11-11→11-20 | 226.2 | +943/−28/22 | 7 | 34/11 | mkmeral |
| [#6391](https://github.com/strands-agents/harness-sdk/pull/6391) | fix(context-manager): resolve removal spans by identity after awaiting (py + ts) | lizradway (MEMBER, fork) | 11-19→11-20 | 22.3 | +343/−18/8 | 5 | 6/4 | lizradway |
| [#5903](https://github.com/strands-agents/harness-sdk/pull/5903) | docs: pin Box website documentation to v0.2.4 | kevin-orellana (CONTRIBUTOR, same) | 11-06→11-20 | 333.4 | +1/−1/1 | 2 | 2/1 | kevin-orellana |

Merged-by over the 30: `JackYPCOnline` 5, `zastrowm` 5, `mkmeral` 5,
`lizradway` 3, `mehtarac` 3, `jimbrub` 3, `tmoreton` 2, `liramon2` 1,
`Albertozhao` 1, `Unshure` 1, `kevin-orellana` 1. Reviewers/approvers seen:
`mkmeral`, `jimbrub`, `strandly-the-agent`, `poshinchen`, `opieter-aws`,
`abhisheksp`, `pgrayy`, `gautamsirdeshmukh`, `Unshure`, `mehtarac`, `zastrowm`,
`lizradway`, `JackYPCOnline`; bots `github-actions`, `github-code-quality`,
`agent-of-mkmeral`. `CHANGES_REQUESTED` appears on #6498, #6397, #6386 and
#5699; all four still merged after rework.

Labels observed (source fact): `bug`, `enhancement`, `documentation`, `chore`,
`blog`, `dependencies`, `breaking change`, `area-*` (`area-context`,
`area-model`, `area-harness`, `area-middleware`, `area-decisions`, `area-async`,
`area-devx`, `area-catalog`, `area-server`, `area-agent`, `area-tool`,
`area-community`, `area-hooks`), `python`, `typescript`, `github_actions`,
`size/xs|s|m|l|xl`, `complexity/low|medium|high`, `api/needs-review`,
`api/review-complete`, `catalog: editorial-review`.

## Verbatim PR bodies (excerpts)

- #6399 body opens `**Requested by:** @mkmeral — the cost estimation feature
  itself: a plugin that injects cost estimates into the agent's stream as a
  native event, so users don't call a method for every result.` Then `##
  Human Overview` (filled, 38 words), `## Description` with a runnable code
  block, `## Public API Changes` listing every new symbol and its signature,
  and the line `The number is an estimate from list prices, not a bill. A model
  with no price makes the total None, never zero.`
- #6412 body: `Offload.summarize now defaults to the agent's own model instead
  of aux_model, so summaries can share the agent's prompt cache. Passing a
  model still works. The conversation manager is unchanged for backwards
  compatibility.` It carries `### Public API Changes` with a before/after code
  block and `### Risks`. The template's Human Overview comment is still in
  place but a human filled the line.
- #6046 body: `agent.cancel() stops the invocation but leaves background tasks
  running, and that stays the default.` It records `**Alternatives
  considered.** The API review weighed these against team/API_BAR_RAISING.md
  and rated the change *Minimal*:` followed by three named rejected options,
  then `**Use cases.**` and `**Idle-agent behaviour.**`
- #6502 body quantifies the bug: `(#6332 measured cacheRead 0 / cacheWrite
  5526, against cacheRead 5572 / cacheWrite 233 once the tools match)`.
  `## Documentation PR` says `None — internal behavior, no public API surface.`
  and `## Related Issues` says `Closes #6332`.
- #6088 body: `The harness carried its own ~800-line subagent in each language.
  ... This PR deletes both copies and wires the SDK tool instead. **The scope
  is harness-only.**` with `### Behaviour changes (all intended, flagged for
  review)` enumerating removed parameters, key renames and namespace changes.
- #5699 Human Overview (filled by the author after review): `I've reviewed this
  PR and follow up plan, tested against real Anthropic models, works as
  designed. Other models will be in separate PRs. Need BR on interface's
  naming.`

## Verbatim review threads

Ten PRs were read in full from `hsdk_review_dump.txt` (verbatim review bodies
plus inline comments): `6498 6397 5699 6141 6046 6399 6088 6459 6386 6494`.
All 450 lines of the dump were read.

- #5699, `strandly-the-agent` review body: `approve ready? The code is; the PR
  isn't mergeable yet.` It then lists four **process** blockers — API review
  label, empty Human Overview, a release-order gate and a red Python CI that
  also fails on `main` — with the note `My earlier findings are all resolved,
  so I'm not repeating them.` The reviewer ran the full TS suite (`213 files,
  6289 passed, 8 skipped`) and a Python suite (`8721 passed, 2 failed, 2
  errors`) and attributed the failures to the base branch, not the PR.
- #5699, earlier review: `@JackYPCOnline, here's my advice on the delta after
  #6055. The design holds up: I attacked session restore, switching models,
  references to removed tools, and protected tools, and all of them behaved.
  Before this leaves draft, I'd fix three 🟡 findings and settle two design
  questions. Nothing is 🔴.` It ends with a reading order for human reviewers
  and an appendix of five ⚪ non-blocking items.
- #5699, relayed maintainer decision: `this is @mkmeral's API review, relayed.
  **The API sign-off waits on three things; the main one is that this PR
  shouldn't merge on its own.**` — combine with #6021, restore original names,
  and count every tool in `toolCount`. It lists what is *accepted* as they are
  alongside the before-merge items.
- #6399, `agent-of-mkmeral`: `Verdict for @mkmeral as decision-maker: **code
  ready; 3 decisions pending**` after an adversarial pass (`usage_by_model`
  sums to `usage`, cache conventions, price resolution never raises, LiteLLM
  prefixes, Bedrock ids, save-and-reload, lint/types). Three pending decisions
  are API sign-off on the `provider_name` vocabulary, the AI usage policy
  (`Human Overview` empty, "every line" box unchecked), and catalog
  `maintainedBy: strands` confirmation.
- #6399, inline `github-actions`: `**Issue (Important, API)**: This adds a
  second provider vocabulary to a **stable** top-level type ... Please have the
  API reviewer sign off on the provider vocabulary explicitly.` Another inline
  flags a new `StopReason` union value added in Python only: `**Issue (Important,
  API / cross-SDK parity)** ... TS's StopReason has no limitCostUsd`.
- #6046, `strandly-the-agent`: `Changed approach in 8754521, on @mkmeral's
  call: a cancel shouldn't lead to another model call or another pass, and the
  fix belongs in the plugin, not the agent loop. The loop change from b9f21b1
  is reverted.` The reviewer then confirms parity (`That is the same in TS and
  Python, and from any thread`) and enumerates test assertions: `stop reason,
  the last message, zero deliveries, the model call count, and exactly one
  delivery on the next invoke.` Other comments on the same thread mark prior
  findings `No longer applies` / `Resolved at 8754521`.
- #6494, `Unshure` inline on `site/src/content/blog/introducing-strands-decider-v2.mdx`:
  `What does "strands chat" mean here?`
- #6397, `github-actions` inline on `strands-py/tests/strands/models/test_litellm.py`:
  `**Issue** (Important): This assertion passes for any non-empty list, so it
  doesn't check which message gets the point. ... **Suggestion**: Assert the
  full formatted messages in one equality`. Follow-up: `Thanks. The
  empty-tool-result test and the cache-point-ahead-of-the-tail test now use
  full equality. The new ... test is still written with projections; I left a
  separate inline note on it.` A later comment repeats the pattern: `That's the
  pattern the earlier thread moved away from. ... Use one equality on
  tru_messages.`

## Reviewer reflexes distilled from the threads

- Adversarial verification before approval: exact head SHAs (`c7e51ba2b`,
  `9e657f15e`, `b7b28d5c`, `8754521`), named test commands, pass/skip counts and
  saved log paths are cited in review bodies.
- Severity + status markers: 🔴 blocking, 🟡 should-fix, ⚪ non-blocking, ❓
  design question; `✅ What I checked` details; `↩️` / `No longer applies` /
  `Resolved at <SHA>` when a finding is superseded.
- Full-equality assertions over projections; a passing test that only checks a
  non-empty list or three separate projections is called out as false
  confidence.
- Cross-SDK parity (Python vs TypeScript names, enums and hook contracts) and
  explicit API review / `api/review-complete` sign-off are demanded for new or
  stable public surface.
- Reviewers withdraw a finding when the author shows better evidence, and defer
  API one-way-door calls to `mkmeral` (`on mkmeral's call`, relayed decisions).
- Non-code merge gates are normal: release order (a dependency merged to `main`
  but not in the latest tag), lockfile/`npm ci` freshness, a red check proven to
  fail on `main`, and the API label gate.

## Evidence and gaps

Read-only commands used (authenticated `gh`, no web search, no clone):

```bash
gh api repos/strands-agents/harness-sdk --jq '{default_branch,license,open_issues_count,pushed_at}'
gh api "repos/strands-agents/harness-sdk/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..N>"
gh api graphql -f query=@hsdk_pr_query.graphql   # 30 aliases, bodies/reviews/comments/threads/checks
gh api repos/strands-agents/harness-sdk/pulls/<N>
gh api repos/strands-agents/harness-sdk/contents/<PATH> --jq '.content' | base64 -d
```

- The 30-row table, title list, association/origin/base tallies and turnaround
  stats were generated from `hsdk_pr_data.json`; `hsdk_table.tsv` and
  `hsdk_mdtable.txt` are the intermediate forms.
- Merged-head status rollups are snapshots and can be stale; `FAILURE` on a
  merged head was read as historical context, not as a merge that failed its
  gates.
- Close reasons for unmerged / closed-unmerged PRs were not mined; this file
  covers merged PRs only. "What separates accepted from churn-prone" in the
  conventions file is inferred from merged evidence plus the repo's own docs,
  not from a sample of rejections.
- `CODE_OF_CONDUCT.md` points to the Amazon Open Source Code of Conduct; the
  off-repo text was not fetched. Security reports go to the AWS VDP via
  HackerOne or `aws-security@amazon.com`, not a public issue.
- No branch-protection / rulesets query was run, so the required-check list is
  derived from workflows observed on sampled heads, not from a settings read.
