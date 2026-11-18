# radix-ui/primitives: target check (2026-11-18)

Scope: read-only target evaluation. Answers whether `radix-ui/primitives`
belongs on the shortlist. No clone, fork, push, PR or issue comment.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

All numbers measured 2026-11-18 UTC. "Community PR" excludes author
associations `MEMBER`, `OWNER`, `COLLABORATOR`, bot logins, and titles
containing `New release` / `bump` / `dependabot` / `renovate`.

## Verdict

NO-GO — zero community merges in the last 30 days, no maintainer activity
since 2026-10-14, and 156 open PRs with no reviewer. The shortlist's 828h
median is not reproducible from primary data: the correct current figure is
0 merges / median undefined for 30d, and 1193.9h over 60–90d.

## Evidence

### 1. Community health

1. FAIL — 0 merged PRs in the 30 days 2026-10-19 → 2026-11-18. Median
   opened→merged for community PRs in that window: undefined (n=0). [F]
   `gh api graphql -f query='query { search(query:"repo:radix-ui/primitives is:pr is:merged merged:>=2026-10-19", type:ISSUE, first:100) { issueCount } }'`
   returns `issueCount: 0`. REST cross-check:
   `gh api "repos/radix-ui/primitives/pulls?state=closed&sort=updated&direction=desc&per_page=15"`
   shows every recent closed PR has `merged_at: null`; the newest merged item
   is #4215, `merged_at 2026-10-14T13:21:55Z`, merged by `chaance`.

2. FAIL — 60–90d window: 19 community PRs merged, median 1193.9h (~49.8d),
   range 0.03h–10906.8h, 5 of 19 under 24h. 180d: 38 PRs, median 2465.4h.
   365d: 39 PRs, median 2357.3h. [F] GraphQL search
   `is:pr is:merged sort:merged-desc`, 300 nodes, paginated; latency computed
   from each node's `createdAt` and `mergedAt`. Endpoint:
   `gh api graphql -f query='query($after:String){search(query:"repo:radix-ui/primitives is:pr is:merged sort:merged-desc",type:ISSUE,first:100,after:$after){pageInfo{hasNextPage endCursor}nodes{... on PullRequest{number author{login} authorAssociation createdAt mergedAt title}}}}'`

3. FAIL — trend is a hard stop, not a slowdown. All 19 community merges in
   the 60d window landed on or before 2026-10-14. Monthly community merges:
   2026-10 = 19, 2026-07 = 1, 2026-06 = 13, 2026-05 = 5. Zero from
   2026-10-15 to 2026-11-18. [F] same GraphQL endpoint as (2).

