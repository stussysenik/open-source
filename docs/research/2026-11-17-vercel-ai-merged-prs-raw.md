# vercel/ai merged community PRs — raw evidence (2026-11-17)

Raw mining of merged, non-bot, non-Vercel-affiliated PRs in `vercel/ai` since
2026-10-27. Plus first-contact/on-ramp evidence and ADR-001 reconciliation.
No repo files were edited; all data via read-only `gh api` calls.

## Sources

- `gh api repos/vercel/ai --jq '{...}'` → repo view (stars 28,049, forks 5,645, `archived=false`, `pushed_at=2026-11-17T22:16:05Z`, default `main`)
- `gh api repos/vercel/ai/contents/LICENSE --jq .content | base64 -d` → Apache 2.0 text (GitHub's `.license.spdx_id` returns `NOASSERTION`; the file itself is Apache 2.0)
- `gh api "search/issues?q=repo:vercel/ai+is:pr+is:merged&per_page=1" --jq .total_count` → 12,713 total merged PRs
- `gh api "search/issues?q=repo:vercel/ai+is:pr+is:open&per_page=1"` → 1,112 open PRs; `...+is:issue+is:open+label:%22pull+request+welcome%22` → 4
- `gh api -paginate "search/issues?q=repo:vercel/ai+is:pr+is:merged&per_page=100&sort=created&order=desc&page=N"`, N=1..6 → 600 merged PRs, 2026-10-27→2026-11-17; saved as `search_merged_p{1..6}.json`
- `gh api "search/issues?q=repo:vercel/ai+is:pr+is:merged"` + `repos/vercel/ai/pulls` REST → 73 non-bot `CONTRIBUTOR` PRs (`community_nb.json`, `community_all.json`)
- `gh api repos/vercel/ai/pulls/<n>` for 51 PRs → authoritative `additions/deletions/changed_files/commits/comments/review_comments/merged_by/merge_commit_sha` (saved under `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/vercel-ai/prs/<n>.json`)
- `gh api repos/vercel/ai/pulls/<n>/comments` and `/reviews` for the review threads quoted below
- `gh api users/<u>` → affiliation (company/bio) for excluded and borderline accounts
- `gh api repos/vercel/ai/commits/<sha> --jq '{parents,subject}'` → merge-method check
- `gh api "repos/vercel/ai/commits/<sha>/check-runs?per_page=100" --jq '.check_runs[].name'` → CI names
- `gh api repos/vercel/ai/contents/CONTRIBUTING.md`, `.github/pull_request_template.md`, `.github`, `/` → contribution docs and file presence
- Saved workflow/config files under `.../vercel-ai/config/`: `CONTRIBUTING.md`, `.github_workflows_ci.yml`, `.github_workflows_assign-team-pull-request.yml`, `.github_workflows_verify-changesets.yml`, `.kodiak.toml`, `.vercel.approvers`, `workflow-agent-compatibility.md`
- Issue/on-ramp calls: `gh api repos/vercel/ai/issues/{12680,10257,10006,9613}` and `/comments`; `gh api "search/issues?q=repo:vercel/ai+is:pr+is:open+<n>"` for collisions
- Links: PRs e.g. https://github.com/vercel/ai/pull/24151 ; issues e.g. https://github.com/vercel/ai/issues/9613

**CLI deviation (source fact).** `gh pr list --json authorAssociation` fails on this
machine with `Unknown JSON field: authorAssociation`. Author association was
therefore taken from the REST pull/search objects (`author_association`), which
do carry it. No `gh pr list` JSON output was used for selection.

## Scope and judgment calls

600 merged PRs in window. `author_association != BOT` leaves 73 `CONTRIBUTOR`
PRs. Excluded as Vercel-affiliated (GitHub profile `company`/`bio`, `gh api users/<u>`):

- `kkdawkins` — company `@Vercel`, bio "Software Engineer at @vercel" (18 PRs)
- `R-Taneja` — company `@vercel`, bio "AI @vercel" (10)
- `yang991178` — company `@vercel` (1)
- `chadhietala` — company `Vercel` (2)
- `t-mdo` — company `@Vercel` (1)
- `DarlingtonDeveloper` — company `Vercel` (1)
- `ZYPX` — bio "Janitor", automation-style account acting as merge/release janitor (10)

That leaves **30 community PRs** — the set in the table below. All 30 have
`author_association=CONTRIBUTOR`. None is a public org member or lists Vercel
affiliation.

**Borderline retained (inference).** `mrpdaemon` (Mark Pariente; no company/bio,
`gh api users/mrpdaemon`) merged three of its own PRs (#24866, #24555, #24539),
which implies write access. It was retained because its association is
`CONTRIBUTOR` and no Vercel affiliation was found; each of its PRs was approved
by another account first (#24866 by `ZYPX`, #24555 by `n1ckoates`, #24539 by
`ZYPX`, from `/reviews`). Treat it as a possible collaborator, not a clear
first-time outsider.

All author-selection calls above are judgment calls, each backed by a cited
profile or review record.

## Per-PR table (all 30, newest merged first)

Columns are REST pull fields. `open h` = `mergedAt − createdAt` in hours.

| PR | author | +/− | files | created→merged | open h | merged by |
|---|---|---|---|---|---|---|
| [#25025](https://github.com/vercel/ai/pull/25025) | markmcd | +183/−174 | 152 | 11-13→11-13 | 11.0 | aayush-kapoor |
| [#24752](https://github.com/vercel/ai/pull/24752) | riltonfranzonee | +38/−0 | 3 | 11-09→11-10 | 30.1 | felixarntz |
| [#24724](https://github.com/vercel/ai/pull/24724) | mahmadmanzoor | +289/−54 | 3 | 11-07→11-10 | 82.2 | aayush-kapoor |
| [#24822](https://github.com/vercel/ai/pull/24822) | lazerg | +34/−0 | 3 | 11-10→11-10 | 15.1 | aayush-kapoor |
| [#24866](https://github.com/vercel/ai/pull/24866) | mrpdaemon | +9/−1 | 3 | 11-10→11-10 | 0.51 | mrpdaemon |
| [#24555](https://github.com/vercel/ai/pull/24555) | mrpdaemon | +685/−30 | 4 | 11-04→11-09 | 116.5 | mrpdaemon |
| [#24539](https://github.com/vercel/ai/pull/24539) | mrpdaemon | +368/−13 | 7 | 11-04→11-09 | 115.5 | mrpdaemon |
| [#24488](https://github.com/vercel/ai/pull/24488) | Aaravkhanal | +20/−4 | 3 | 11-04→11-06 | 63.9 | n1ckoates |
| [#24630](https://github.com/vercel/ai/pull/24630) | Hecze | +292/−3 | 6 | 11-06→11-06 | 18.4 | felixarntz |
| [#24647](https://github.com/vercel/ai/pull/24647) | Hecze | +135/−8 | 3 | 11-06→11-06 | 4.7 | felixarntz |
| [#24554](https://github.com/vercel/ai/pull/24554) | Hecze | +75/−14 | 3 | 11-04→11-05 | 22.3 | felixarntz |
| [#24313](https://github.com/vercel/ai/pull/24313) | clean99 | +126/−2 | 4 | 10-31→11-04 | 101.2 | aayush-kapoor |
| [#24306](https://github.com/vercel/ai/pull/24306) | clean99 | +91/−0 | 4 | 10-31→11-04 | 104.8 | aayush-kapoor |
| [#24494](https://github.com/vercel/ai/pull/24494) | itamarhaber | +234/−0 | 4 | 11-04→11-04 | 3.8 | aayush-kapoor |
| [#24309](https://github.com/vercel/ai/pull/24309) | lazerg | +13/−4 | 1 | 10-31→11-04 | 86.6 | n1ckoates |
| [#24353](https://github.com/vercel/ai/pull/24353) | cleave-protocol | +29/−0 | 1 | 11-02→11-03 | 32.5 | gr2m |
| [#24323](https://github.com/vercel/ai/pull/24323) | Olostep-devs | +30/−0 | 1 | 11-01→11-03 | 67.0 | gr2m |
| [#24263](https://github.com/vercel/ai/pull/24263) | amaan-ai20 | +257/−0 | 2 | 10-30→11-03 | 104.4 | gr2m |
| [#24352](https://github.com/vercel/ai/pull/24352) | sumit-2007-git | +75/−2 | 5 | 11-02→11-03 | 32.2 | gr2m |
| [#24407](https://github.com/vercel/ai/pull/24407) | pei711 | +97/−0 | 3 | 11-02→11-03 | 24.8 | gr2m |
| [#24349](https://github.com/vercel/ai/pull/24349) | lurgi | +1245/−151 | 13 | 11-02→11-03 | 32.7 | gr2m |
| [#24345](https://github.com/vercel/ai/pull/24345) | xcscxr | +124/−3 | 3 | 11-02→11-03 | 39.5 | dancer |
| [#24195](https://github.com/vercel/ai/pull/24195) | Hecze | +5/−28 | 1 | 10-28→11-03 | 137.9 | gr2m |
| [#24325](https://github.com/vercel/ai/pull/24325) | mttzzz | +66/−2 | 4 | 11-01→11-02 | 36.2 | gr2m |
| [#24151](https://github.com/vercel/ai/pull/24151) | vimalprakashts | +103/−9 | 4 | 10-28→11-02 | 129.0 | aayush-kapoor |
| [#24319](https://github.com/vercel/ai/pull/24319) | harpreetarora | +6/−5 | 1 | 10-31→11-02 | 32.9 | bensabic |
| [#24198](https://github.com/vercel/ai/pull/24198) | AbbasFullstack | +8/−0 | 1 | 10-29→10-30 | 43.1 | gr2m |
| [#24247](https://github.com/vercel/ai/pull/24247) | xcscxr | +87/−0 | 3 | 10-29→10-30 | 17.3 | felixarntz |
| [#24157](https://github.com/vercel/ai/pull/24157) | Abhishek-B-R | +13/−1 | 3 | 10-28→10-29 | 26.3 | n1ckoates |
| [#24117](https://github.com/vercel/ai/pull/24117) | Jaaneek | +89/−178 | 5 | 10-27→10-27 | 0.68 | dancer |

Single-PR authors (likely first-time): markmcd, riltonfranzonee, mahmadmanzoor,
lazerg (2), Aaravkhanal, itamarhaber, cleave-protocol, Olostep-devs, amaan-ai20,
sumit-2007-git, pei711, lurgi, mttzzz, vimalprakashts, harpreetarora,
AbbasFullstack, Abhishek-B-R, Jaaneek. Repeat: Hecze (4), mrpdaemon (3),
clean99 (2), xcscxr (2).

Turnaround over the 30 (source fact, computed from REST timestamps):
**median 32.8 h**; fastest #24866 0.51 h, #24117 0.68 h, #24494 3.8 h,
#24647 4.7 h; 2 PRs <1 h, 9 <24 h, none ≥7 d (168 h) as a single-PR
duration, but the slow tail is #24195 137.9 h, #24151 129.0 h, #24555 116.5 h,
#24539 115.5 h, #24306 104.8 h, #24263 104.4 h, #24313 101.2 h.

Labels on the 30 (source fact, REST `labels`): `task-identify-harness-labels-done`
30/30, `task-merge-tracking-done` 19, `task-merge-tracking-no-issue` 11,
`harness/opencode` 3, `harness/claude-code` 3, `task-bugfix-review-approved` 2,
`harness/pi` 1. These are internal automation/tracking labels; no human-applied
"good first issue"-style label appears on any of the 30.

## Merge method — squash, confirmed

- `gh api repos/vercel/ai/commits/0eb8de60...` (#24117 merge commit) → **1 parent**
  `7a938649...`, subject `fix(xai): emit each streamed citation once (#24117)`.
- `gh api repos/vercel/ai/commits/<merge_sha>` spot-checks across the set all
  show one parent and a subject ending `(#NNNN)`.
- `.kodiak.toml` (saved): `method = "squash"`, `delete_branch_on_merge = true`,
  `automerge_label = "automerge"`, `require_automerge_label = false`,
  `prioritize_ready_to_merge = true`,
  `[merge.message] include_pr_number = true`, `title = "pull_request_title"`,
  `body = "pull_request_body"`, `strip_html_comments = true`.
- Inference: Kodiak does the squash; the `(#NNNN)` suffix and PR-derived title
  come straight from that config. No merge commits or rebase-merge subjects
  observed in the sample.

## Reviewers and mergers

Merged-by over the 30 (REST `merged_by.login`): **gr2m 9, aayush-kapoor 7,
felixarntz 5, mrpdaemon 3, n1ckoates 3, dancer 2, bensabic 1**. Inference: three
accounts (gr2m, aayush-kapoor, felixarntz) click merge on 21/30; the rest are
area maintainers.

In the wider 51-PR sample (which adds the excluded affiliated/automation PRs)
the distribution was gr2m 10, aayush-kapoor 8, ZYPX 6, felixarntz 5,
kkdawkins 5, R-Taneja 5, mrpdaemon 3, n1ckoates 3, dancer 2, and one each for
bensabic, shaper, yang991178 — i.e. `ZYPX` merges the automated backports.

Reviewer shapes seen in `/reviews` and `/comments`:

- **Human detailed review then approval** — #24752: `mangeshraut712` COMMENTED
  with two edge cases, then `felixarntz` "LGTM!" APPROVED.
- **Human inline suggestions** — #24630: `felixarntz` left three
  `suggestion` blocks on a docs file.
- **AI reviewer (`vercel[bot]`)** — findings carry `VADE-*` and
  `OMNIAGENT-*` markers, a "Fix on Vercel" image link to
  `https://vercel.com/vercel/~/agent/tasks/...`, `VADE-RECOMMENDATION: FIX`,
  and `VADE-OUTCOME: ISSUE_RESOLVED`; the bot later posts a
  `OMNIAGENT-REVIEW-RESOLUTION` reply when the author pushes a fix. Seen on
  #24924, #24304, #24494, #24352.
- **Approval with verification detail** — #24924 `gr2m` APPROVED with a
  paragraph listing the exact checks and test counts it re-ran.

## Verbatim review threads (source facts)

1. **#24752 — human reviewer, two untested edges** (`mangeshraut712`, 2026-11-10T15:55, review COMMENTED):
   > Ignoring OpenCode tool parts whose `state.time.compacted` is set is a reasonable way to keep compacted earlier-turn tools out of the bridge. Two edges the new test does not cover:
   >
   > 1. **A compact marker after a live part has already been emitted.** … this returns `undefined` and drops the completion, so the bridge can be left with a `tool-call` and no `tool-result`. …
   > 2. **The check is only `state.time.compacted != null`.** If OpenCode also puts `compacted` on the part or on `state` itself, those parts will still be forwarded. …

   `felixarntz` APPROVED 2026-11-10T17:39: "@riltonfranzonee Thank you, LGTM!"

2. **#24924 — AI finding, author fix, AI resolution, human approval**. `vercel[bot]`
   inline (2026-11-11T06:24):
   > Azure Responses silently drops tool\-result `providerOptions.openai.additionalTools`\, even though the same OpenAI options namespace is honored for system messages and `omitFromRequestTools`\.

   `R-Taneja` (2026-11-12T19:50): "Fixed in d132425bf9. Tool-result `additionalTools` now falls back to the `openai` namespace when the provider name is different, same as system messages and `omitFromRequestTools`. The same fix for main is in #24988."
   `vercel[bot]` resolution (19:51): "Resolved in d132425\: tool\-result `additionalTools` now falls back to the `openai` options namespace when using Azure Responses\."
   `gr2m` APPROVED 19:52: "Reviewed the complete v6 backport and the follow-up fixes. Both review findings are addressed, and both threads are resolved. Verified the standalone before/after payload reproduction, live OpenAI additional-tools example, 1,151 OpenAI tests in each of Node and Edge, four core integration tests, full workspace type checking, and targeted lint/format checks. No remaining blocking findings."

3. **#24304 — AI finding on a Vercel-authored PR**. `vercel[bot]` inline
   (2026-10-31T07:48): "When DeepSeek returns an HTTP 200 response with status `failed`\, `doGenerate` resolves without surfacing the provider error\, leaving callers with empty or partial content and no exception\."
   `R-Taneja` (07:58): "Fixed in 18d73e568. `doGenerate` now throws an `APICallError` when the response has `status: 'failed'` or an `error` … Added a test for the generate path."
   `vercel[bot]` (07:59): "Resolved in 18d73e56\: `doGenerate` now throws an `APICallError` for failed responses or response errors\, preserving DeepSeek\'s error message and response context\."
   `aayush-kapoor` APPROVED 2026-11-02T16:11.

4. **#24494 — AI finding on a community docs PR**. `vercel[bot]` inline on
   `content/providers/05-community-providers/58-redis-agent-memory.mdx`
   (2026-11-04T13:32): "Following the documented installation leaves the Memory Tools example unable to load because it imports `instructions` from `ai-sdk-redis-agent-memory` instead of the installed `@redis/vercel-ai-sdk` package\."
   Resolution (13:45): "Resolved in f1758d3\: the Memory Tools example now imports `instructions` from the installed `@redis/vercel-ai-sdk` package\."

5. **#24352 — AI finding answered by the community author**. `vercel[bot]`
   inline (2026-11-02T14:19): "For both Large 4 model IDs\, omitting the supported medium effort makes reasoning\: \"medium\" send reasoning\_effort\: \"low\"\, reducing reasoning compute below the requested level\."
   `sumit-2007-git` (15:22): "Good catch! Updated in commit e53dc2b. I have separated `mistral-large-4` and `mistral-large-4-0` into `modelsWithLowHighReasoningEffort` with `['low', 'high']` effort capabilities. … All 276 unit tests in `@ai-sdk/mistral` are passing cleanly."
   `vercel[bot]` resolution (2026-11-03T17:43): "Resolved in eeeb9a70\: both Large 4 aliases now declare `low`\, `medium`\, and `high` …".

6. **#24630 — three inline doc suggestions** (`felixarntz`,
   2026-11-06T21:01–21:02, review comments on `.../04-opencode.mdx`):
   > - `direct`: use the credentials for the selected model provider.
   >
   > This applies to every harness, so it doesn't belong in here.
   >
   > `const directHarness = createOpenCode({ auth: 'direct' });`

7. **#24752 fork CI, pre-merge** (`vercel[bot]`, 2026-11-09T14:45:15Z):
   > @riltonfranzonee is attempting to deploy a commit to the **Vercel Labs** Team on [Vercel](https://vercel.com).
   >
   > A member of the Team first needs to [authorize it](https://vercel.com/git/authorize?...).

   The PR merged anyway on 11-10.

## What got merged — body shape and small first PRs

Body shape across the 30 (REST `body`): `## Background` 28/30, `## Summary`
29/30, `## End-to-End Verification` 24/30, `## Contributor Credit` 7/30,
`## Checklist` 29/30, and a `Fixes|Closes|Resolves #N` closer in 17/30.
Title prefixes: `fix` 19, `docs` 7, `feat` 4 (no `chore`/`refactor` among the 30).

Small, first-time-style PRs that merged:

- #24866 mrpdaemon +9/−1 "fix(provider/gateway): restore deprecated free_rows on takoSearch export_pricing" — root-cause body (TS2339 regression from #24539), 0.51 h.
- #24117 Jaaneek +89/−178 "fix(xai): emit each streamed citation once" — root cause (duplicate citation events), cross-provider comparison, new unit test, 0.68 h.
- #24494 itamarhaber +234/−0 "docs(providers): add Redis Agent Memory" — 3.8 h, after one AI review fix.
- #24647 Hecze +135/−8 "fix(harness-claude-code): run apiKeyHelper through the platform shell on Windows" — 4.7 h.
- #24353 cleave-protocol +29/−0 "feat(tools-registry): add cleave" — 32.5 h, body lists independent compile/static checks.
- #24323 Olostep-devs +30/−0 "feat(tools-registry): add olostep" — 67.0 h, same self-verification pattern.
- #24157 Abhishek-B-R +13/−1 "fix(ai): repair partial JSON ending with a minus at the start of an array" — repro with token deltas and before/after UI values, 26.3 h.
- #24309 lazerg +13/−4 "docs: describe the agent_step telemetry span" — cites #14614 and the exact span shape, 86.6 h.

Inference: accepted bodies are root-cause-first with a closer and an
end-to-end section; registrations/providers add a self-verification paragraph.
The template's "Contributor Credit" section is used in only 7/30.

## CONTRIBUTING.md / PR template (verbatim source facts)

CONTRIBUTING.md (`gh api .../contents/CONTRIBUTING.md`):

- "We use our own specialized agents to work on open issues, including bug fixes and feature implementations. Maintainers and automated workflows also review new issues, triage reports, and reproduce bugs."
- "the most helpful contribution is often a high-quality issue rather than a complete pull request."
- "We discourage opening pull requests to fix bug reports or implement feature requests authored by someone else. An exception is a pull request that adds useful context best expressed with code, such as a minimal reproduction, a failing test, or a focused example …"
- "Please avoid submitting fixes or feature implementations for issues you did not author, unless the purpose of the pull request is to add useful context best expressed with code."
- PRs still welcome when they "Fix documentation, examples, or typos", "Add a failing test or reproduction …", "Clarify an issue with a small, focused change", or "Contribute community-maintained examples, integrations, or provider implementations."
- Commit rules: "All commits must be signed … Pull requests with unsigned commits cannot be merged"; patch changesets only ("Please do not use minor or major changesets"); title format `fix(package-name): description` / `feat(...)` / `chore(...)`.
- Toolchain: pnpm v11, Node v22.13/v24/v26; Husky hooks; `pnpm changeset`; `ARTISANAL_MODE=1` to skip hooks.

PR template (`.github/pull_request_template.md`) sections: Background, Summary,
Contributor Credit, End-to-End Verification, Checklist, Future Work, Related
Issues. The checklist repeats signed commits, tests, docs, patch changeset,
self-review. Header comment repeats the "we use our own specialized agents …
avoid opening PRs to fix issues authored by someone else" guidance.
Related Issues asks for "Fixes #1234" to preserve contributor credit.

## CLA / DCO / AI policy / CI

- **CLA/DCO (source fact + gap).** No CLA/DCO named check appears in
  `check-runs` for #24752 (#57 checks) or #24924 (50 checks). Code search
  `Signed-off-by repo:vercel/ai` → 0; `Developer Certificate of Origin
  repo:vercel/ai` → `total_count 2` but empty `items` (GitHub code-search
  quirk). The enforceable rule is the signed-commit requirement above, checked
  via commit signature, not a `Signed-off-by` trailer. Inference: GitHub
  commit-signature verification, not a DCO bot, is the gate; no CLA was found.
- **AI policy (source fact + gap).** No formal contributor AI-use disclosure
  rule was found in CONTRIBUTING.md, the PR template, `.github/`, or repo root.
  CONTRIBUTING.md only states the maintainers' own agent use (quoted above).
  `contributing/workflow-agent-compatibility.md` is API design for building
  agents with the SDK, not a contribution policy. Observation: #24323's body
  says "Claude Code CLI with `--model opus` reviewed final commit
  `c5525ed6388f97fb08c8076e569e6d734f862f2b` and found no blockers" — AI use
  disclosed voluntarily in a body, not gated.
- **CI (source fact).** `check-runs` for #24752 includes: `Test (22|24|26)`,
  `Test AI (22|24|26, 1/4–4/4)`, `Test Codemod (...)`, `Test MCP (Windows)`,
  `Test Node Versions`, `Test RSC e2e`, `TypeScript`, `Lint & Format`, `Code
  Consistency`, `Build Packages`, `Bundle Size Check`, `Load Time Check (...)`,
  `Docs Site`, `Socket Security: Project Report`, `Vercel Security Review`,
  `Release`, `notify`, `notify-on-failure`. #24924 adds `Vercel Agent Review`,
  `Vercel Internal Security Review`, `Vercel Preview Comments`. A
  `verify-changesets.yml` workflow exists. No `cla`/`dco` check observed.
- **Fork CI (source fact).** `ci.yml` disables the remote Turborepo cache unless
  `github.event.pull_request.head.repo.full_name == github.repository`. Fork
  preview deploys fail with `Authorization required to deploy.` (the
  `vercel[bot]` comment quoted in thread 7); PRs still merge after a team
  member authorizes. `assign-team-pull-request.yml` skips forks/bots:
  `if: github.event.pull_request.head.repo.full_name == github.repository && github.event.pull_request.user.type == 'User'`.

## Candidate fast/clear issues (on-ramp) — source facts

Only 4 open issues carry `pull request welcome` (`search/issues` label query).
Ranked by clarity of intent in the issue + comments (inference; all four are
unassigned, last updated 2026-07-02 by automated "Identify issue type" triage,
and all four already have open PRs — **zero are truly unclaimed**):

1. **#9613** — "Assembly AI: add `language_codes` and `language_detection` to provider options". `gr2m` gave exact schema/code file + lines and the rule "we use `camelCase` in AI SDK and map them to `snake_case` in the provider's `getArgs()` method". Clearest implementation intent. Open PRs: #21616, #23512, #20773.
2. **#10006** — "Ablility to configure function_calling_config for @ai-sdk/google". `gr2m`: "I don't mind the change since it's contained to the google provider, but the PR seems overly complex. But if you both agree it's an improvement we can simplify the PR and get it merged". Open PRs: #21619, #14761.
3. **#12680** — `@ai-sdk/langchain` `BaseMessage[]`/`StateSnapshot` → `UIMessage[]`. Only bot triage + a clear author-written spec in the body. Open PRs: #21621, #19913, #12703, #16958.
4. **#10257** — "Add Replicate Language Models Support". No maintainer comment; only a user's "I have created a PR, could you please have a look". Open PR: #10854.

**ADR-001 reconciliation (inference).** ADR-001 warns that high merge speed
does not prove a repo is alive. Here both are true at once: the repo is active
(12,713 merged PRs, `pushed_at` 2026-11-17, 30 community PRs merged in the last
3 weeks at median 32.8 h), but the only issue label explicitly inviting PRs
points to four stale, unassigned issues whose last real maintainer activity is
2025-10-17/#10006 2025-11-22, whose most recent open PRs date to 2026-09/10,
and which automated triage last touched 2026-07-02. Fast merges coexist with an
untriaged on-ramp backlog; the on-ramp label is not a reliable entry point.

## Maintainer intent clarity — source facts

- Clear and actionable: #9613 file/line pointers + camelCase→snake_case rule;
  #10006 explicit "we can simplify the PR and get it merged".
- Absent: #10257 (no maintainer reply); #12680 (bot triage only).
- Automation is visible in intent channels: the `pull request welcome` issues
  were last updated by `lgrammel` posting structured "Identify issue type" JSON
  on 2026-07-02; `vercel[bot]` and Kodiak handle deploy authorization and merge.
- Inference: intent is clear where a maintainer commented once, but no on-ramp
  issue has maintainer activity after 2025-11-22, so "clear" here means
  historically clear, not currently maintained.

## Gaps / what could not be determined

- No CLA or DCO bot was found, but absence of evidence in check-runs/code search
  is not proof none exists on a different path (e.g. an external CLA service).
- No formal contributor AI-use policy was found; whether maintainers expect
  disclosure is unstated. Only voluntary disclosure was observed (#24323).
- Commit-signing enforcement could not be tested directly (would require a
  push); it is documented in CONTRIBUTING.md and the PR template only.
- Review-thread quotes are truncated to the relevant lines; full threads are
  in the saved `<n>.review-comments.json` / `.reviews.json` files.
- Two PR-level numeric columns in the intermediate `pr_summary.tsv` were not
  mappable to REST fields; all numbers in the table above were re-derived from
  the per-PR JSON (`additions/deletions/changed_files/commits/...`), which are
  authoritative.
- Only merged community PRs were inspected. Closed-unmerged community PRs,
  contributor abandonment, and time-to-first-review were not measured.
- Fork CI was inferred from one workflow file plus one bot comment; no
  systematic sample of failing fork checks vs. merge outcome was taken.
- Affiliation is judgment-based for `mrpdaemon` (write access) and `ZYPX`
  ("Janitor"); other exclusions rest on profile `company`/`bio` fields, which
  can be stale or absent.
