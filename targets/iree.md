# Target assessment — `iree-org/iree`

Assessed 2026-11-19. Primary sources only: GitHub REST/GraphQL via `gh`, and
files read from the repo through
`gh api repos/iree-org/iree/contents/<path>?ref=main -H "Accept: application/vnd.github.raw+json"`.
Official site pages fetched from `iree.dev` were navigation-heavy; the raw
Markdown behind them was used for every quoted line. No clone, no code change,
no PR, no issue comment.

## Verdict (6 lines)

**GO for a docs/Python-bindings contribution; NO-GO for compiler work.**
Main is alive: last commit `8071457` 2026-11-18, merged PRs landing through
2026-11-18, branch protection requires `pre-commit`, `DCO`, and
`ci_summary / summary`.
Community PRs from outside accounts do merge — #25125 (author `liuyalong`,
`CONTRIBUTOR`) merged 2026-11-18, and the merged-PR sample includes several
first-time-in-sample authors — but a `NONE`-association merge search over the
last 90 days returned empty, so expect a warm-up contribution rather than an
instant first-merge.
There is no PR template; conventions live in `CONTRIBUTING.md` and in merged
PRs: `[Component] Short imperative description` titles, `Fixes #NNNN`,
`Assisted-by:`/`Signed-off-by:` trailers, one or two squashed commits, one
approving reviewer.
AI use is explicitly allowed with disclosure; every sampled 2026 PR declared
its tool. This is the first shortlist target where our normal AI workflow is
not a liability.
Build burden is the real cost: 13 submodules including a pinned LLVM fork, a
CMake build that maintainers call "complex" at 5–10 minutes on a 64-core
machine, and a reviewer-reported inability to run compiler lit tests locally
for lack of storage. A docs or Python-only fix avoids most of it.

## 1. Liveness and attention

