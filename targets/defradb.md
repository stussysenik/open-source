# sourcenetwork/defradb: target check (2026-11-19)

Scope: read-only evaluation of `sourcenetwork/defradb` as an OSS contribution
target. No clone, fork, push, PR, issue comment or repo file change.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts. Every command below was run against `gh` authenticated as
`stussysenik` (verified `gh auth status`).

Stop-loss from the owner's gate: first fix ≤ half a day, PR→merge attention
≤ 3 days. Merge window for community PRs: 2026-09-20 to 2026-11-19 (60 days).
Community PR = `authorAssociation` in `NONE`, `CONTRIBUTOR`,
`FIRST_TIME_CONTRIBUTOR`, `FIRST_TIMER`; bots excluded.

## Verdict

NO-GO as a first PR target; WATCH. The repo is alive and several community PRs
merged in 3–23h, but it fails the other half of the stop-loss: zero
`good first issue` / `help wanted` issues, a 15-check CI matrix plus BSL file
headers, CLA and docs/mocks regeneration, and a Go/P2P/CRDT stack make a first
fix unlikely to land in half a day. The one small issue with a clear spec
(#5350) is already PR-claimed; the clean leftovers are docs/error-message
cleanups that do not repay the ramp. [I] from items 2–19 below

## Evidence

1. PASS — the repo is alive. Most recent merged PR overall is #5371, merged
   2026-11-13T18:12:07Z by `dvncan` (COLLABORATOR) into base `shinzo-develop`
   (NOT the default branch). Repo `pushedAt` = 2026-11-18T19:33:44Z. [F]
   `gh pr list --repo sourcenetwork/defradb --state merged --limit 30 --json number,title,author,mergedAt,mergeCommit`
   `gh api repos/sourcenetwork/defradb/pulls/5371`
   `gh repo view sourcenetwork/defradb --json pushedAt`

2. FAIL — the default branch is stale. Default branch is `develop`; its HEAD
   is `e152b5ca` "Merge pull request #5359 ... Release v1.2.0" dated
   2026-10-31T12:51:56Z, so the last push to `develop` is 2026-10-31, 19 days
   before today. `master` points to the same commit. Active work sits on
   `shinzo-develop`, so `develop` is not where contribution lands right now.
   [F]
   `gh repo view sourcenetwork/defradb --json defaultBranchRef`
   `gh api repos/sourcenetwork/defradb/branches/develop`
   `gh api repos/sourcenetwork/defradb/commits/HEAD`

3. PASS — maintainers do merge outsiders. 10 non-bot CONTRIBUTOR merges in the
   60-day window: #5351 (SharanRP, 10-31), #5158 (vshulcz, 10-31), #5266
   (edjroz, 10-30), #4909 (edjroz, 10-27), #5307 (AndrewSisley, 10-06), #5312
   (ribiza, 10-05), #5299 (AndrewSisley, 10-01), #5298 (AndrewSisley, 10-01),
   #5294 (AndrewSisley, 09-30), #5081 (SharanRP, 09-28). [F]
   `gh pr list --repo sourcenetwork/defradb --state merged --limit 100 --json number,author,mergedAt`
   `gh api repos/sourcenetwork/defradb/pulls/<number>` for author association

4. PASS — PR→merge attention can meet ≤3 days, with a long tail. Latency
   (createdAt→mergedAt, hours): #5312 3h, #5299 3h, #5298 22h, #5294 23h,
   #5307 93h, #5351 139h, #5266 1112h, #5081 1588h, #5158 1805h, #4909
   3374h. Median 116h overall; the six Sep–Oct merges (#5312, #5299, #5298,
   #5294, #5307, #5351) have a 22.5h median, four are under 72h and three
   under 24h. The ≤3-day gate is satisfiable on the recent tail, not
   guaranteed. [F] same commands as item 3

5. FAIL — no starter issues. Zero open issues carry `good first issue` and
   zero carry `help wanted`, even though both labels exist in the repo label
   list. 18 PRs are open and 431 issues are open (`open_issues_count` 449
   includes PRs), so the work exists but is unlabelled. [F]
   `gh issue list --repo sourcenetwork/defradb --label "good first issue"`
   `gh issue list --repo sourcenetwork/defradb --label "help wanted"`
   `gh api -X GET search/issues -f q='repo:sourcenetwork/defradb is:issue is:open label:"good first issue"'`
   `gh api -X GET search/issues -f q='repo:sourcenetwork/defradb is:issue is:open label:"help wanted"'`
   `gh api -X GET search/issues -f q='repo:sourcenetwork/defradb is:pr is:open'`

6. PASS — basic community standards are present, with gaps. 898 stars, 80
   forks, created 2019-06-19, not archived, not a fork, issues enabled, wiki
   disabled, homepage `https://docs.source.network/defradb`. Root files:
   `README.md`, `CONTRIBUTING.md`, `CONTRIBUTING_INTERNAL.md`, `SECURITY.md`,
   `BREAKLOG.md`, `CHANGELOG.md`, `VERSIONING.md`, `Makefile`, `go.mod`,
   `licenses/`. There is NO root `LICENSE` file and NO `CODE_OF_CONDUCT`
   (`codeOfConduct` = null; `licenseInfo` = null). [F]
   `gh repo view sourcenetwork/defradb --json description,stargazerCount,forkCount,createdAt,isArchived,isFork,hasIssuesEnabled,hasWikiEnabled,homepageUrl,codeOfConduct,licenseInfo`
   `gh api repos/sourcenetwork/defradb/contents`

7. FAIL — the license is BSL-1.1, not OSI-approved. `CONTRIBUTING.md` carries
   the BSL-1.1 badge; the text lives in `licenses/BSL.txt` and converts to
   Apache 2.0 after four years. [F]
   `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`
   `gh api repos/sourcenetwork/defradb/contents/licenses/`

8. PASS — a security policy exists. `https://github.com/sourcenetwork/defradb/security/policy`;
   report to `security@source.network` with a stated 24h response. [F]
   `gh repo view sourcenetwork/defradb --json securityPolicyUrl`
   `gh api repos/sourcenetwork/defradb/contents/SECURITY.md`

9. PASS — first contact is documented but thin. One issue template, "Bug
   report" (`.github/ISSUE_TEMPLATE`); PR template
   `.github/pull_request_template.md` with sections Relevant issue(s),
   Description, Tasks checklist, How has this been tested?. [F]
   `gh api repos/sourcenetwork/defradb/contents/.github/ISSUE_TEMPLATE`
   `gh api repos/sourcenetwork/defradb/contents/.github/pull_request_template.md`

10. FAIL — a CLA is required. `CONTRIBUTING.md`: "First-time contributors will
    be asked to sign the Contributor License Agreement (CLA). The CLA bot will
    comment on your PR with instructions." Branches `cla-signatures` and
    `orpheus/chore/cla` exist; no DCO and no in-repo CLA workflow (external
    bot). `coderabbitai[bot]` is active on PR #5372. [F]
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`
    `gh api repos/sourcenetwork/defradb/branches?per_page=100`
    `gh api repos/sourcenetwork/defradb/contents/.github/workflows`
    `gh api repos/sourcenetwork/defradb/issues/5372/comments`

11. FAIL — the branch/issue gate is strict. Default branch is `develop` and
    PRs must target it; the repo uses Git Fork Flow; every PR MUST link an
    issue (issue-driven development). [F]
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING_INTERNAL.md`

12. FAIL — ramp cost is high. `go.mod` declares `go 1.26.10`; Cargo/rustc are
    also required for WASM lens modules, with Vera and Ollama optional. The
    database is P2P/CRDT/edge-first, so the domain model is not browser UI.
    [F] `gh api repos/sourcenetwork/defradb/contents/go.mod`
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`

13. FAIL — the PR title gate is mechanical. Format `<label>: <Description>`
    with labels feat/fix/refactor/docs/test/ci/chore/perf/tools/bot, capital
    first letter, ≤60 chars. `validate-title.yml` runs
    `./tools/scripts/validate-conventional-style.sh`. [F]
    `gh api repos/sourcenetwork/defradb/contents/.github/workflows/validate-title.yml`
    `gh api repos/sourcenetwork/defradb/contents/tools/scripts/validate-conventional-style.sh`

14. FAIL — merge policy adds latency. Squash-and-merge only
    (`squashMergeAllowed: true`, merge-commit and rebase false); ≥1 approval;
    no `DO NOT MERGE` label; branch rebased on `develop`; all CI green.
    Reviewers are asked from `database-team` with a two-week response window;
    a maintainer performs the merge. [F]
    `gh api repos/sourcenetwork/defradb`
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`

15. FAIL — local verification is heavy. `make test` (gotestsum,
    `-race -shuffle=on -timeout 10m`), `make lint` (golangci-lint v2.3 +
    yamllint), plus `make build`, `make deps`, `make docs`, `make mocks`,
    `make tidy`, `make test:changes`. Every new code file needs a BSL header.
    [F] `gh api repos/sourcenetwork/defradb/contents/Makefile`
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING_INTERNAL.md`

16. FAIL — 15 required CI checks (CONTRIBUTING_INTERNAL.md "CI Checks -
    Complete Reference"): Build C Shared Library (Linux), Build Dependencies,
    Check Data Format Changes, Check Documentation (3 sub-checks), Check
    Mocks, Check Tidy, Check Vulnerabilities (govulncheck), Check Wizard
    Health, Lint, Lint Then Benchmark, Start Binary, Test Coverage, Test Debian
    Package, Validate Containerfile, Validate Title. Non-blocking: Test Limited
    Resource, Test macOS, Test NPX/JS Build, Preview AMI. [F]
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING_INTERNAL.md`

17. PASS — no fork-blocking gate found. No workflow uses `pull_request_target`.
    The only fork-related note is in `preview-ami-with-terraform-plan.yml`
    ("you are either using the fork-flow, or are missing some secrets...
    please use branch-flow, or add the missing secrets"), which affects the
    informational AMI preview only. `lint-then-benchmark.yml` uses secret
    `ONLY_DEFRADB_REPO_CI_PAT` behind the label gate
    `action/full-benchmark` / `action/no-benchmark`, both maintainer-applied.
    [F] downloaded all 25 `.github/workflows/*.yml` and grepped for
    `pull_request_target`, `fork`, `secrets.` and the benchmark labels
    `gh api repos/sourcenetwork/defradb/contents/.github/workflows?per_page=100`

18. PASS — no explicit AI contribution policy. Searches of `CONTRIBUTING.md`
    and `CONTRIBUTING_INTERNAL.md` for AI/LLM/Copilot/Claude matched only
    incidental substrings. `coderabbitai[bot]` comments on PRs but is not a
    stated contributor rule. Low risk, but unstated. [F]
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING.md`
    `gh api repos/sourcenetwork/defradb/contents/CONTRIBUTING_INTERNAL.md`
    `gh api repos/sourcenetwork/defradb/issues/5372/comments`

19. FAIL — maintainer-only labels include `DO NOT MERGE`,
    `action/full-benchmark`, `action/no-benchmark`. The `good first issue` and
    `help wanted` labels exist but carry no open issues (item 5). [F]
    `gh api repos/sourcenetwork/defradb/labels?per_page=100`

## Top candidate issues

Ranked for a hypothetical GO. All are OPEN, unassigned, with 0 comments and
no open target-repo PR unless flagged. [F] `gh api repos/sourcenetwork/defradb/issues/<number>`
and `gh api -X GET search/issues -f q='repo:sourcenetwork/defradb is:pr <number>'`

1. #5348 "Fix mismatch docs-product for _version" — created 2026-10-23,
   0 comments, unassigned. Docs description fix in
   `internal/request/graphql/schema/descriptions.go` (~line 208): "Returns the
   head commit" should describe the whole commit chain. No open PR, no
   timeline cross-references. Clean. Smallest spec-to-fix distance. CLEAN.
   [F] `gh api repos/sourcenetwork/defradb/issues/5348/timeline?per_page=100`

2. #4698 "Document delete deleted doc message unclear" — created 2026-04-09,
   0 comments, unassigned. Error-message cleanup for double-delete. No open
   PR, no cross-references. CLEAN and small, but older and lower signal.
   [F] `gh api repos/sourcenetwork/defradb/issues/4698/timeline?per_page=100`

3. #4722 "Improve error message when removing a field that has an index" —
   created 2026-04-15, 0 comments, unassigned. Better `PatchCollection` error
   plus tests currently excluded from the secondary-index multiplier. No OPEN
   PR claim; cross-references are MERGED PRs #4684 (2026-04-16) and #4723
   (2026-04-21), and #3043 was 404/Not Found. CLEAN but medium scope.
   [F] `gh api repos/sourcenetwork/defradb/issues/4722/timeline?per_page=100`

4. #4751 "`log.caller` is a dead config param, remove it" — created
   2026-04-27, 0 comments, unassigned. Issue says "Double check that it is
   dead though." No claims. CLEAN, small, needs a verification step.
   [F] `gh api repos/sourcenetwork/defradb/issues/4751`

5. #4844 "Log absolute path of data directory" — created 2026-05-27,
   0 comments, unassigned. From Discord build-week feedback; vague. CLEAN but
   under-specified. [F] `gh api repos/sourcenetwork/defradb/issues/4844`

Flagged — do not start:

- #5350 "Defra swallows incorrect query (more than one fieldName input field
  on _commits)" — 2026-10-23, 0 comments, unassigned, but CLAIMED by OPEN PR
  #5372 "fix: Reject duplicate input fields in nested filter conditions" by
  `amalsaidov`, created 2026-11-13, body "Resolves #5350"; timeline
  cross-reference confirms. [F]
  `gh api repos/sourcenetwork/defradb/issues/5350/timeline?per_page=100`
  `gh api repos/sourcenetwork/defradb/pulls/5372`

- #5229 "Show index type as text rather than numeric ID" — 2026-09-03,
  0 comments, unassigned. PR #5260 by Tyagiquamar was created 2026-09-09 and
  CLOSED unmerged 2026-09-28, so stale/unfinished work exists. [F]
  `gh api repos/sourcenetwork/defradb/pulls/5260`

Rejected as too hard or open-ended: #5079 ("open questions, not a spec"),
#5176 (JS int64 precision boundary), #5164 (cross-client refactor plus a new
test action). [F] `gh api repos/sourcenetwork/defradb/issues/<number>`

## Consequence

Keep the current lanes; do not open a PR here. The strongest contrary case is
real — 10 community merges in 60 days, several within 3–23h, security policy,
CLA bot and full local tooling — but it does not clear the stop-loss: no
starter issues, a 15-check gate on a `go 1.26.10` P2P/CRDT codebase, and the
smallest clean issues are docs/error-message edits whose ramp cost exceeds a
half-day. If this repo is ever worth entering, take #5348 with a RED docs
assertion and accept the CLA, BSL header, 15-check CI and `develop` rebase as
the price. Recheck first that `develop` has resumed receiving merges and that
#5348 still has no PR.
