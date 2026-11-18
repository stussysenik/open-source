# mui/material-ui: target check (2026-11-18)

Scope: read-only evaluation of `mui/material-ui` as an OSS contribution target.
No clone, fork, push, PR, issue comment or repo file change.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

Merge window: 2026-10-19 to 2026-11-18 (30 days before today).
Community PR = `authorAssociation` in `NONE`, `CONTRIBUTOR`,
`FIRST_TIME_CONTRIBUTOR`, `FIRST_TIMER`, bots excluded.

## Verdict

NO-GO — keep `mui/material-ui` on the rejected list. Community PRs take a
median 168.7h (189.8h after removing infra bumps), only 15% of substantive
community PRs land within 24h, the trend is getting slower, there are 0 open
`good first issue` issues, and the PR gate needs a maintainer-applied label
plus a 21-check CI matrix. A 25-issue unclaimed a11y backlog is real work but
does not repay a ~8-day merge latency.

## Evidence

1. FAIL — already rejected. `targets/shortlist.md` line 22 records
   `mui/material-ui 139h — too slow to be worth the ramp` (measured
   2026-11-16). This re-measurement confirms it. [F] local file read

2. FAIL — community merge speed is slow. 255 PRs merged in the window; 54 from
   the community. Median `createdAt`→`mergedAt` 168.7h, quartiles
   38.8 / 168.7 / 222.3h, 12/54 (22%) within 24h, 19/54 within 72h,
   range 0.0–1289.5h. [F]
   `gh api graphql -f 'query=search(query:"repo:mui/material-ui is:pr is:merged merged:>=2026-10-19", type: ISSUE, first:100)'`
   (3 pages, all 255 nodes)

