# Target assessment — `riscv-boom/riscv-boom`

Assessed 2026-11-19. Primary sources only: GitHub REST/search via `gh` CLI and
files read from the repo through `gh api …/contents/<path> -H "Accept: application/vnd.github.raw+json"`.
No clone, no code, no PR, no defradb work.

## Verdict (5 lines)

**NO-GO under our stop-loss.** Two community PRs merged in 60 days (#817, #774,
both 2026-10-08) and 8 in 2026, but all 8 came from authors with prior merged
history (`CONTRIBUTOR`); every one of 7 sampled first-time-author PRs has zero
review activity, including doc fixes open since 2022, 2024 and 2025.
Last `master` commit 2026-10-08 (6 weeks ago); 23 open PRs, 190 open issues,
163 of them unlabeled, 67 created in 2026 with only 5 commented — the tracker
is an untriaged flood, not a queue.
The only two `good first issue` items are 9-year and 5.6-year-old RTL feature
requests, not half-day fixes; the one doc-sized issue (#754) is already claimed
by open PR #762.
Stack ramp is the worst of the shortlist: Chisel 6.5.0 / Scala 2.13.14, sbt and
mill, non-self-running repo that requires a separate Chipyard checkout at a
pinned hash, and fork PRs get no CI — so a TS/frontend contributor pays the
hardware ramp *and* cannot self-verify the PR.

## 1. Liveness

| Metric | Value | Source |
|---|---|---|
| Most recently **merged** PR | #817 "Add PMU events and an optional tile PMU to BOOM v3", merged 2026-10-08T00:15:25Z | `gh pr list --repo riscv-boom/riscv-boom --state merged --limit 30 --json number,title,author,mergedAt,createdAt` |
| Second most recent merged PR | #774 "fix: exec & dcache asserts to be more permissive", merged 2026-10-08T21:48:21Z (created 2026-06-15 — 2,778h latency) | same command; `gh api repos/riscv-boom/riscv-boom/pulls/774 --jq '.created_at,.merged_at'` |
| Last push to default branch (`master`) | commit `ba03175e0a` dated 2026-10-08T21:48:20Z, "Merge pull request #774 from jimfangx/master" | `gh api repos/riscv-boom/riscv-boom/commits/master --jq '.commit.author.date + " " + .sha[0:10]'` |
| Repo-wide `pushedAt` (any branch) | 2026-11-02T23:54:41Z — not a `master` commit | `gh repo view riscv-boom/riscv-boom --json pushedAt` |
| Open PRs | 23 | `gh pr list --repo riscv-boom/riscv-boom --state open --limit 200 --json number` → `len` |
| Open issues | 190 | `gh issue list --repo riscv-boom/riscv-boom --state open --limit 200 --json number` → `len` |
| Community PRs merged in last 60 days (since 2026-09-20) | **2**: #817 (`iansseijelly`) and #774 (`jimfangx`), both `authorAssociation=CONTRIBUTOR` | `gh search prs --repo riscv-boom/riscv-boom --state closed --merged --merged-at "2026-09-20..2026-11-19" --json number,author,authorAssociation,closedAt` |
| Merged PRs in 2026 | 8, all `CONTRIBUTOR`: #817 2h, #805 78h, #804 19h, #789 1h, #787 22h, #774 2,778h, #761 0h, #760 0h (median 20.5h; median 2h without the #774 outlier) | `gh search prs --repo riscv-boom/riscv-boom --state closed --merged --merged-at "2026-01-01..2026-11-19" --json number,authorAssociation,createdAt,closedAt --jq '…'` |
| First-time-author merges in 2026 | **0** (`NONE` association). Only 3 since 2024, all by `tymcauley`: #678 2024-01-24, #683 2024-03-12, #728 2025-03-07 | same search, filtered `select(.authorAssociation=="NONE")` |
| First-time-author PRs sampled, all stalled | #621 (2022-10-30), #693 (2024-06-02), #737 (2025-05-10), #746 (2025-10-30), #762 (2026-02-22), #818 (2026-10-16), #828 (2026-10-27) — **7/7 `assoc=NONE`, 0 review comments, `updated_at == created_at` for the five older ones** | `gh api repos/riscv-boom/riscv-boom/pulls/<n> --jq '.user.login, .author_association, .created_at, .updated_at, .comments, .review_comments'` |
| Issue triage | 190 open; 163 with zero labels; 128 with zero comments; 67 created in 2026, 43 since 2026-08-21, only **5 of the 2026 ones have any comment** | `gh issue list --repo riscv-boom/riscv-boom --state open --limit 500 --json number,createdAt,comments,labels --jq '{…}'` |

Interpretation: maintainer attention is real but selective. PRs from people with
an accepted merge record move in hours to a day; PRs from unknown accounts —
including trivial documentation fixes — receive no response at all and can sit
for years. That fails a "PR→merge attention ≤ 3 days" guarantee for a new
contributor even though the repo-wide median looks fast.

The 2026 issue flood (dozens of "Side Channel Vulnerability" reports posted on
2026-07-29, 2026-10-20 and 2026-11-03, plus hardware bug reports such as #853
dated 2026-11-17) is uniformly unlabeled and uncommented. Example shapes:
`gh api repos/riscv-boom/riscv-boom/issues/842 --jq '.body'` (vulnerability
table, no triage) and `…/issues/853 --jq '.body'` (detailed fetch-packet bug,
0 comments, 0 labels). Many look machine-generated; none has a maintainer
reply. Source for counts: the `gh issue list … --jq '{…}'` command above.

Repo identity: created 2014-01-21, 2,288 stars, 543 forks, not archived, not a
fork, default branch `master`, primary language Scala.
Source: `gh repo view riscv-boom/riscv-boom --json createdAt,stargazerCount,forkCount,isArchived,isFork,defaultBranchRef,primaryLanguage,url`.

## 2. Community standards / first contact

| Item | State | Source |
|---|---|---|
| README | Present. States BOOM is RV64GCB Chisel core; "**NOT A SELF-RUNNING** repository… use Chipyard"; contributing section points to `CONTRIB_AND_STYLE.md` | `gh api repos/riscv-boom/riscv-boom/contents/README.md -H "Accept: application/vnd.github.raw+json"` |
| Contributing guide | `CONTRIB_AND_STYLE.md` (not `CONTRIBUTING.md`). "Contributions welcome!"; "We recommend that you consider contacting us before implementing your ideas"; recommends small digestible pieces; `make checkstyle` | `gh api repos/riscv-boom/riscv-boom/contents/CONTRIB_AND_STYLE.md -H "Accept: application/vnd.github.raw+json"` |
| Code of Conduct | **None** (`codeOfConduct: null`) | `gh repo view riscv-boom/riscv-boom --json codeOfConduct` |
| License | BSD 3-Clause; additional `LICENSE.SiFive` in root | `gh repo view … --json licenseInfo`; `gh api repos/riscv-boom/riscv-boom/contents/ --jq '.[].name'` |
| Security policy | **None** (`isSecurityPolicyEnabled: false`, `securityPolicyUrl: ""`) | `gh repo view riscv-boom/riscv-boom --json isSecurityPolicyEnabled,securityPolicyUrl` |
| PR template | `.github/PULL_REQUEST_TEMPLATE.md`: Related issue, Type of change (bug fix / new feature / other enhancement), Impact (no rtl change / rtl refactoring / new rtl / unknown), Development Phase (proposal / implementation), Release Notes, plus a "DEVS ONLY: FORKED PR" note | `gh repo view … --json pullRequestTemplates` |
| Issue template | Single `.github/ISSUE_TEMPLATE.md` (Type of issue, Impact, Development Phase, current/expected behavior, environment, use case). No `.github/ISSUE_TEMPLATE/` folder — `issueTemplates: []` | `gh api repos/riscv-boom/riscv-boom/contents/.github/ISSUE_TEMPLATE.md -H "Accept: application/vnd.github.raw+json"`; `gh repo view … --json issueTemplates` |
| CLA / DCO | **None found.** No `signed-off-by` requirement in contribution docs and no CLA config; `CONTRIB_AND_STYLE.md` asks only for readable code and small PRs | `gh search code --repo riscv-boom/riscv-boom "signed-off-by"` → `[]`; read of `CONTRIB_AND_STYLE.md` above |
| AI-output policy | **None found** (no "AI-generated" or "Copilot" matches; "LLM" hits are code identifiers). Neutral, but also no protection against an auto-close rule appearing later | `gh search code --repo riscv-boom/riscv-boom "AI-generated"` → `[]`; `"Copilot"` → `[]`; `"LLM"` → source-file hits only |
| CODEOWNERS | None in `.github/` (only ISSUE_TEMPLATE.md and PULL_REQUEST_TEMPLATE.md) | `gh api repos/riscv-boom/riscv-boom/contents/.github --jq '.[].name'` |
| Labels | bug, ci, cleanup, dependencies, DO NOT MERGE, docs, duplicate, enhancement, good first issue, help wanted, invalid, missing feature, performance bug, QoR, question, tapeout, wontfix. No explicit "maintainer-only" label set; "DO NOT MERGE" is the only gate label | `gh api repos/riscv-boom/riscv-boom/labels --jq '.[].name'` |

## 3. Contribution gates

**CI system:** CircleCI, not GitHub Actions. Config image
`ucbbar/chipyard-image:1.0.1`, `JVM_OPTS: -Xmx3200m`, with jobs that build
RISC-V/ESP toolchains, run Verilator RTL builds for Small/Medium/Large/Mega/
HiFive configs, csmith and riscv-tests suites. FireSim/AWS F1 jobs exist but are
gated by pipeline parameters defaulting to `false`.
Source: `gh api repos/riscv-boom/riscv-boom/contents/.circleci/config.yml -H "Accept: application/vnd.github.raw+json"` (lines 1–60, 489–545); `.circleci/README.md`.

**Fork CI rule (hard gate):** the workflow filter is
`ignore: /pull\/[0-9]+/` (`&ignore_fork`) on the setup jobs, so CircleCI does
not run the pipeline for fork PR branches. The PR template tells fork authors
a developer must push their branch to the upstream repo ("git-push-fork-to-upstream-branch
(or similar mechanism)") to trigger CI before merge. We would be asking a
maintainer to do manual work just to get a signal.
Source: same `config.yml` lines 493–508; `pullRequestTemplates` body from `gh repo view`.

**Style gate:** `make checkstyle` → `sbt scalastyle test:scalastyle`
(`Makefile`, root; `scalastyle-config.xml` present). But the CircleCI
`run-scala-checkstyle` job is **commented out** in `config.yml` line ~510, so
style is not enforced on PRs. Source: `gh api repos/riscv-boom/riscv-boom/contents/Makefile -H "Accept: application/vnd.github.raw+json"` and `config.yml` lines 508–512.

**Build/test/docs commands found:** `make checkstyle` only; tests are CI-side
scripts (`.circleci/run-tests.sh`, `.circleci/build-run-csmith-tests.sh`,
`.circleci/do-rtl-build.sh`). Source: `gh api repos/riscv-boom/riscv-boom/contents/.circleci --jq '.[].name'`.

**Merge policy:** merge commits and squash both allowed, rebase disabled,
`deleteBranchOnMerge: false`. No documented squash requirement in the
contributing guide. Source: `gh repo view riscv-boom/riscv-boom --json mergeCommitAllowed,squashMergeAllowed,rebaseMergeAllowed,deleteBranchOnMerge`.

**Toolchain:** `build.sbt` pins Scala `2.13.14`, Chisel `6.5.0`,
rocket-chip `1.6-SNAPSHOT`, sbt with chisel-plugin; `build.sc` pins the same
Scala/Chisel for mill (both sbt and mill supported). `CHIPYARD.hash` =
`4180463d52bc0a6b4c004530601ccdabebf0ab7d` (pinned Chipyard for CI).
Source: `gh api repos/riscv-boom/riscv-boom/contents/build.sbt -H "Accept: application/vnd.github.raw+json"`; same for `build.sc` and `CHIPYARD.hash`.

**EDA cost:** CI uses free Verilator, not a paid simulator; the only paid
infrastructure is AWS F1 FireSim, off by default. Source: `config.yml` image
and parameter defaults above. So "CI needs paid EDA tools" is **not** a concrete
risk here — the real cost is toolchain/Chipyard build time and hardware domain
knowledge.

## 4. Candidate issues

Claim check performed two ways: (a) `closingIssuesReferences` on all 23 open
PRs, (b) full-text search of all open PR bodies for `#<number>`.
Sources: `gh pr list --repo riscv-boom/riscv-boom --state open --limit 100 --json number,body,closingIssuesReferences`
and `gh search prs --repo riscv-boom/riscv-boom -- "<keywords>"`.
Ages computed from `createdAt` against 2026-11-19.

| Issue | Title | Labels | Age (days) | Comments | Assigned | Claimed by open PR? |
|---|---|---|---|---|---|---|
| #36 | Add chicken-bit support to BOOM | missing feature, help wanted, good first issue | 3,317 (2017-10-20) | 5 | no | **No open PR.** But a commenter (`akshataj96`, 2022-03-11) said "I will start working on it" and a second (`124107157-KV`, 2026-08-03) asked to pick it up; neither has a PR (`gh search prs --repo … --author 124107157-KV` → `[]`). Maintainer `jerryz123`: "Yes, we would be happy to accept PRs adding new chicken bits to BOOM" (2022-03-10). **Treat as soft-claimed / needs maintainer go-ahead on the MMIO approach.** |
| #538 | V extension support | missing feature, good first issue | 2,054 (2021-04-05) | 0 | no | **No** — no open PR mentions V extension/RVV (`gh search prs --repo … --state open -- "V extension"`, `"RVV"` → `[]`). Mislabeled: body says `Impact: new rtl`, full vector extension. |
| #567 | FS is not set to dirty when mstatus is written | bug | 1,864 (2021-10-12) | 0 | no | **No** |
| #442 | Rename Config Mixins to Fragments | cleanup | 2,458 (2020-02-26) | 0 | no | **No** |
| #244 | Add priority levels to asserts | cleanup | 2,774 (2019-04-16) | 3 | no | **No** |
| #564 | Floating point rounding mode is not working correctly | bug | 1,877 (2021-09-29) | 1 | no | **No** directly; note #809 (2026-09-10) says it "consolidates #550/#674/#692", showing maintainers ignore older duplicates. |
| #754 | About the BOOM Pipeline Figure in Docs | none | 331 (2025-12-23) | 0 | no | **YES — open PR #762** "docs: correct Dispatch description to include ROB allocation (#754)" (created 2026-02-22, assoc `NONE`, 0 comments, no activity since). **Flag claimed.** |
| #819 | BOOM v4 with nBreakpoints>0 fails to elaborate in bpwatchSourceNode bulk connect | none | 32 (2026-10-18) | 0 | no | **YES — open PR #828** (created 2026-10-27, assoc `NONE`, 0 comments). **Flag claimed.** |

Issue metadata source (one command per issue):
`gh api repos/riscv-boom/riscv-boom/issues/<n> --jq '.title, .created_at, .comments, .assignees, [.labels[].name]'`.
Only two issues carry `good first issue` (#36, #538) and only #36 also carries
`help wanted`; source: `gh issue list --repo riscv-boom/riscv-boom --state open --label "good first issue" --json number,title,labels,createdAt,comments`
and the same with `--label "help wanted"`. No open issues are labeled `docs`;
`cleanup` issues are #442, #244, #217, #191, all from 2019–2020.

## 5. Risks, named concretely

1. **First-timer invisibility.** 0 merges from `NONE`-association authors in
   2026; 7/7 sampled first-timer PRs have zero review comments (#621 open
   1,481 days, #693 open 900 days). Even a perfect doc fix may get no reply.
   Sources: searches and per-PR `gh api` calls in §1.
2. **Dormant-ish cadence.** Last `master` commit 2026-10-08; 2 merges in 60
   days. Sources: `gh api …/commits/master`, merged-PR search.
3. **Starter labels are stale and misleading.** The two `good first issue`
   items are 9-year and 5.6-year-old *new RTL* feature requests; neither is a
   half-day fix. Sources: issue #36/#538 bodies via `gh api …/issues/<n>`.
4. **Untriaged issue flood.** 163/190 open issues unlabeled; only 5 of 67
   2026-created issues have any comment; a large synthetic-looking
   "side-channel vulnerability" series sits untouched. Picking an unclaimed
   bug means guessing which reports are real. Source: issue-list `--jq` stats.
5. **Hardware ramp.** Chisel/Scala HDL, sbt/mill, separate pinned Chipyard
   checkout, Verilator builds. For a contributor whose other targets are
   TypeScript/frontend, this is a new language, new build, new verification
   model — the ramp alone exceeds the "first fix ≤ half a day" budget.
   Sources: `README.md`, `build.sbt`, `build.sc`, `CHIPYARD.hash`.
6. **Fork CI is off.** CircleCI ignores `pull/[0-9]+` branches; a fork PR
   cannot self-verify and needs a maintainer to push the branch upstream.
   Same shape as PostHog's blocker, though not co-author-only.
   Sources: `.circleci/config.yml` `&ignore_fork`, PR template.
7. **No CoC, no security policy, no CLA/DCO, no AI policy.** Not a blocker,
   but there is no written rule protecting an AI-assisted contribution and no
   security-reporting path for the hardware bugs flooding the tracker.
   Sources: `gh repo view --json codeOfConduct,isSecurityPolicyEnabled`,
   `gh search code` results in §2.
8. **Claimed issues.** #754 and #819 already have open PRs; #36 has two
   historical "I'll take it" comments. Sources: §4 claim checks.

## 6. Stack fit for a TS/frontend contributor

Scala/Chisel is a hardware construction language: code elaborates into RTL,
not a running app. The repo cannot be built standalone ("NOT A SELF-RUNNING
repository" — `README.md`), and a correct fix needs Chipyard + Verilator
simulation, often a `Spike` cross-check (explicitly requested for bug reports
in `CONTRIB_AND_STYLE.md`). None of the TS/frontend transferable skills apply
beyond reading docs and editing Markdown. The only truly transferable work is
documentation (#754 — claimed; PRs #693/#737/#746 are all stalled docs PRs),
which is also the category maintainers ignore longest. Assessed ramp: days to
weeks, not hours.
