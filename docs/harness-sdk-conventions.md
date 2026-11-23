# strands-agents/harness-sdk PR conventions

What `strands-agents/harness-sdk` expects for a community PR. Written
2026-11-24 from primary sources on GitHub (no clone, no PR, issue, comment,
review or push) and the 30 most recently merged PRs,
`2026-11-20T05:21:45Z` → `2026-11-23T21:23:35Z`. Read this before a clone,
code change or PR in `strands-agents/harness-sdk`. Our own rules live in
`docs/process.md` and `docs/oss-playbook.md`.

Every fact below comes from that mine or the repo's own docs; the raw evidence
is `docs/research/2026-11-24-harness-sdk-merged-prs.md`. Shape and depth mirror
`docs/penpot-conventions.md`.

Structural facts:

1. Repo: default branch `main`, `Apache-2.0`, 1356 open issues,
   `pushed_at=2026-11-23T21:23:35Z`.
2. Association across the 30: `CONTRIBUTOR` 15, `MEMBER` 11,
   `COLLABORATOR` 4, no `BOT`. Use REST `author_association` (GraphQL
   `authorAssociation`) as the staff/community signal — `MEMBER` authors also
   open PRs from personal forks, so association alone does not prove a
   staff self-merge.
3. Origin: 27 cross-repository forks, 3 same-repository (`6473` dependabot,
   `6141` nicolas-m-romero, `5903` kevin-orellana). A fork is the norm, not a
   restriction.
