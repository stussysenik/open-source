# carbon-design-system/carbon: target check (2026-11-18)

Scope: read-only evaluation of `carbon-design-system/carbon` as a new OSS
contribution target. No clone, fork, push, PR, issue comment, or code change.
All facts come from primary sources: GitHub REST/GraphQL API and first-party
repo files.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

## Verdict

NO-GO as a new contribution lane. 84 outsiders merged PRs in the 30d window,
but median merge latency is 130.8h with only 14/84 (17%) under 24h. That is
the same band as `mui/material-ui` (139h), which the shortlist rejected. The
fast lane exists (2.5h–20h) but belongs to tiny non-visual fixes; the labeled
starter issues here are mostly screen-reader QA or v12 work with a migration-doc
and design-review tax. No CLA, AI ban, or concurrent-PR cap was found, so the
policy surface is clean — the gate is speed and review load. **[I]**

## 1. Community health — merge speed

Window: `merged:>=2026-10-19` through 2026-11-18 (30 days). Source:
`POST https://api.github.com/graphql` with
`search(query: "repo:carbon-design-system/carbon is:pr is:merged merged:>=2026-10-19", type: ISSUE, first: 100)`,
paged twice (166 nodes). Cross-check endpoint:
`GET https://api.github.com/search/issues?q=repo:carbon-design-system/carbon+is:pr+is:merged+merged:%3E=2026-10-19`. **[F]**

| Metric | Value |
|---|---|
| Merged PRs in window | 166 |
| Author association `MEMBER` | 36 |
| Bots (`carbon-automation` 16, `renovate` 17, `dependabot` 13) | 46 |
| Community PRs (`CONTRIBUTOR`, non-bot) | 84, from 32 distinct authors |
| Median `createdAt` → `mergedAt` | **130.8h (5.45 days)** |
| ≤24h | 14/84 (17%) |
| ≤48h | 25/84 (30%) |
| Fastest | #23779 2.5h, #23799 3.3h, #23791 7.6h, #24090 8.3h, #23813 8.4h |
| Slowest | #22342 3443h, #22700 2529h, #22824 2056h, #23114 1992h, #23042 1760h |

Source for per-PR hours: same GraphQL query projecting `number`,
`authorAssociation`, `author.login`, `createdAt`, `mergedAt`. **[F]**

Secondary cohort, PRs *created* in the window and merged: 100 total, 41
community (non-bot), median 88.2h, 8/41 (20%) under 24h. Source:
`POST https://api.github.com/graphql` with
`search(query: "repo:carbon-design-system/carbon is:pr is:merged created:>=2026-10-19", type: ISSUE, first: 100)`. **[F]**

Trend is flat-to-worse, not improving. Median by ISO week of merge date:

| Week of merge | n | Median | ≤24h |
|---|---|---|---|
| 2026-W43 (Oct 19–25) | 24 | 83.4h | 25% |
| 2026-W44 (Oct 26–Nov 1) | 14 | 123.1h | 21% |
| 2026-W45 (Nov 2–8) | 13 | 88.2h | 8% |
| 2026-W46 (Nov 9–15) | 5 | 666.8h | 20% |
| 2026-W47 (Nov 16–18, partial) | 28 | 204.4h | 11% |

Source: same 166-node GraphQL result, grouped locally by `mergedAt` ISO week.
W46 has a small sample skewed by long-lived PRs; the slow tail is real — the
five slowest merges were opened 2–5 months before merging. **[F]/[I]**

Comparison to the shortlist (`targets/shortlist.md`): onlook 0.3h / 91%,
fumadocs 0.6h / 100%, openui 1.6h / 77%, redux-devtools 2.0h / 83%,
open-design 2.4h / 65%; rejected mui/material-ui 139h. Carbon's 130.8h / 17%
sits with the rejected tier. **[F]**

## 2. Contribution barriers

- **DCO required, no CLA found.** `CONTRIBUTING.md` → "Sign the DCO" links
  `carbon-design-system/carbon-dco`; a bot checks each PR and tells the author
  how to sign. `dco.yml` runs `cla-assistant/github-action` with
  `path-to-document: .../carbon-dco/blob/main/dco.md`, `use-dco-flag: true`,
  `allowlist: bot*`. Repo code search for "Contributor License Agreement"
  returned 0. Sources: `GET /repos/carbon-design-system/carbon/contents/.github/CONTRIBUTING.md`,
  `GET /repos/carbon-design-system/carbon/contents/.github/workflows/dco.yml`,
  `GET /repos/carbon-design-system/carbon-dco/contents/dco.md`,
  `GET /search/code?q=%22Contributor+License+Agreement%22+repo:carbon-design-system/carbon`. **[F]**