3. FAIL — the fast tail is mostly infrastructure. Removing 7 bumps/syncs
   (#49688, #49685, #49620, #49614, #49594, #49583, #49350) leaves 47 PRs:
   median 189.8h, 7/47 (15%) within 24h, 14/47 within 72h, min 2.3h.
   5 of the 12 sub-24h PRs were `brijeshb42` bump/sync PRs. Top community
   authors are repeat contributors (Marve10s 8, brijeshb42 8, kkatalz 5).
   [F] same GraphQL dataset

4. FAIL — trend is worsening, not improving. Community PRs merged before
   2026-11-03: n=24, median 134.9h. Merged on/after 2026-11-03: n=30,
   median 208.3h. Cleaned series: 139.5h → 211.8h. [F] same dataset

5. FAIL — starter issues are thin. 0 open `good first issue` issues. 32 open
   `ready to take` issues, newest updated 2026-10-02, many assigned or with a
   PR. The 5 freshest `status: waiting for maintainer` issues already have
   open PRs: #49825→#49826, #49753→#49754, #49755→#49756, #49751→#49758,
   #49746→#49747. [F]
   `gh api graphql -f 'query=search(query:"repo:mui/material-ui is:issue is:open label:\"good first issue\"", type: ISSUE, first:100)'`
   and the equivalent `label:"ready to take"` / `label:"status: waiting for maintainer"` queries;
   `gh api -X GET search/issues -f q='repo:mui/material-ui is:pr <issue-number>'`

6. PASS — real unclaimed work exists. 31 a11y issues #49417–#49447 were
   created 2026-10-12 by maintainer automation `linear-code` under tracker
   #49260, each with an axe-test + `accessibility.md` + scorecard scope.
   25 have no PR and no claim comment: #49417, #49418, #49419, #49420,
   #49421, #49422, #49423, #49424, #49425, #49426, #49427, #49428, #49429,
   #49430, #49431, #49432, #49433, #49434, #49435, #49436, #49437, #49438,
   #49439, #49441, #49443. 3 have open PRs (#49440→#49472,
   #49442→#49834, #49446→#49835) and 3 are claimed (#49444, #49445, #49447).
   [F] `gh api repos/mui/material-ui/issues/<number>`,
   `gh api repos/mui/material-ui/issues/<number>/timeline?per_page=100` and
   `gh api -X GET search/issues -f q='repo:mui/material-ui is:pr <number>'`

7. FAIL — the obvious "real bug" #40096 is a breaking-change trap. Maintainer
   ZeeshanTamboli wrote 2023-12-25 that the ideal fix removes
   `skipFocusWhenDisabled`; Janpot wrote 2026-09-18 to fix it in the next
   major and rename the prop. Cross-refs: #48706 CLOSED, #49534 MERGED, no
   open PR. Not a first PR. [F]
   `gh api graphql -f 'query=...issue(number:40096){comments(first:100){nodes{createdAt author{login} body}} timelineItems{...}}'`

8. FAIL — #48729 has explicit maintainer pushback. mj12albert 2026-06-25:
   the APG behavior is optional and could change existing behavior.
   `github-actions` 2026-11-05: this is a request to extend `autoHighlight`,
   not a broken contract; a second ArrowUp is the workaround. No PR. [F]
   same endpoint with `issue(number:48729)`

9. FAIL — #32345 is old and design-bound. Opened 2022-04-17, 21 comments,
   last maintainer input 2025-05-09 is a CSS workaround, only cross-ref PR
   #36891 CLOSED. A fix needs a decision on endpoint label positioning. [I]
   [F] same endpoint with `issue(number:32345)` and
   `gh api -X GET search/issues -f q='repo:mui/material-ui is:pr 32345'`

10. FAIL — the contribution gate is heavy. Base branch `master`, topic branch
    off a fork, pnpm only, title `[product-name][Component] Imperative commit
    message`, tests required, TS declarations updated for prop changes, no
    breaking changes on `master`, branch not behind target, link the issue.
    PR template is one checkbox. `test-label-applied` requires at least 1
    label on every PR, and an outside contributor cannot self-apply labels.
    [F] `gh api repos/mui/material-ui/contents/CONTRIBUTING.md`,
    `gh api repos/mui/material-ui/contents/.github/PULL_REQUEST_TEMPLATE.md`,
    `gh api repos/mui/material-ui/contents/.github/workflows/check-if-pr-has-label.yml`

11. FAIL — CI is broad. PR #49762 head `dcd740a` carries 13 CircleCI/Netlify/
    Argos statuses (test_e2e, test_lint, test_types, test_regressions,
    test_unit, test_bundle_size_monitor, test_static, test_browser,
    test_benchmark, test_browser_legacy, test_e2e_website, argos,
    deploy/netlify) and 8 check-runs including `test-dev` on macOS, Ubuntu
    and Windows plus `main` and `test-label-applied`. macOS CI exists; branch
    protection/rulesets API returned 404, so "required" is inferred from
    observed checks. [F]
    `gh api repos/mui/material-ui/pulls/49762`,
    `gh api repos/mui/material-ui/commits/dcd740a1f8275c49a4e020a7922e1690576601a9/status`,
    `gh api repos/mui/material-ui/commits/dcd740a1f8275c49a4e020a7922e1690576601a9/check-runs?per_page=100`,
    `gh api repos/mui/material-ui/branches/master/protection`

12. PASS — no CLA, DCO, AI-contribution ban, CODEOWNERS or open-PR cap.
    `CONTRIBUTING.md` and the PR template contain no CLA/DCO/sign-off text;
    `AGENTS.md` is agent guidance (pnpm, `createRenderer()`/Chai BDD,
    one-level-deep imports, `interface` for props, `MUI:` error prefix,
    pre-PR checklist) with no AI ban. `.github/CODEOWNERS` is absent (404).
    Workflow lists in `mui/material-ui` and `mui/mui-public` have no
    CLA/DCO check. Issue searches for "too many pull requests" (0),
    "concurrent pull requests" (0) and "open pull requests limit" (1 noise
    hit, #30168 Bump rollup) find no interaction cap. [F]
    `gh api repos/mui/material-ui/contents/AGENTS.md`,
    `gh api repos/mui/material-ui/contents/.github/CODEOWNERS` → 404,
    `gh api repos/mui/material-ui/contents/.github/workflows`,
    `gh api repos/mui/mui-public/contents/.github/workflows`,
    `gh api graphql -f 'query=search(query:"repo:mui/material-ui \"too many pull requests\"", type: ISSUE, first:10)'`

13. PASS — stale bot is the effective concurrency limit: issues with
    `status: waiting for author` go stale after 7d and close 5d later; PRs go
    stale after 30d and close 15d later, drafts and `dependencies` exempt.
    A 14-day contribution loop stays inside it. [F]
    `gh api repos/mui/material-ui/contents/.github/workflows/no-response.yml`,
    `gh api repos/mui/mui-public/contents/.github/workflows/general_handle-stale-issues-and-prs.yml?ref=403aa0af96509c1caa250d62814d30a1dc32839c`

14. FAIL — strongest contrary case answered. The case for GO: 12 community
    PRs landed within 24h, macOS CI exists, no CLA, and 25 unclaimed a11y
    issues give a clear entry point. Answer: 5 of those 12 fast PRs are
    `brijeshb42` infra bumps/syncs, leaving 7/47 (15%) substantive; the
    cleaned median is 189.8h and the second half of the window is slower than
    the first; and the a11y issues require axe fixtures, a new
    `accessibility.md`, scorecard enrollment and VoiceOver/NVDA manual steps
    (NVDA needs Windows), so each is a multi-file change, not a quick fix.
    A 15% fast-lane rate does not justify learning a 21-check pnpm pipeline
    for an unresolved issue. [I] from items 3, 4, 6, 10, 11, 13

## Top candidate issues

Ranked for a hypothetical GO. All are OPEN, unassigned, created 2026-10-12,
labeled `accessibility`, with 0 comments and no target-repo PR. Their timeline
cross-references point at fork issues (for example `DeadantCo/material-ui#1370`
for #49419), which is a watch item, not a claim in the target repo. [F]
`gh api repos/mui/material-ui/issues/49419/timeline?per_page=100`

1. #49419 `[a11y][Tooltip] Assess WCAG 2.2 conformance`
   State OPEN. Labels `accessibility`. Created 2026-10-12T10:31:05Z,
   updated 2026-10-12T10:44:58Z. Assignee none. Cross-ref PRs none.
   Fit: smallest a11y scope — dismissible/hoverable/persistent checks on
   WCAG 1.4.13, keyboard focus and `describeChild`; VoiceOver with Safari is
   available on macOS, so only the NVDA half needs an honest limit note.
   Source: `gh api repos/mui/material-ui/issues/49419`

2. #49420 `[a11y][Snackbar] Assess WCAG 2.2 conformance`
   State OPEN. Labels `accessibility`. Created 2026-10-12T10:31:10Z,
   updated 2026-10-12T10:45:00Z. Assignee none. Cross-ref PRs none.
   Fit: bounded to 4.1.3 status messages, 2.2.1 timing and 2.4.3 action
   reachability; all manual steps are browser-testable on macOS.
   Source: `gh api repos/mui/material-ui/issues/49420`

3. #49433 `[a11y][Pagination] Assess WCAG 2.2 conformance`
   State OPEN. Labels `accessibility`. Created 2026-10-12T10:33:18Z,
   updated 2026-10-12T10:46:30Z. Assignee none. Cross-ref PRs none.
   Fit: mechanical checks — `nav` landmark name, `aria-current="page"`,
   `getItemAriaLabel`, 24×24 target size, 320px reflow; least ambiguous
   pass/fail of the batch.
   Source: `gh api repos/mui/material-ui/issues/49433`

Alternates: #49427 Tabs a11y (same batch, broader keyboard scope) and
#32345 Slider mark labels out of bounds (clear browser repro, but 2022
vintage and design-bound). #40096, #48729, #48678 and #49521 are explicitly
not candidates — breaking change, maintainer pushback, `v10.x` ramp and
"working as designed" respectively.

## Consequence

Keep the current lanes. Do not open a PR here. The next target decision should
come from the shortlist's fast lane, not from MUI's 189.8h cleaned median.
If the a11y backlog is ever worth taking, enter through #49419 with a RED axe
test on `master` and accept the 21-check gate and ~8-day merge as the price.