4. Base: `main` 29, `agent-tasks/6067` 1 (#6141). Confirm the target before
   opening; a task-branch base is the exception.
5. Merge method: **squash on 30/30** — every merge commit has exactly one
   parent. The PR title is therefore the commit subject that lands.
6. Title prefixes: `feat` 10, `fix` 9, `docs` 8, `test` 1, `ci` 1, `refactor`
   1; 0 nonconforming. Breaking-change `!:` on #6088 and #6386.
7. Turnaround (`mergedAt − createdAt`): median **7.5 h**, mean **71.1 h**,
   range **0.1 h** (#6500) to **504 h** (#5699). Long tail: #5903 333.4 h,
   #6141 235 h, #6046 226.2 h, #6088 196.3 h, #6219 145.9 h. Small PRs can
   merge in minutes; heavy API/review PRs take days.
8. Merged-by is spread across the maintainers (`JackYPCOnline`, `zastrowm`,
   `mkmeral` 5 each; `lizradway`, `mehtarac`, `jimbrub` 3 each), and on many
   PRs the author is also `mergedBy`. Self-merge by staff/senior contributors
   is normal.
9. Status rollups on merged heads contain stale `FAILURE` contexts:
   `check-api-review-label` on 5 heads that also carry
   `api/needs-review` + `api/review-complete`, `2 Approvers for Bots` on 12
   bot-gated heads, `CI Gate` 1, `Run integration tests - Python 3.10 - all`
   1, `Run integration tests` 1. The same check names also have SUCCESS
   entries. Read a red rollup as context, not as a failed merge.
10. No branch-protection / rulesets query was run (UNVERIFIED). The gates
    below are derived from workflow files on `main` and checks observed on
    sampled heads, not from a settings read.

## Hard gates (checked by workflows, not by taste)

1. `validate-pr-title` (`.github/workflows/pr-title.yml`): allowed types
   `feat fix docs blog style refactor perf test build ci chore revert design`;
   `requireScope: false`; `subjectPattern: ^[a-z].+$`; `ignoreLabels: bot,
   dependencies`. Scope is optional but the subject must start lowercase.
2. `check-api-review-label` (`api-review-label.yml`): any PR touching public
   API needs `api/needs-review`, and that requires `api/review-complete`
   before merge. The API bar (`team/API_BAR_RAISING.md`) grades changes
   minimal / moderate / substantial: minimal = PR review, moderate = an
   informal API reviewer, substantial = a meeting with ≥2 API reviewers;
   team consensus can substitute.
3. `2 Approvers for Bots` (`bot-pr-review-gate.yml`): PRs into `main` from
   bot/agent authors need 2 approvals from roles `maintain,admin`;
   `dependabot[bot]` is exempt. Authors are flagged by labels `bot`,
   `dependencies`, `automated`, `auto-generated`, `agent` or name patterns
   `/agent$/i`, `/-agent/i`, `/agent-/i` (e.g. `strandly-the-agent`,
   `agent-of-mkmeral`). This explains the 12 stale FAILURE contexts (fact 9).
4. `Trigger Strands Review` (`auto-strands-review.yml`): roles
   `triage,write,maintain,admin`; opt-out label `chaynabors`; manual trigger
   `/strands review`. The automated reviewer runs an adversarial pass and
   posts severity-tagged findings (see Review dynamics).
5. `CI Gate`, `Check access`, `Authorization Check`, `Dependency Review`,
   `Detect Changes`, `Analyze`, `Label: Area`, `Label: Language`,
   `Label: Type`, `Flag editorial catalog fields`, `codecov/patch` were all
   observed on sampled heads. `codecov/patch` gates on patch coverage;
   catalog changes additionally trigger editorial review.
6. One human approval is the observed norm for ordinary PRs, not a universal
   enforced gate: most merged PRs carry 1–2 human reviews, maintainers self-
   merge small changes, and bot reviews (`github-actions`,
   `github-code-quality`, `agent-of-mkmeral`) are not human approvals. The
   bot-author gate (rule 3) is the exception that does require two.
7. Exact test / lint commands are repo-side (Python `hatch run prepare` is
   named in the PR template; the TS suite was run directly by reviewers,
   e.g. `213 files, 6289 passed, 8 skipped`). Formal verification on the
   exact pushed tree is required by our own gate (`docs/process.md`).
8. `CHANGES_REQUESTED` does not block merge: #6498, #6397, #6386 and #5699
   all carry it and merged after rework. Resolve the finding or get the
   decision-maker to overrule it; do not leave it unanswered.

## Title convention

- `<type>(<scope>): <lowercase subject>` — scope optional
   (`requireScope: false`), subject must match `^[a-z].+$` (no uppercase
   first letter), no trailing period. Breaking change uses `!:` before the
   colon: `feat(context-manager)!: graduate out of experimental ...` (#6386).
- All 30 mined titles conform; the `!:` form appears on #6088 and #6386.
   Examples: `fix(context): replay the summary with the tools the agent's
   last call sent (python)` (#6502), `feat(cost): per-model usage and a
   plugin that streams cost estimates (python)` (#6399).
- Because the merge is a squash (fact 5), the title becomes the commit
   message. Write it as the subject that will land on `main`.
- Labels are applied by `Label: Area / Language / Type` from the diff and by
   `Detect Changes` / `Analyze`; observed values include `area-*` (context,
   model, harness, middleware, decisions, async, devx, catalog, server,
   agent, tool, community, hooks), `python`, `typescript`, `github_actions`,
   and type labels `bug`, `enhancement`, `documentation`, `chore`, `blog`,
   `dependencies`, `breaking change`. Size / complexity labels
   (`size/xs|s|m|l|xl`, `complexity/low|medium|high`) are also applied.

## Body convention

- The template's exact headings (`.github/PULL_REQUEST_TEMPLATE.md`):
  `## Human Overview` — **AI MUST NOT fill**; human, ≤50 words;
  `## Description` — ≤150 words; `## Related Issues`;
  `## Documentation PR`; `## Type of Change`;
  `## Testing` — ≤100 words plus `I ran hatch run prepare`;
  `## Additional Details` (`<details>`); `## Checklist` (8 boxes);
  footer licensing confirmation.
- `team/PR.md`: write for senior engineers, focus on WHY not HOW. Include
  Motivation, Public API Changes with before/after snippets, optional Use
  Cases, and Breaking Changes; use unbolded `Resolves #N`. Skip
  implementation detail, coverage/build/lint status and commit hashes — the
  checks provide those.
- Human Overview is the most-cited gap: 9 of 30 bodies left it empty
  (`6502 6507 6498 6219 6477 6088 6046 6391 5903`), 3 had no section
  (`6500 6473 6411`). Several empty ones merged, so it is an observed
  practice gap, not an enforced gate — but reviewers call it out (#5699,
  #6399). Fill it as a human; never let AI write it.
- Strong bodies quantify and enumerate: #6502 measured
  `cacheRead 0 / cacheWrite 5526` before vs `cacheRead 5572 / cacheWrite 233`
  after; #6399 lists every new public symbol and states `A model with no
  price makes the total None, never zero.`; #6088 enumerates every intended
  behaviour change under `### Behaviour changes (all intended, flagged for
  review)`; #6046 records three rejected API options with
  `**Alternatives considered.**`.
- Link the owning issue (`Closes #N` / `Resolves #N`) in `## Related Issues`.
  Significant work should have an issue first (`team/AI_USAGE_POLICY.md`).

## AI use policy (`team/AI_USAGE_POLICY.md`)

- The human is the author and is accountable; they must explain and defend
   every line, review every generated line, and keep changes small.
- Significant work gets an issue before the PR. AI involvement must be
   disclosed; keep AI-authored comments minimal and opt-in.
- The template enforces this in shape: `## Human Overview` is human-only,
   and the `## Checklist` includes the "every line reviewed" box. Reviewers
   check both — #6399 was held for an empty Human Overview and an unchecked
   "every line" box.

## Review dynamics and the automated reviewers

- `agent-of-mkmeral` / `strandly-the-agent` run adversarial verification, not
   rubber stamps. Bodies cite exact head SHAs (`c7e51ba2b`, `9e657f15e`,
   `b7b28d5c`, `8754521`), named test commands, pass/skip counts and saved
   log paths.
- Findings use severity and status markers: 🔴 blocking, 🟡 should-fix,
   ⚪ non-blocking, ❓ design question; `✅ What I checked` details; `↩️` /
   `No longer applies` / `Resolved at <SHA>` when superseded. #5699 ends an
   early review with "Nothing is 🔴" and a reading order for human reviewers.
- Verdicts separate code from process: #6399 "code ready; 3 decisions
   pending"; #5699 "approve ready? The code is; the PR isn't mergeable yet."
   — four process blockers (API label, empty Human Overview, release order,
   a red Python check that also fails on `main`). Clean code still waits on
   non-code gates.
- Inline review demands full-equality assertions over projections: #6397
   "This assertion passes for any non-empty list, so it doesn't check which
   message gets the point ... Assert the full formatted messages in one
   equality"; the same pattern was repeated on a later test.
- Cross-SDK parity and API sign-off are demanded for public surface: #6399
   flagged a second provider vocabulary on a stable type and a `StopReason`
   value added in Python only ("TS's StopReason has no limitCostUsd").
- Reviewers withdraw findings when the author shows better evidence, and
   defer one-way API calls to the decision-maker: #6046 "Changed approach in
   `8754521`, on @mkmeral's call ... The loop change from b9f21b1 is
   reverted." When `mkmeral` relays an API decision, follow it.
- Plain-language questions also land inline: #6494 "What does 'strands chat'
   mean here?" Answer them, don't ignore them.
- Ten full threads were read verbatim: #6498, #6397, #5699, #6141, #6046,
   #6399, #6088, #6459, #6386, #6494 (450 lines of evidence dump).

## Contribution scope — read before picking an issue

- 1356 open issues at mine time; an owning issue is expected, and
   `team/AI_USAGE_POLICY.md` requires an issue first for significant work.
- No claim/assignment bot or explicit grant protocol was found (UNVERIFIED
   absence). Confirm ownership in the issue before coding.
- Target `main` by default; confirm before opening — #6141 targeted an
   `agent-tasks/` branch, and that is the exception.
- Bot/agent authors face the 2-approver gate (Hard gate 3); rely on a human
   co-author or the named reviewer path rather than expecting a fast self-
   merge.
- For API-touching work, plan the `api/needs-review` → `api/review-complete`
   path and the appropriate review tier before writing code (Hard gate 2).
- Security reports go to the AWS VDP via HackerOne or
   `aws-security@amazon.com`, never a public issue. Code of conduct is the
   Amazon Open Source Code of Conduct (off-repo text not fetched).

## What separates accepted from churn-prone

Evidence here is merged PRs plus the repo's own docs; closed-unmerged PRs
were not mined, so "kills" are inferred, not sampled.

**Passes:**

- A conforming conventional title and a template-shaped body with a human
  Human Overview, `## Public API Changes` before/after snippets, `Resolves
  #N`, and measured before/after numbers.
- A clean API path: `api/needs-review` + `api/review-complete`, cross-SDK
  parity (Python and TypeScript names / enums), and an explicit decision
  from `mkmeral` on public surface.
- Adversarial-proof tests: full-equality assertions, exact SHAs and named
  test commands in review replies, and a green check on the exact tree.
- Rework in response to findings: #6498, #6397, #6386 and #5699 carried
  `CHANGES_REQUESTED` and still merged after fixes.
- Patience on non-code gates: release order, lockfile freshness, a red
  check proven to fail on `main`, and editorial catalog review are normal
  merge blockers.

**Kills / churn risks:**

- Empty Human Overview or an unchecked "every line reviewed" box — called
  out on #6399 and #5699 even when the code was clean.
- Public-API change without review sign-off, or a change present in one SDK
  only (#6399's `StopReason` finding).
- A test that passes on a weak assertion (non-empty list / projections) —
  rejected as false confidence on #6397.
- Merging before a dependency reaches the release tag or while a check is
  red on `main` — release-order and CI-floor blockers on #5699.
- Bot/agent authorship without two `maintain,admin` approvals — Hard gate 3.

## Checklist for our PR

1. Get an owning issue and confirm nobody else is on it; open the issue
   first for significant work. Target `main` unless the issue names a task
   branch.
2. Set local identity to `stussysenik` /
   `35629779+stussysenik@users.noreply.github.com` before the first commit
   (house upstream gate).
3. Title `<type>(<scope>): <lowercase subject>` from the allowed type set;
   add `!:` for breaking changes. It becomes the squash subject.
4. Fill the template in order: human-only `## Human Overview` (≤50 words),
   `## Description` (≤150 words), `## Related Issues` with `Resolves #N`,
   `## Documentation PR`, `## Type of Change`, `## Testing` (≤100 words,
   `I ran hatch run prepare`), `## Additional Details`, all 8 checklist
   boxes, footer licensing confirmation.
5. Add `## Public API Changes` with before/after snippets if public surface
   changes; state `Resolves #N` unbolded; write WHY not HOW for senior
   engineers; skip coverage/build/lint status and commit hashes.
6. Disclose AI use; never let AI write the Human Overview; review and be
   able to defend every generated line; keep the change small.
7. For API work, apply `api/needs-review` and earn `api/review-complete`
   at the right tier; check Python/TypeScript parity and defer one-way
   API calls to `mkmeral`.
8. Run full local verification on the exact tree (Python via
   `hatch run prepare` plus the relevant suite; TS suite where touched)
   and reproduce the reviewer's commands before claiming green. Read red
   rollups as stale context, not as truth.
9. Answer every inline finding with a fix and a fix SHA, mark superseded
   findings, and use full-equality assertions instead of projections.
10. Keep the change non-draft so validators and `Trigger Strands Review`
   run; satisfy bot-author approvals if the branch is agent-authored.
11. Confirm release order, lockfile freshness and that any red check also
   fails on `main` before asking for merge.
12. One concern per PR. Squash is automatic — the title is your commit
   message on `main`.

## Evidence and gaps

Read-only commands used (authenticated `gh`, no web search, no clone):

```bash
gh api repos/strands-agents/harness-sdk --jq '{default_branch,license,open_issues_count,pushed_at}'
gh api "repos/strands-agents/harness-sdk/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..N>"
gh api graphql -f query=@hsdk_pr_query.graphql   # 30 aliases, bodies/reviews/comments/threads/checks
gh api repos/strands-agents/harness-sdk/pulls/<N>
gh api repos/strands-agents/harness-sdk/contents/<PATH> --jq '.content' | base64 -d
```

- `gh pr list --json authorAssociation` fails with `Unknown JSON field:
  "authorAssociation"`; use REST `author_association` / GraphQL
  `authorAssociation` instead.
- GraphQL `parents { nodes { oid } }` fails with `Field 'oid' doesn't exist
  on type 'CommitConnection'`; the working form is
  `parents(first:3) { nodes { oid } }`.
- No branch-protection / rulesets read, so the required-check list is
  inferred from workflow files and checks observed on sampled heads, not
  from a settings read.
- Closed-unmerged PRs were not mined; "kills" above are inferred from merged
  evidence and the repo's docs, not from a rejection sample.
- No claim/assignment bot or explicit issue-grant protocol was found
  (UNVERIFIED absence). Exact Python/TS test commands beyond
  `hatch run prepare` were not enumerated from a CI config read.
- `CODE_OF_CONDUCT.md` points to the Amazon Open Source Code of Conduct;
  the off-repo text was not fetched. Security reporting path is from
  `SECURITY.md`.
- All GitHub reads went through the authenticated `gh` CLI. No clone, fork,
  PR, issue, comment, review or push. Only the two files
  `docs/harness-sdk-conventions.md` and
  `docs/research/2026-11-24-harness-sdk-merged-prs.md` were written in the
  repo.