- **No AI-assisted-contribution rule found.** `AGENTS.md`, `CONTRIBUTING.md`,
  the PR template, `CODEOWNERS`, and the five issue templates contain no AI,
  LLM, or Copilot policy. Code searches for "AI-generated", "generative AI",
  "AI tools", "artificial intelligence" returned only component/story copy
  (e.g. `AILabel`, gradient tokens), no contribution rule. Unlike
  `immich-app/immich`, there is no LLM ban. Sources: files above plus
  `GET /search/code?q=%22generative+AI%22+repo:carbon-design-system/carbon`. **[F]**
- **Base branch: `main`.** `CONTRIBUTING.md` says branch from `main` and open
  the PR against the main repo. `ci.yml` runs on `main` and `next`.
  `automerge.yml` documents `next` as the v12 branch, merged from `main` nightly.
  Sources: `GET /repos/carbon-design-system/carbon/contents/.github/workflows/ci.yml`,
  `GET /repos/carbon-design-system/carbon/contents/.github/workflows/automerge.yml`. **[F]**
- **Approval bar: 2 developer approvals; +1 design approval for anything
  visual** (layout, styles, components, user interaction). External
  contributors get the same rule; maintainers apply the
  `status: visual review 🔍` label, remove it after design approval, then add
  `status: ready to merge 🎉`. Sources:
  `GET /repos/carbon-design-system/carbon/contents/.github/CONTRIBUTING.md`,
  `GET /repos/carbon-design-system/carbon/contents/docs/guides/reviewing-pull-requests.md`. **[F]**
- **PR template is enforced by CI.** `pull-request-template.yml` runs
  `actions/validate-pr-template` on `opened/reopened/ready_for_review/edited`
  for non-draft, non-bot PRs. The template requires a changelog, testing steps,
  and six checkboxes (diff review, docs/storybook, v12 migration, tests, a11y,
  cross-browser). Sources:
  `GET /repos/carbon-design-system/carbon/contents/.github/workflows/pull-request-template.yml`,
  `GET /repos/carbon-design-system/carbon/contents/.github/PULL_REQUEST_TEMPLATE.md`. **[F]**
- **CI surface is wide.** `ci.yml` jobs: `dedupe`, `format`, `lint`, `test`,
  `web-components-test`, `elements-previews`, `e2e`, `avt-build`, `avt-runner`,
  `avt`, `merge-playwright-reports`, `chromatic-react`, `react-storybook-preview`;
  triggered on `pull_request` and `merge_group`. Also `dco.yml`,
  `codeql-analysis.yml`, `mend-scan.yml`. Local stack: `.nvmrc` Node, Yarn
  workspaces, Lerna; `yarn install`, `yarn build`, `yarn test`; macOS setup
  notes in `CONTRIBUTING.md`. Sources:
  `GET /repos/carbon-design-system/carbon/contents/.github/workflows/ci.yml`,
  `GET /repos/carbon-design-system/carbon/contents/AGENTS.md`. **[F]**
- **Commit convention: commitlint.** `<type>(<scope>): <subject>`, header
  <72 chars, body lines <80 chars. Source:
  `GET /repos/carbon-design-system/carbon/contents/docs/developer-handbook.md`
  (§ Commit conventions). **[F]**
- **v12 changes carry a documentation tax.** `AGENTS.md` and the PR checklist
  require `docs/migration/v12.md` to be meaningfully updated for any change
  affecting v12 behavior, including `enable-v12-*` flags. Sources:
  `GET /repos/carbon-design-system/carbon/contents/AGENTS.md`,
  `GET /repos/carbon-design-system/carbon/contents/docs/working-with-v12.md`. **[F]**
- **Dual-flagship parity.** `AGENTS.md` requires equivalent React and Web
  Components behavior; a fix in one may need the other or a tracking issue.
  Source: `GET /repos/carbon-design-system/carbon/contents/AGENTS.md`. **[F]**
- **Claim rule, not assignment.** Only team members/core maintainers are
  assigned. To claim, comment on the issue; if no PR appears within two weeks,
  it is fair game again. Source:
  `GET /repos/carbon-design-system/carbon/contents/.github/CONTRIBUTING.md`
  (FAQ "Can you assign me to the issue I want to work on?"). **[F]**
- **Required branch protection could not be read.** `GET /repos/carbon-design-system/carbon/branches/main/protection`
  returned 404 (no admin access). The approval/CI rules above are what the
  repo's own docs and workflows state, not a verified branch-protection read. **[F]**

## 3. Interaction limits / concurrent-open-PR caps

No documented interaction limit, concurrent-open-PR cap, or anti-flood rule for
users without write access was found in `CONTRIBUTING.md`, `AGENTS.md`, the PR
template, issue templates/config, `CODEOWNERS`, `docs/`, or workflow files.
Code searches for "first-time contributor", "one pull request", "spam",
"abuse", and "write access" surfaced only unrelated prose/tooling. Sources:
`GET /repos/carbon-design-system/carbon/contents/.github/ISSUE_TEMPLATE/config.yml`
(`blank_issues_enabled: true`),
`GET /repos/carbon-design-system/carbon/contents/.github/CONTRIBUTING.md`,
`GET /search/code?q=spam+repo:carbon-design-system/carbon`. **[F]**

