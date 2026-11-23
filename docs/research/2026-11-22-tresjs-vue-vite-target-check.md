# Tresjs/tres, vuejs/core, vitejs/vite — target check (2026-11-22)

Scope: read-only evaluation of `Tresjs/tres`, `vuejs/core` and `vitejs/vite` as
OSS contribution targets. No clone, fork, commit, push, PR, issue comment,
label or any other change to a target repo. This is the only file written.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

Merge window: 2026-10-23 → 2026-11-22 (30 days before today). Community PR =
`authorAssociation` in `NONE`, `CONTRIBUTOR`, `FIRST_TIMER`,
`FIRST_TIME_CONTRIBUTOR`; bots excluded, including bot logins mislabeled
`CONTRIBUTOR` (`renovate`, `dependabot`, `github-actions`, `[bot]` suffix,
`-bot` suffix). `Median h` is `createdAt`→`mergedAt`. `%<24h` is strict.
Thin samples (n<10) are widened to 90 days (2026-08-24 →) and labeled.

Canonical fetch, paginated with `after:$after` until `hasNextPage=false`:

```
gh api graphql -f 'query=query($q:String!,$after:String){search(query:$q,type:ISSUE,first:100,after:$after){issueCount pageInfo{hasNextPage endCursor} nodes{... on PullRequest{number title createdAt mergedAt authorAssociation author{login}}}}}' -f 'q=repo:<slug> is:pr is:merged merged:>=2026-10-23'
```