| Metric | Value | Source |
|---|---|---|
| Repo identity | Created 2019-09-12, 4,022 stars, 1,062 forks, 84 watchers, default branch `main`, primary language C++, Apache-2.0, not archived, not a fork, homepage `http://iree.dev/` | `gh repo view iree-org/iree --json createdAt,stargazerCount,forkCount,subscribers_count,isArchived,isFork,defaultBranchRef,primaryLanguage,licenseInfo,homepageUrl` |
| Last `main` commit | `80714577309e0530127e7e3943ff281d6253a209`, 2026-11-18T09:06:06Z, `[Codegen][CPU] Honor --iree-llvmcpu-skip-intermediate-roundings=false for RVV Zvfhmin f16 inner_tiled MMA (#25125)` | `gh api repos/iree-org/iree/commits/main --jq '.sha, .commit.author.date, .commit.message'` |
| Repo `pushedAt` | 2026-11-18T15:54:26Z | `gh repo view iree-org/iree --json pushedAt` |
| Open PRs / issues | 291 / 1,485 (REST `open_issues_count` 1,776 includes PRs) | `gh api graphql -f query='query { repository(owner:"iree-org",name:"iree"){ issues(states:OPEN){totalCount} pullRequests(states:OPEN){totalCount} } }'`, `gh api repos/iree-org/iree --jq '.open_issues_count'` |
| Required CI on `main` | `protected: true`; required contexts `pre-commit`, `DCO`, `ci_summary / summary`; enforcement `non_admins` | `gh api repos/iree-org/iree/branches/main --jq '.protected, .required_status_checks, .enforcement'` |
| Recent merges | #25125 2026-11-18T09:06Z (`liuyalong`, `CONTRIBUTOR`); #25295 2026-11-18T08:10Z (`mbknust`); #25291 2026-11-17T16:32Z; #25216 2026-11-17T13:12Z; #25172 2026-11-16T23:22Z; #25289 2026-11-16T12:11Z; #25249 2026-11-16T07:15Z; #25255 2026-11-16T08:59Z | `gh pr list --repo iree-org/iree --state merged --limit 30 --json number,title,author,mergedAt,authorAssociation`; `gh api repos/iree-org/iree/pulls/<n> --jq '.merged_at,.author_association'` |
| Reviewed merge shape | 10 PRs sampled (#25125, #25295, #25291, #25216, #25172, #25289, #25249, #25255, #25091, #25268): 1–2 commits, 1 approving reviewer, `CHANGES_REQUESTED` → `APPROVED` common | `gh api repos/iree-org/iree/pulls/<n>` + `…/pulls/<n>/reviews` + `…/pulls/<n>/commits` |
| Closed-unmerged examples | #25091 (`crystarm`, `NONE`, closed 2026-11-18), #25268 (`devtbi`, `CONTRIBUTOR`, closed 2026-11-14), #20620 (`dmahurin`, `NONE`, closed 2026-11-18) | `gh api repos/iree-org/iree/pulls/<n> --jq '.state,.user.login,.author_association,.closed_at'` |

**Interpretation.** Merge throughput is high and the queue moves daily. The
`NONE`-association merge search over the last 90 days returned empty, but that
is not proof that first-timers are never merged: two of the ten sampled PRs
are from authors whose association is `NONE` or a first contribution, and both
were closed unmerged, while the merged sample is dominated by repeat
contributors and maintainers. Treat "first PR merges" as unverified and plan a
small, unambiguous first change. Source for the negative search:
`gh search prs --repo iree-org/iree --state closed --merged --merged-at "2026-08-21..2026-11-19" --json number,authorAssociation --jq 'map(select(.authorAssociation=="NONE"))'` → `[]`.

## 2. Community standards / first contact

| Item | State | Source |
|---|---|---|
| Contributing guide | Root `CONTRIBUTING.md` plus official guide at `https://iree.dev/developers/general/contributing/`. Covers DCO, commit access, CODEOWNERS, coding policies, AI tool use | `gh api repos/iree-org/iree/contents/CONTRIBUTING.md -H 'Accept: application/vnd.github.raw+json'`; `gh api repos/iree-org/iree/contents/docs/website/docs/developers/general/contributing.md?ref=main -H 'Accept: application/vnd.github.raw+json'` |
| Governance | LF AI & Data Foundation "sandbox-stage" project; TSC oversight; TSC meetings open | raw contributing.md lines 24–35 |
| DCO | Required. DCO GitHub App enforced; every commit needs `Signed-off-by` unless cryptographically signed by an org member | raw contributing.md lines 37–70 |
| Code of Conduct | **None** (`codeOfConduct: null`). Security policy also absent (`isSecurityPolicyEnabled: false`, `securityPolicyUrl: ""`) | `gh repo view iree-org/iree --json codeOfConduct,isSecurityPolicyEnabled,securityPolicyUrl` |
| PR template | **None.** All five conventional paths return HTTP 404; `gh repo view … --json pullRequestTemplates` → `{"pullRequestTemplates":[]}` | `gh api repos/iree-org/iree/contents/.github/PULL_REQUEST_TEMPLATE.md` (and `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE`, `PULL_REQUEST_TEMPLATE.md`, `docs/.github/PULL_REQUEST_TEMPLATE.md`) |
| CLA | None found; DCO is the sign-off mechanism | root `CONTRIBUTING.md` and raw contributing.md; no CLA bot config observed |
| CODEOWNERS | `.github/CODEOWNERS` designates component reviewers. One approval by a project member with write access is technically sufficient to merge; larger cross-component changes should wait for code owners, optionally after an RFC | raw contributing.md lines 154–176 |
| Labels (exact names) | `good first issue 🌱`, `help wanted`, `documentation`, `bindings/python`, `compiler/tools`, `codegen/llvm`, `bug 🐞`, and others. A bare `good first issue` search returns nothing — the emoji is part of the name | `gh api repos/iree-org/iree/labels --jq '.[].name'`; `gh issue list --repo iree-org/iree --label "good first issue" --state open` → `[]` |

## 3. PR conventions (derived from 10 merged PRs, not from a template)

- **Title:** `[Component] Short imperative description`, e.g.
  `[Codegen][CPU] Honor --iree-llvmcpu-skip-intermediate-roundings=false for RVV Zvfhmin f16 inner_tiled MMA`.
- **Body:** technical rationale, what changed, and a tests section. Bug fixes
  carry `Fixes #NNNN` (the main HEAD commit body uses `Fixes: https://github.com/iree-org/iree/issues/25058`).
- **Trailers:** `Assisted-by: <tool name>` and `Signed-off-by: <name> <email>`.
- **Shape:** 1–2 squashed commits; one approving reviewer; review commonly moves
  from `CHANGES_REQUESTED` to `APPROVED` before merge.
- **Labels:** none of the sampled merged PRs carried labels. Do not rely on
  labels for visibility.

Source: `gh api repos/iree-org/iree/pulls/<n> --jq '.title,.body'` for
n ∈ {25125, 25295, 25291, 25216, 25172, 25289, 25249, 25255, 25091, 25268},
plus the `reviews` and `commits` sub-endpoints.

## 4. AI policy — favourable

The official contributing guide has a dedicated "AI tool use" section. Exact
text from `docs/website/docs/developers/general/contributing.md` lines 366–393:

- The project adopts the LLVM AI Tool Use Policy
  (`https://llvm.org/docs/AIToolPolicy.html`) and requires all AI-assisted
  contributions — PRs, issues, design proposals — to be reviewed and
  understood by the author.
- Contributors "must read and review all LLM-generated code or text before they
  ask other project members to review it."
- Transparency is required: label substantial tool-generated content with an
  `Assisted-by: tool-name` or `Co-authored-by: tool-name tool@email` trailer
  in the PR description.
- Self-written PR descriptions are "strongly recommended" (translation and
  copy-editing are allowed). The same expectation extends to code docs, issue
  descriptions and design proposals.
- An exception allows AI bot-authored PRs (dependency updates, build-script
  fixes) when the bot's maintainers are first in line to review them.

Observed practice matches the rule. Merged PRs declared `Claude Code`, `Codex`,
`OpenAI Codex`, `GPT-5.6 within Zed`, `Doubao`, `DeepSeek`, and
`Claude Fable 5.2` in `Assisted-by:` trailers. The main HEAD commit
(`8071457`) carries `Assisted-by: Claude Code, Doubao, DeepSeek` and
`Signed-off-by: Yalong <yalong@multicorewareinc.com>`, with
`verification.verified: true`.

**Consequence for us:** disclose the tool in the PR body, keep the body
human-written, and read every generated line before asking for review. This
costs one trailer and nothing else.

## 5. Candidate issues (open, unassigned, no open PR claim)

All four were checked against all 291 open PRs (cached from
`gh pr list --repo iree-org/iree --state open --limit 300 --json number,body,closingIssuesReferences`):
no `#<number>` body reference and no `closingIssuesReferences` entry claims any
of them. Claim-check re-run 2026-11-19 against the same cache.

| Issue | Title / shape | Labels | Age | Why tractable |
|---|---|---|---|---|
| [#20247](https://github.com/iree-org/iree/issues/20247) | `` `iree-build` python entry point doesn't work `` — entry-point ImportError | `bug 🐞`, `bindings/python`, `compiler/tools` | opened 2025-03-14, 1 comment, unassigned | Narrow Python packaging bug; no compiler build needed to reproduce or fix. Verify current repro before starting. |
| [#18018](https://github.com/iree-org/iree/issues/18018) | "Update descriptions and metadata for published python packages" | `documentation`, `bindings/python` | opened 2024-07-26, 1 comment, unassigned | Metadata/docs polish; smallest surface of the four. Highest confidence as a first PR. |
| [#8094](https://github.com/iree-org/iree/issues/8094) | "Add bindings for `iree_hal_allocator_statistics_fprint` in python `iree.runtime`" | `bindings/python` | opened 2022-01-12, 0 comments, unassigned | Concrete, named binding with an obvious API shape; may need a runtime build to test. |
| [#15487](https://github.com/iree-org/iree/issues/15487) | "Improve documentation for CPU target and feature selection" | `documentation`, `codegen/llvm` | opened 2023-11-08, 2 comments, unassigned | Docs-only, but accuracy depends on compiler flags; read the comments before claiming scope. |

Secondary candidates, same no-claim check:
[#19471](https://github.com/iree-org/iree/issues/19471) (`ml_dtypes` support),
[#19251](https://github.com/iree-org/iree/issues/19251) (docs versioning,
detailed spec — best "real feature" shape),
[#3973](https://github.com/iree-org/iree/issues/3973) (labelled
`good first issue 🌱` but MLIR compiler work — not tractable for us),
[#13714](https://github.com/iree-org/iree/issues/13714) (empty body, too vague).

Publication state for each: `gh api repos/iree-org/iree/issues/<n> --jq '.number,.state,.title,.created_at,.comments,.assignee,.labels'`.

## 6. Build and test burden — the main risk

- **Submodules:** `.gitmodules` lists 13, including `third_party/llvm-project`
  → `https://github.com/iree-org/llvm-project.git`, `third_party/stablehlo`,
  and `third_party/torch-mlir`. Clone needs `git submodule update --init`.
  Source: `gh api repos/iree-org/iree/contents/.gitmodules?ref=main -H 'Accept: application/vnd.github.raw+json'`.
- **Toolchain:** CMake + Ninja + clang/MSVC; recommended build uses
  `RelWithDebInfo`, assertions, split DWARF, thin archives, LLD; `ccache`
  recommended. Default build includes all small/medium compiler backends and
  all runtime HAL drivers; excludes CUDA/ROCm, Python bindings, sanitizers.
  Source: raw getting-started.md lines 1–120, 155–178.
- **Cost, in maintainers' words:** "The compiler build is complex. You will
  want a powerful machine… In 2023, we've seen builds take around 5-10 minutes
  on 64-core Linux machines." Disabling the compiler with
  `-DIREE_BUILD_COMPILER=OFF` "will drastically simplify the build".
  Source: raw `docs/website/docs/building-from-source/getting-started.md`,
  "Caution - slow builds" block.
- **Tests:** `ctest --test-dir ../iree-build/` after `cmake --build`. Full suite
  needs `cmake --build … --target iree-test-deps` (or `iree-run-tests`), and the
  docs warn that large tests are excluded by default and some require GPU
  hardware. Source: same raw file, "Tests and samples" section.
- **Local-verification ceiling, from a real PR:** closed-unmerged PR #25091
  states "compiler lit tests were not run locally. Running them requires
  downloading and building SO MANY THINGS (like pinned LLVM/MLIR toolchain and
  other third-party dependencies), I just don't have enough storage space
  right now." Source: `gh api repos/iree-org/iree/pulls/25091 --jq '.body'`.
- **Pre-commit hooks** (`.pre-commit-config.yaml`): `black 25.11.0`,
  `clang-format v21.1.8`, `markdownlint v0.47.0`, `forbid-tabs`, `typos`,
  `zizmor`, `buildifier`, `bazel_to_cmake_1/2`. The `pre-commit` context is a
  required merge gate, so these must be green before any PR.
  Source: `gh api repos/iree-org/iree/contents/.pre-commit-config.yaml?ref=main -H 'Accept: application/vnd.github.raw+json'`.

**Practical scope:** choose #18018 (documentation/metadata) or #20247 (Python
entry point) first. Both avoid the compiler build. If a change touches Python
bindings that need the runtime, configure with `-DIREE_BUILD_COMPILER=OFF` and
the CPU-only CMake example from the getting-started page, and report the
hardware limit honestly in the PR body.

## 7. Unverifiable / not checked

- **First-time-author merge rate.** The 90-day `NONE`-association merged search
  returned empty, but GitHub association values are not a reliable proxy for
  "first contribution", and the search API was rate-limited during this
  assessment. Treat as unknown, not as a rejection signal.
- **Current repro of #20247.** The issue is from 2025-03 and the Python
  packaging surface may have moved. No local or CI reproduction was attempted.
- **Exact wall-clock build time on our machine.** The 5–10 minute figure is a
  maintainer observation from 2023 on a 64-core Linux box, not a measurement
  here.
- **Whether any of the four candidate issues is informally claimed** in a
  comment, Discord thread, or TSC meeting. Only open-PR body and
  `closingIssuesReferences` claims were checked; issue comments were read for
  the four candidates but informal claims cannot be ruled out.
- **No clone was made**, so no local lint/typecheck/build evidence exists for
  this assessment. All repository facts come from the GitHub API and raw file
  reads listed above.

## Source list

Primary sources used, with the exact retrieval form:

- `gh repo view iree-org/iree --json createdAt,stargazerCount,forkCount,subscribers_count,isArchived,isFork,defaultBranchRef,primaryLanguage,licenseInfo,homepageUrl,pushedAt,codeOfConduct,isSecurityPolicyEnabled,securityPolicyUrl,repositoryTopics`
- `gh api repos/iree-org/iree --jq '.open_issues_count'`
- `gh api graphql -f query='query { repository(owner:"iree-org",name:"iree"){ issues(states:OPEN){totalCount} pullRequests(states:OPEN){totalCount} } }'`
- `gh api repos/iree-org/iree/commits/main --jq '.sha,.commit.author.date,.commit.message'`
- `gh api repos/iree-org/iree/branches/main --jq '.protected,.required_status_checks,.enforcement'`
- `gh pr list --repo iree-org/iree --state merged --limit 30 --json number,title,author,mergedAt,authorAssociation`
- `gh pr list --repo iree-org/iree --state open --limit 300 --json number,body,closingIssuesReferences` (cached at `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/iree_open_prs.json`)
- `gh api repos/iree-org/iree/pulls/<n>` and sub-endpoints `/reviews`, `/commits` for n ∈ {25091, 25125, 25172, 25216, 25249, 25255, 25268, 25289, 25291, 25295}
- `gh api repos/iree-org/iree/issues/<n>` for n ∈ {3973, 8094, 13714, 15487, 18018, 19251, 19471, 20247}
- `gh api repos/iree-org/iree/labels --jq '.[].name'`
- `gh api repos/iree-org/iree/contents/<path>?ref=main -H 'Accept: application/vnd.github.raw+json'` for `CONTRIBUTING.md`, `.gitmodules`, `.pre-commit-config.yaml`, `docs/website/docs/developers/general/contributing.md`, `docs/website/docs/building-from-source/getting-started.md`
- Official site pages: `https://iree.dev/developers/general/contributing/`, `https://iree.dev/building-from-source/getting-started/`
- LLVM policy linked by the project: `https://llvm.org/docs/AIToolPolicy.html`