4. FAIL — the repo is frozen. `pushed_at: 2026-10-14T21:52:47Z`;
   `gh api "repos/radix-ui/primitives/commits?sha=main&since=2026-10-15T00:00:00Z"`
   returns zero commits. The last maintainer comments are all 2026-10-14
   (`chaance` on #4116, #3642, #4105). 300 repo events back to 2026-10-25
   contain zero events from `chaance`, `lucasmotta` or `hadihallak`. [F]
   `gh api repos/radix-ui/primitives`,
   `gh api "repos/radix-ui/primitives/issues/comments?sort=updated&direction=desc&per_page=100"`,
   `gh api "repos/radix-ui/primitives/events?per_page=100&page={1,2,3}"`.

5. FAIL — backlog is growing with no intake. 156 open PRs and 144 open issues.
   55 PRs were opened since 2026-10-19 by 40 distinct users (53 `NONE`,
   2 `CONTRIBUTOR`); 0 merged, 9 closed, 46 still open. [F]
   `gh api "search/issues?q=repo%3Aradix-ui%2Fprimitives+is%3Apr+is%3Aopen&per_page=1"` → 156,
   `gh api "search/issues?q=repo%3Aradix-ui%2Fprimitives+is%3Aissue+is%3Aopen&per_page=1"` → 144,
   `gh api "repos/radix-ui/primitives/pulls?state=all&sort=created&direction=desc&per_page=100&page={1,2}"`.

6. FAIL — no starter lane. Zero open issues carry `good first issue` or
   `help wanted`. Of 144 open issues, 133 were authored by `NONE` accounts
   and 11 by `CONTRIBUTOR`; none by a member. Nothing has been triaged in
   the last 30 days. [F]
   `gh api "repos/radix-ui/primitives/issues?state=open&sort=updated&direction=desc&per_page=100&page={1..5}"`.

7. FYI — the shortlist records `radix-ui/primitives 828h` measured
   2026-11-16 (`targets/shortlist.md:21`). I cannot reproduce that figure
   from the API. Every window I measured ending 2026-11-18 is either 0
   merges (30d) or ≥1193.9h (60–90d). The recorded number is not a reason
   to keep the target. [F] endpoints in (1) and (2).

### 2. Contribution barriers

8. PASS — no CLA and no DCO requirement found in primary sources. No CLA
   check appears in the 5 checks on the last merged community PR; 0 of the
   last 20 `main` commits contain `Signed-off-by`. Neither `CONTRIBUTING.md`
   nor the PR template mentions a CLA or DCO. [F]
   `gh api repos/radix-ui/primitives/commits/9dd575fd28a21a77ed39f7e552b4da39b06e3f95/check-runs`,
   `gh api "repos/radix-ui/primitives/commits?sha=main&per_page=20"`,
   `gh api repos/radix-ui/primitives/contents/.github/CONTRIBUTING.md`,
   `gh api repos/radix-ui/primitives/contents/.github/PULL_REQUEST_TEMPLATE.md`.

9. PASS — no AI-assisted contribution policy. `AGENTS.md`,
   `.github/CONTRIBUTING.md` and the PR template contain no AI ban and no
   AI-disclosure rule. AI-marked PRs exist and were not rejected on policy
   (#4234–#4242 carry "Generated with Claude Code"; all 9 were closed by
   their own author ~2 minutes after opening, not by a maintainer). [F]
   `gh api repos/radix-ui/primitives/contents/AGENTS.md`,
   `gh api repos/radix-ui/primitives/issues/4238`,
   `gh api repos/radix-ui/primitives/issues/4242`.

10. FAIL — real work gates. `AGENTS.md` requires pnpm + TypeScript only, a
    changeset for changed packages, `pnpm format:check`, `pnpm lint`,
    `pnpm test`, `pnpm types:check`. Commit and PR titles take a package
    prefix (e.g. `dialog: Fix ...`) and explicitly avoid Conventional Commit
    form. The PR template asks for a meaningful package-named title, tests,
    Storybook examples and self-review. `CODEOWNERS` names
    `@lucasmotta @hadihallak @chaance`. [F]
    `gh api repos/radix-ui/primitives/contents/AGENTS.md`,
    `gh api repos/radix-ui/primitives/contents/.github/CODEOWNERS`,
    `gh api repos/radix-ui/primitives/contents/.github/PULL_REQUEST_TEMPLATE.md`.

11. FAIL — CI is broad. The last merged community PR had 5 green checks:
    `build` (lint + composed-refs check + build), `unit-test`, `e2e-test`
    (Playwright), `chromatic-deployment`, `RSC/SSR import guard`. All CI
    jobs run `ubuntu-latest`; there is no macOS runner. [F]
    `gh api repos/radix-ui/primitives/contents/.github/workflows/build.yml`,
    `gh api repos/radix-ui/primitives/contents/.github/workflows/chromatic.yml`,
    `gh api repos/radix-ui/primitives/contents/.github/workflows/ssr.yml`,
    `gh api repos/radix-ui/primitives/commits/9dd575fd28a21a77ed39f7e552b4da39b06e3f95/check-runs`.

12. FYI — no branch protection rules are visible. REST returns 404 and
    GraphQL `branchProtectionRules` is empty. Base branch convention is
    unambiguous: all 156 open PRs target `main`; `.github/workflows/build.yml`
    also builds `stable`, and `publish.yml` opens backport PRs from `stable`
    to `main`. [F]
    `gh api repos/radix-ui/primitives/branches/main/protection`,
    `gh api graphql -f query='query { repository(owner:"radix-ui",name:"primitives") { branchProtectionRules(first:10){nodes{pattern requiredStatusCheckContexts}} } }'`,
    `gh api "repos/radix-ui/primitives/pulls?state=open&per_page=100&page={1,2}"`.

### 3. Interaction limits / concurrent-open-PR caps

13. FAIL to find one, with a caveat. The org interaction-limit endpoint
    requires admin rights and returned 403, so the setting cannot be read
    anonymously. No public signal of a cap exists: searches for `too many
    open pull requests` and `rate limit` in repo issues return 0; 125 open
    PRs come from `NONE` accounts; 40 distinct users opened PRs in the last
    30 days; `maricastroc`, `waterWang`, `lalexdotcom`, `katyayni241`,
    `Doomguy-BFG9000` and `TTNAN` each hold 2–4 open PRs. No user was
    observed being blocked for PR volume. [F]/[I]
    `gh api orgs/radix-ui/interaction-limits` → 403,
    `gh api "search/issues?q=repo:radix-ui/primitives+%22too+many+open+pull+requests%22"` → 0,
    `gh api "search/issues?q=repo:radix-ui/primitives+%22rate+limit%22"` → 0,
    `gh api "repos/radix-ui/primitives/pulls?state=open&per_page=100&page={1,2}"`.

14. FAIL — the effective cap is human, not programmatic: 55 new PRs in 30
    days, 0 merges, 0 maintainer events. An open PR here is a queue ticket,
    not a path to merge. [I] from (4) and (5).

### 4. Candidate issues

All four below are OPEN, unassigned, unlabeled, and have no cross-referenced
open PR (checked both PR-body references across all 156 open PRs and the
GraphQL `CrossReferencedEvent` timeline for all 144 open issues). None has a
maintainer comment — the "recent maintainer activity" requirement cannot be
satisfied anywhere in this repo in the last 30 days. [F]
`gh api graphql -f query='query{repository(owner:"radix-ui",name:"primitives"){i4303:issue(number:4303){timeline(first:100){nodes{... on CrossReferencedEvent{source{... on PullRequest{number state}}}}}} ...}}'`

1. #4303 — "[Tooltip] Returning focus or hover to the trigger during the
   exit animation opens the tooltip and immediately closes it".
   State OPEN; labels none; created 2026-11-18T17:19:55Z; updated same;
   assignee none; cross-referenced PRs none. Fit: newest issue, full JSX
   repro with observable `data-state` and `aria-describedby` assertions,
   keyboard + pointer steps, reproducible in a macOS browser. No maintainer
   activity. [F] `gh api repos/radix-ui/primitives/issues/4303`.

2. #3962 — "[Select] VoiceOver announces wrong items count in Chrome".
   State OPEN; labels none; created/updated 2026-06-11T13:34:49Z; assignee
   none; cross-referenced PRs none. Fit: macOS VoiceOver + Chrome repro on
   the public Radix docs fruit Select, with expected announcement strings
   and a stated Safari/NVDA control. Narrow a11y DOM fix; no maintainer
   activity. [F] `gh api repos/radix-ui/primitives/issues/3962`.

3. #3786 — "`NavigationMenuContent` when `forceMount` has no `data-state`
   attribute when used with `NavigationMenuViewport`".
   State OPEN; labels none; created/updated 2026-01-08T13:12:02Z; assignee
   none; cross-referenced PRs none. Fit: one missing attribute, CodeSandbox
   repro, reporter points at the exact source line and mounter; testable in
   Chrome on macOS. No maintainer activity. [F]
   `gh api repos/radix-ui/primitives/issues/3786`.

4. #3652 — "[Tooltip] Content needs additional hover to display when
   trigger changes position and icon on click event".
   State OPEN; labels none; created/updated 2025-08-12T18:43:48Z; assignee
   none; cross-referenced PRs none. Fit: visual repro video + CodeSandbox,
   single interaction bug; weaker than the top three because the cause is
   unconfirmed. [F] `gh api repos/radix-ui/primitives/issues/3652`.

Claimed for contrast: #4299 → open PR #4300; #4297 → #4302; #4294 → #4296;
#4280 → #4281; #4277 → #4278; #4273 → #4284; #4268 → #4271; #4217 → #4218.
Nearly every November issue already has an open PR. [F] issue timeline
cross-references via `gh api repos/radix-ui/primitives/issues/{n}/timeline`.

### 5. Verdict

NO-GO.

Strongest contrary case: the 60–90d data shows maintainers CAN merge fast —
5 of 19 community PRs merged under 24h, including #4205 in 2 minutes and
#4201 in 11 minutes, and the shortlist recorded 828h. Answer: that burst was
a single cleanup sprint ending 2026-10-14. Since then there have been 0
merges in 35 days, 0 commits on `main`, 0 maintainer events in 300 repo
events back to 10/25, and 156 unanswered open PRs. A perfect PR has no
reviewer to land it. [F]/[I] endpoints in (1)–(4).

Second contrary case: no CLA, no DCO, no AI ban, and a documented local
checklist make the work itself easy. Answer: process friction is not the
binding constraint here — maintainer presence is. [I]

## Consequence

Keep `radix-ui/primitives` on the rejected list. Re-check only if a
maintainer resumes merging (a new `main` commit or a community PR merge after
2026-10-14). If it does revive, enter through #4303 or #3786 with the exact
`AGENTS.md` checklist: package-prefixed title, no Conventional Commit form,
changeset, and all four pnpm gates green.