Local computation: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/tgtcheck/analyze.py`
(`python3 analyze.py tres:Tresjs/tres vue:vuejs/core vite:vitejs/vite`,
`python3 analyze.py tres90:Tresjs/tres`).

## Verdict

- **Tresjs/tres — NO-GO.** 2 community PRs in 30 days, median 863.9h, 0 within
  24h. Even widened to 90 days: 5 PRs, median 429.4h, 0 within 24h. 76/76 of
  those PRs are MEMBER or CONTRIBUTOR, CODEOWNERS is `* @alvarosabu`, and the
  gate needs an issue-first discussion plus core-team approval. This is a
  maintainer-run repo, not an outsider lane.
- **vuejs/core — CONDITIONAL,** the best of the three. 13.2h median, 66.7%
  within 24h, trend improving, no CLA/DCO and no AI ban. Conditions: 0 starter
  issues, 32/63 PRs from two authors, and an 11-check matrix with e2e, DTS and
  Windows. Enter only with a repro-backed fix and a test.
- **vitejs/vite — CONDITIONAL,** behind Vue. 43.8h raw / 53.0h cleaned median,
  48% of community PRs from one author, an explicit AI policy that may close a
  PR for undisclosed or LLM-written work, and 18 observed check names. No
  permission needed to work on an issue, but the gate is heavier than Vue's.

## Evidence — Tresjs/tres

1. FAIL — community sample is effectively empty. 25 PRs merged in 30 days;
   only 2 from the community (`authorAssociation`: MEMBER 18, CONTRIBUTOR 7).
   Median 863.9h, quartiles 860.9 / 863.9 / 866.9h, range 857.9–869.8h,
   0/2 within 24h, 0/2 within 72h. Both are `felixschwamm` (#1499 merged
   2026-10-28T21:57:53Z, #1498 merged 2026-10-28T10:01:15Z). The repo's last
   merge of any kind is 2026-11-22T17:05:36Z, but that is a MEMBER PR — the
   repo is active, the outsider lane is not. [F] canonical GraphQL query with
   `repo:Tresjs/tres` plus local `analyze.py`

2. FAIL — widening to 90 days does not rescue it. 76 PRs merged since
   2026-08-24; 5 from the community (MEMBER 64, CONTRIBUTOR 12). Median 429.4h,
   quartiles 72.3 / 429.4 / 857.9h, range 66.2–869.8h, 0/5 within 24h, 1/5
   within 72h. `felixschwamm` 2, `sandros94` 2, `Jungzl` 1. The same 90-day
   window is 64/76 MEMBER-authored, and `sandros94` is the reviewer on #1496
   — [I] the "community" slice is team-adjacent, not a genuine outsider lane.
   No bump/release PRs to strip: cleaned median is unchanged at 429.4h. [F]
   `gh api graphql -f 'query=...' -f 'q=repo:Tresjs/tres is:pr is:merged merged:>=2026-08-24'`
   plus `python3 analyze.py tres90:Tresjs/tres`

3. FAIL — the contribution gate is a maintainer gate. Fork required, branch
   from `main`, conventional commits, `pnpm test` + `pnpm lint` + `pnpm
   typecheck`, issue first for major features, screenshots/videos for visual
   changes, and "At least one core team member must review and approve the PR
   before merging." `.github/CODEOWNERS` is `* @alvarosabu`. No CLA or DCO text
   found. [F] `gh api repos/Tresjs/tres/contents/CONTRIBUTING.md`,
   `gh api repos/Tresjs/tres/contents/.github/CODEOWNERS`

4. PASS — agent-friendly policy, but it does not change the latency. Root
   `AGENTS.md` tells agents to try `llms.txt`/`llms-full.txt` first, never guess
   URLs, read `CONTEXT-MAP.md` before naming domain concepts, and shares
   skills/hooks across Claude Code, Codex and Cursor. `.github/workflows/claude.yml`
   runs `anthropics/claude-code-action` on `@claude`. No anti-AI clause. No
   `CONTRIBUTING.md`-level CLA/DCO. [F]
   `gh api repos/Tresjs/tres/contents/AGENTS.md`,
   `gh api repos/Tresjs/tres/contents/.github/workflows/claude.yml`

5. PASS — starter issues exist but are stale. 4 open `good first issue`, newest
   #1104 updated 2026-04-08 with 0 comments, then #1301 2026-02-10, #1110
   assigned, #815 2024-09-06. 7 open `help wanted`, newest #312 updated
   2026-10-22 but assigned to `alvarosabu`; 4/7 assigned and the 3 unassigned
   are all from 2024. A 2026-11 starter issue does not exist. [F]
   `gh api graphql -f 'query=query($q:String!){search(query:$q,type:ISSUE,first:10){issueCount nodes{... on Issue{number title updatedAt comments(first:1){totalCount} assignees(first:1){nodes{login}}}}}}' -f 'q=repo:Tresjs/tres is:issue is:open label:"good first issue" sort:updated-desc'`
   (and the `help wanted` variant)

6. PASS — CI is modest: 8 check names observed on #1498 (`build`, `ci`,
   `Continuous Releases`, `dependency-review`, `Header rules`, `Pages changed`,
   `Redirect rules`, `Validate PR title`). No macOS/Linux matrix. Branch
   protection API returned 404, so "required" is inferred from observed
   checks. [F] `gh api repos/Tresjs/tres/pulls/1498 --jq '.head.sha' | xargs -I{} gh api repos/Tresjs/tres/commits/{}/check-runs --jq '.check_runs[].name' | sort -u`,
   `gh api repos/Tresjs/tres/branches/main/protection` → 404

7. PASS — reviews are substantive, not rubber stamps. On #1498 `alvarosabu`
   flagged an unguarded `process.env.NODE_ENV` that throws in a browser with
   no bundler define and asked for the `typeof process !== 'undefined'` guard
   used in `utils/logger.ts`. On #1496 he traced shadow props leaking into the
   `ContactShadows` primitive (`position` overriding floor placement);
   `sandros94` replied with a better approach — `pick(shadows, Object.keys(...))`
   instead of a second hand-kept list. This is real engineering scrutiny, but
   it is also a small-team single-reviewer gate. [F]
   `gh api repos/Tresjs/tres/pulls/1498/comments --jq '.[] | "\(.user.login): \(.body[0:300])"'`,
   `gh api repos/Tresjs/tres/pulls/1496/comments`

8. PASS — metadata is clean. `default_branch=main`, `archived=false`, MIT,
   pushed 2026-11-22T17:05:38Z. No stale bot in `CONTRIBUTING.md`; issues with
   `needs reproduction`, `waiting for author` or `needs-translations` may be
   closed after 30 days of inactivity. [F]
   `gh api repos/Tresjs/tres --jq '"default_branch=\(.default_branch) archived=\(.archived) license=\(.license.spdx_id) pushed_at=\(.pushed_at)"'`,
   `gh api repos/Tresjs/tres/contents/CONTRIBUTING.md`

## Evidence — vuejs/core

9. PASS — fastest of the three and the trend is improving. 190 PRs merged in
   30 days; 63 from the community (MEMBER 114, CONTRIBUTOR 67, NONE 9). Median
   13.2h, quartiles 7.8 / 13.2 / 43.9h, range 0.0–478.8h, 42/63 (66.7%)
   within 24h, 54/63 (85.7%) within 72h. Merged before 2026-11-07: n=26,
   median 16.6h; on/after: n=37, median 12.7h. Last merge 2026-11-20T09:46:15Z.
   [F] canonical GraphQL query with `repo:vuejs/core` plus `analyze.py`

10. PASS — cleaning does not damage the case. 3 PRs whose titles contain a
    bump/sync word removed (#16094, #16013, #15870); cleaned n=60, median 12.8h,
    41/60 (68.3%) within 24h, 53/60 (88.3%) within 72h. [F] same dataset

11. WARN — the headline is two-author skewed. `ValentinYoushkevich` 21 and
    `jrandolf` 11 own 32/63 (51%) of community PRs. Drop both: n=31, median
    15.7h, quartiles 9.4 / 15.7 / 79.6h, 16/31 (51.6%) within 24h, 23/31
    (74.2%) within 72h. Still fast, but a first-timer should plan against
    15.7h/52%, not 13.2h/67%. [F] same dataset

12. WARN — no starter issues at all. 0 open `good first issue` and 0 open
    `help wanted`. Entry requires finding your own repro and issue. [F]
    `gh api graphql -f 'query=query($q:String!){search(query:$q,type:ISSUE,first:10){issueCount}}' -f 'q=repo:vuejs/core is:issue is:open label:"good first issue"'`
    (and `help wanted`)

13. WARN — gate is real but not hostile. No root `CONTRIBUTING.md`, no PR
    template, no CODEOWNERS; `.github/contributing.md` exists. Features target
    `minor`, fixes target `main`, "Allow edits from maintainers" requested,
    no permission needed to work on an open issue. No CLA/DCO or anti-AI clause
    found in that file. 11 check names observed on #15939, including
    `test / e2e-test`, `test / lint-and-test-dts`, `test / unit-test-windows`
    and `autofix`; bots `pkg-pr-new` and `github-actions` post a StackBlitz
    link and a size report. Branch protection API 404. macOS CI is not in the
    observed unit-test names. [F]
    `gh api repos/vuejs/core/contents/.github/contributing.md`,
    `gh api repos/vuejs/core/pulls/15939 --jq '.head.sha' | xargs -I{} gh api repos/vuejs/core/commits/{}/check-runs --jq '.check_runs[].name' | sort -u`,
    `gh api repos/vuejs/core/branches/main/protection` → 404

14. PASS — reviews are light-to-absent, CI and ecosystem checks do the gating.
    #15939 has 0 formal reviews, 0 review comments and only bot issue comments;
    its timeline cross-references #15982 and #16115. Maintainer `edison1105`
    posts `/ecosystem-ci run` on community PR #16362. No reviewer-pushback
    pattern was found in the sample. [F]
    `gh api repos/vuejs/core/pulls/15939/reviews --jq 'length'`,
    `gh api repos/vuejs/core/pulls/15939/comments --jq 'length'`,
    `gh api repos/vuejs/core/issues/15939/timeline --paginate --jq '.[] | select(.event=="cross-referenced") | .source.issue.number'`,
    `gh api repos/vuejs/core/issues/16362/comments --jq '.[] | select(.user.login | test("bot") | not) | "\(.user.login): \(.body[0:200])"'`

15. PASS — metadata clean. `main`, not archived, MIT, pushed
    2026-11-21T22:57:41Z. No CLA/DCO/AI-policy terms in `.github/contributing.md`.
    [F] `gh api repos/vuejs/core --jq '"default_branch=\(.default_branch) archived=\(.archived) license=\(.license.spdx_id) pushed_at=\(.pushed_at)"'`

## Evidence — vitejs/vite

16. WARN — raw median looks fast but is bot-contaminated. 130 PRs merged in
    30 days (`authorAssociation`: CONTRIBUTOR 71, MEMBER 59). 8 `release:` PRs
    by `github-actions` were mislabeled CONTRIBUTOR and are excluded as bots.
    The remaining 52 community PRs: median 43.8h, quartiles 19.5 / 43.8 /
    144.7h, range 0.6–6969.8h, 18/52 (34.6%) within 24h, 34/52 (65.4%)
    within 72h. Last merge 2026-11-20T11:05:07Z. [F] canonical GraphQL query
    with `repo:vitejs/vite` plus `analyze.py` with `github-actions` in
    `BOT_LOGINS`

17. FAIL — cleaning makes it slower, not faster. 12 bump/release/sync PRs
    removed; cleaned n=48, median 53.0h, 16/48 (33.3%) within 24h, 30/48
    (62.5%) within 72h. The fast tail was machine-generated release PRs.
    [F] same dataset

18. FAIL — one author owns half the lane. `btea` has 25/52 (48%) of community
    PRs. Drop that author: n=27, median 56.1h, quartiles 24.5 / 56.1 / 347.4h,
    7/27 (25.9%) within 24h, 15/27 (55.6%) within 72h. The 6969.8h outlier
    survives the filter. On the full 52-PR series the second half is faster
    (n=17, 55.5h → n=35, 31.3h), so direction is right from a bad baseline.
    [F] same dataset

19. FAIL — AI policy is explicit and enforceable by closure. `CONTRIBUTING.md`
    §AI Policy: "Never let an LLM speak for you" (own words in comments, issues
    and PR descriptions) and "Never let an LLM think for you" (only submit work
    you fully understand and can explain); "If we find that these principles
    were not followed, we may close the issue or pull request directly." The
    PR template repeats the disclosure requirement. No CLA/DCO text found.
    [F] `gh api repos/vitejs/vite/contents/CONTRIBUTING.md`,
    `gh api repos/vitejs/vite/contents/.github/PULL_REQUEST_TEMPLATE.md`

20. WARN — no starter issues and a heavier gate. 0 open `good first issue`,
    0 open `help wanted`. Fork, topic branch from `main`, pnpm, tests required,
    conventional-commit title, oxfmt via simple-git-hooks; "You do not need to
    ask for permission to work on an open issue." 18 check names observed on
    #24020, including a Build&Test matrix over node 20/22/24/26 and
    ubuntu/windows/macos, `Lint`, `Run zizmor`, `zizmor`, `Semantic Pull
    Request`, `preview`, `Get changed files` and `Graphite / AI Reviews`.
    No CODEOWNERS or AGENTS.md (both 404). Branch protection 404. [F]
    `gh api repos/vitejs/vite/contents/CONTRIBUTING.md`,
    `gh api repos/vitejs/vite/pulls/24020 --jq '.head.sha' | xargs -I{} gh api repos/vitejs/vite/commits/{}/check-runs --jq '.check_runs[].name' | sort -u`,
    `gh api repos/vitejs/vite/branches/main/protection` → 404

21. PASS — reviewers engage deeply and approvals are fast once aligned.
    `sapphi-red` approved #24020 with "Thanks!" after a multi-turn design
    discussion about splitting `_createServer` and moving environment init
    into the try; on #23861 she added failing tests and pushed a different fix
    after finding bugs; on #21483 a team meeting decided the fallback behavior
    and she updated the code; on #23292 `bluwy` dismissed a review with "Have
    one comment but not a blocker, so approving." [F]
    `gh api repos/vitejs/vite/issues/24020/comments --jq '.[] | select(.user.login | test("bot") | not) | "\(.user.login): \(.body[0:230])"'`,
    `gh api repos/vitejs/vite/pulls/24020/reviews --jq '.[] | "\(.user.login) \(.state): \(.body[0:120])"'`

22. PASS — metadata clean. `main`, not archived, MIT, pushed
    2026-11-20T23:52:48Z. All three targets have a last merged PR inside
    2026-11-20…22 and are not archived, so the "repo topped a scan but is
    retired" failure from `ULTIMATE.md` §16 does not apply. [F]
    `gh api repos/vitejs/vite --jq '"default_branch=\(.default_branch) archived=\(.archived) license=\(.license.spdx_id) pushed_at=\(.pushed_at)"'`

## Strongest contrary cases

- **Tres — case for GO:** it is the only one of the three with an agent-facing
  `AGENTS.md`, an `llms.txt` documentation path, a `@claude` workflow, 4 open
  `good first issue` issues, a light 8-check CI and genuinely rigorous
  maintainers. Answer: those are onboarding aids, not merge capacity. 2
  community PRs in 30 days at 863.9h median, 90-day median 429.4h with 0/5
  under 24h, and a single named CODEOWNER with mandatory approval mean a
  correct PR can still sit for weeks. The starter issues were last touched in
  April 2026 or earlier. [I] from items 1–8

- **Vue — case for GO:** 13.2h median, 66.7% under 24h, improving trend, no
  CLA, no AI ban, no PR template and real maintainer throughput (190 merges in
  30 days). Answer: 51% of that lane belongs to two authors, starter issues are
  zero, and the cleaned outsider median is 15.7h with 52% under 24h, with e2e,
  DTS and Windows checks plus an ecosystem-CI trigger after merge. That is a
  good target for a found bug, not a turnkey first PR. CONDITIONAL holds. [I]
  from items 9–15

- **Vite — case for GO:** "you do not need to ask for permission to work on an
  open issue", fast raw median, a second-half trend from 55.5h to 31.3h, and
  maintainers who review deeply and approve quickly. Answer: the raw 43.8h is
  inflated by 8 bot releases; the honest cleaned median is 53.0h and 56.1h
  without `btea`, only 26–33% land within 24h, the AI policy can close a PR for
  LLM-written prose, and 18 check names include a 12-cell OS/node matrix plus
  an AI review bot. CONDITIONAL, below Vue. [I] from items 16–22

## Where this ranks

Inserted into the 33-repo master table in `docs/oss-mergeability-2026-11-17.md`
(median h, bump-cleaned where available):

- `vuejs/core` 12.8h — 7th of the credible head, behind ant-design 5.2h, refine
  5.4h, nuxt 6.3h, immich 6.8h, zustand 8.6h and React cheatsheets 10.5h, ahead
  of payload 17.7h. The only framework core in the fast tier.
- `vitejs/vite` 53.0h — middle of the table, effectively tied with
  facebook/react 53.3h and far behind nuxt 6.3h in the same framework cluster.
- `Tresjs/tres` 863.9h — third-slowest of 33, ahead of only Graphite 993h and
  zod 1989h, and worse than the previously rejected mui/material-ui 189.8h.
  [I] from this file's items 1, 10, 17 and the cited local docs

## Pick and fork

- **Pick:** `vuejs/core`, conditional on bringing a repro-backed fix with a
  test and accepting a 15.7h/52% outsider baseline. It has the fastest honest
  median, no CLA, no AI ban and an improving trend.
- **Fork:** keep the existing shortlist fast lane (ant-design / refine / nuxt /
  immich) as the default spend. Do not open a cold first PR in Tres; take Vite
  only for a Vite-specific fix where the AI disclosure and 18-check matrix are
  acceptable. [I]