The constraint found is the opposite direction: contributors are asked to
comment-to-claim and to respect a two-week abandonment window (§2). The
anomalyco/opencode cap is that repo's measure, not a GitHub-wide or carbon
rule; do not assume it transfers. **[I]**

## 4. Candidate issues

Selection: open, unassigned, no open cross-referenced PR, clear repro, testable
on macOS, recent activity. Sources for each:
`GET /repos/carbon-design-system/carbon/issues/<n>` and `/events` and
`/comments`; open-PR check
`GET /search/issues?q=repo:carbon-design-system/carbon+is:pr+is:open+<n>`
returned `total_count: 0` for all four. **[F]**

| # | Title | State / labels | Created / updated | Assignee | Open PR | Fit |
|---|---|---|---|---|---|---|
| 23859 | [a11y]: Select - JAWS/VoiceOver does not announce option position in Select ("N of M") | OPEN; `good first issue 👋`, `status: help wanted 👐`, `needs: community contribution`, `needs: code contribution`, `type: bug 🐛`, `type: a11y ♿`, `platform: macos` | 2026-10-26 / 2026-11-17 | none | none (cross-refs: none) | StackBlitz repro + exact VoiceOver steps; small ARIA fix; maintainer `aawasthi-code` triaged 10-26 and mentioned the issue 11-17. Best fit. |
| 24001 | [a11y]: Tab Navigation Extra Stop & Space Bar Scroll Jump on Menu Close [MenuButton] | OPEN; `type: bug 🐛`, `type: a11y ♿`, `browser: chrome`, `package: @carbon/react`, `platform: macos` | 2026-11-09 / 2026-11-09 | none | none (cross-refs: none) | Keyboard-only repro on the v12 Storybook story; `chrisgrimley` labeled 11-09 and `heloiselui` moved project status 11-09. Caveat: v12 → migration-doc requirement. |
| 24003 | [a11y]: Trigger Expanded State Not Announced on Menu Open [MenuButton] | OPEN; `type: bug 🐛`, `type: a11y ♿`, `a11y: JAWS/NVDA/VoiceOver`, `browser: chrome`, `package: @carbon/react`, `platform: macos` | 2026-11-09 / 2026-11-13 | none | none (cross-refs: none) | Same v12 story, `aria-expanded` announcement; `heloiselui` project activity 11-09, updated 11-13. Caveat: v12 migration doc; may pair with #24001. |
| 17828 | [a11y]: Tooltip hides buttons' aria labels | OPEN; `type: bug 🐛`, `status: help wanted 👐`, `needs: community contribution`, `type: a11y ♿`, `role: dev 🤖`, `component: pagination` | 2024-10-22 / 2026-11-18 | none | none (cross-refs: none) | Storybook + VoiceOver repro; active discussion 11-18 including a maintainer-style review by `chrisgrimley`. Caveat: 2024 origin and an unresolved ARIA semantics debate. |

Rejected during the sweep (with evidence): #23991, #23846, #23627, #23898,
#23870, #23811, #18508 each has an OPEN cross-referenced PR (#23994, #23847,
#23630, #24019, #23873, #23825, #23911). #21144, #22358, #23927 have explicit
volunteer comments; #23927 was redirected away by maintainer `sstrubberg` on
2026-11-05. #23850 has a volunteer comment and two CLOSED PRs (#23852, #23865).
Source: GraphQL `timelineItems(itemTypes:[CROSS_REFERENCED_EVENT,CONNECTED_EVENT])`
on the labeled-issue searches plus `GET /repos/carbon-design-system/carbon/issues/<n>/comments`. **[F]**

## 5. Verdict, with the strongest contrary case

**Contrary case:** 84 community PRs from 32 authors merged in 30 days, and the
fastest merged in 2.5h (#23779), 3.3h (#23799), and 7.6h (#23791). Outsiders
plainly can land code, and there is no CLA, no AI ban, no PR cap, and a large
stock of labeled starter issues. **[F]**

**Answer:** the fast lane is real but narrow. Those sub-24h merges are small
chores and single-component fixes (#23779 CI pin, #23799 forward ref, #23791
unique id), while 70/84 community PRs took longer than 24h and the long tail is
measured in months. The generic structural costs — 2 developer approvals,
+1 designer for any visual change, enforced PR template, wide CI, dual React /
Web Components parity, v12 migration docs — apply to the candidate issues above,
which are screen-reader QA or v12 work rather than tiny non-visual fixes. The
nearest shortlist comparator, mui/material-ui at 139h, was rejected for the same
latency band. **[F]/[I]**

Consequence: keep the existing lanes. If a design-system lane is ever wanted,
enter through a tiny non-visual fix of the #23791/#23799 shape and sign the DCO
before opening the PR; do not start with #23859 (needs VoiceOver QA) or a v12
issue that forces migration-doc work. **[I]**
