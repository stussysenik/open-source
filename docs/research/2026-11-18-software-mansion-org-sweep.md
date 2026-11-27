# Software Mansion org sweep — where an outside PR can land

Date: 2026-11-18. Read-only research on primary GitHub data (`gh api`, repo
files). No clone, fork, commit, push, PR, issue comment or reviewer reply.

Raw evidence:

- `2026-11-18-sw-mansion-rn-raw.md` — React Native cluster (12 repos)
- `2026-11-18-sw-mansion-tooling-raw.md` — TS/tooling cluster (11 repos)
- `2026-11-18-sw-mansion-rust-elixir-raw.md` — Rust/Elixir cluster (15 repos)

Method: all 38 public repos in the first `gh api orgs/software-mansion/repos`
page were screened; 15 active ones got a contribution-gate check, a 100-PR
closed-window sample, and an issue/PR collision check. Merge speed uses
`merged_by != author` — `merged_by == author` exposes write access and removes
the maintainer self-merge inflation that makes several repos look outsider-friendly.

## Verdict

TypeGPU is the wrong vehicle for new work, and the data agrees with the owner's
"hand-coded" read: one maintainer's taste decides, two prior attempts (#3302,
#3323) died from review starvation, and our #3389 has zero human reviews.

The right focus is two lanes:

1. **Fast close** — `agentic-engineering`, docs-only, 0 open PRs, smallest
   sampled outside PR merged in 27.8 h.
2. **Real engineering credit** — `react-native-svg`, TS-only Strict-API
   migration, 8k stars, 10 `help wanted` + 8 `good first issue`.

## Ranked repos

| Rank | Repo | Outside signal | Cost |
|---|---|---|---|
| 1 | `agentic-engineering` | 15/15 sampled merges by `mkaput`, squash, 0 open PRs, +2/−1 outside PR #46 merged 27.8 h, README "feel free to submit a Pull Request" | 34 stars, docs-only, 1 open issue — low name value |
| 2 | `react-native-svg` | 14/15 sampled merges external, all by `jakex7`, zero bot reviews, 100% squash, #3056 merged 37.7 h, CONTRIBUTING "prefer small pull requests focused on one change" | median 145.6 h, 109 open PRs, starter issues from 2019–2020 |
| 3 | `react-native-executorch` | median 21.9 h, 11/15 merges external, 6 open PRs, human review on all samples, CONTRIBUTING invites unassigned issues | most open work is heavy model export across two repos |
| 4 | `live-debugger` | 9/9 sampled community PRs outsider-written and maintainer-merged, 0 open PRs, CONTRIBUTING welcomes contributions | median ~124 h, issues skew feature/research, Elixir |
| 5 | `enriched-markdown` | median 60.9 h, 16 community PRs, last merge 2026-11-17 | 54 open PRs, PR checklist demands iOS + Android + E2E |
| 6 | `scarb` | 5 `good first issue` + 9 `help wanted`, 2 open PRs, genuine outsider #3309 merged 2026-11-10 | only 4 genuine outside PRs in 100 closed |

Rejected: `radon-ide` (1.4 h median is 10/15 contractor self-merges, no
CONTRIBUTING, six GFI bugs 617–749 days old); `react-native-reanimated` (340.8 h
median, 232 open PRs, PR template mandates an AI-authorship preamble);
`pathfinder` (14/15 self-merged), `cairo-lint` (7/7), `starknet-jvm` (10/14
self-merged); `react-native-worklets` (issues/PRs disabled). No CLA gate and no
explicit "no outside PRs" rule found in any repo.

## Candidate issues (verified 2026-11-18)

| Issue | Why | Risk |
|---|---|---|
| `agentic-engineering#48` | Opened 2026-11-17, 0 comments, unassigned, no PR references it. Reporter supplies the exact one-sentence MDX addition about Claude token counts. Docs-only build (`bun lint` + build). | Reporter ends "Happy to open a pull request with this" — a soft claim. Also links his own calculator; take the factual sentence only, not the promo link. Recheck immediately before coding. |
| `react-native-svg#3074` | Opened 2026-10-14, 0 comments, unassigned, outside reporter, no PR references it. TS-only: private `react-native/Libraries/...` Fabric imports → public package-root `CodegenTypes` / `codegenNativeComponent`. Minimal repro repo and `yarn typecheck:fixed` provided. No device or native build. | Body also asks to regenerate published declarations and decide a minimum RN version — that can widen scope. Land the source-file migration first; ask in-thread about generated artifacts. |
| `enriched-markdown#1208` | Opened 2026-11-18, 0 comments, cause already located in state reporting. | Kotlin multiplatform; E2E gate needs devices. |
| `scarb#1041` | Docs-only manifest-field generation, 0 comments, unassigned. | 1044 days old — stale; may be obsolete. |
| `pathfinder#3615` | Snapshot docs, opened 2026-11-09, 0 comments, no PR. | Rust, low credit, self-merge-dominated repo. |
| `starknet-jvm#652` | Gradle version catalog, opened 2026-11-12, body gives mechanism. | Kotlin/JVM; repo mostly self-merged. |

Do not touch: `scarb#623`, `scarb#1152`, `cairo-lint#82` (claimed in comments or
OnlyDust); `react-native-gesture-handler#4656` ("Can I work on this?" comment);
`react-native-reanimated#11148/#11153/#11154` (clean but slow, AI preamble required).

## AI policy — exact answer

There is no binding AI-contributor rule anywhere checked: no CLA, no AI clause
in CONTRIBUTING or gate files in the 38 repos screened. Software Mansion's
`.github` holds only a profile. Disclosure is customary, not required — TypeGPU
merged PRs #3252, #3200, #2304, #2996, #3204 use varied AI lines.

The org's own guide states the norm, in
`agentic-engineering/src/content/docs/getting-started/first-steps-in-mature-projects.mdx`
under "Agent use must be negotiated":

> "In external collaboration, though, behave as a human owner. Do not spam
> reviewers with slop. Consider writing PR descriptions yourself."

> "In the end, you are the one who takes ownership of shipped code."

`legal-compliance.mdx` adds: "Agent-generated code does not shift legal or
professional responsibility away from the engineer or organization that ships it."

Practical reading: use AI freely on the code and tests, disclose it briefly,
and have the owner write the PR description. That matches our standing workflow.

## Close-out status of the three open software-mansion PRs

- `TypeGPU#3389`: MERGEABLE, head `28033e10b9` after a concurrent 2026-11-18
  fix for pullfrog's untyped-array finding. pullfrog commented on the new head
  at 14:08; no human review. Blocker: iwoplaza's review. Owner previously chose
  not to request a reviewer; revisit that if closing is the priority.
- `argent#2001`: hubgan CHANGES_REQUESTED on `4469c6c`; our inline reply and fix
  `df9b249` landed 2026-11-17, with a real 8.9 MB Instruments-trace wire repro.
  Blocker: his re-review.
- `argent#2002`: REVIEW_REQUIRED, zero reviews, untouched since 2026-11-18.
  Blocker: reviewer assignment.

All three are code-complete. No amount of additional code closes them; only
maintainer attention does. Any reviewer reply or issue comment stays owner-gated.

## Recommendation

Start with `agentic-engineering#48` for the fastest genuine close, then
`react-native-svg#3074` for the strongest TS engineering signal. Recheck both
for a competing PR immediately before writing code. Keep the existing three PRs
on a review nudge, not a rewrite.

Unknowns: `merged_by == author` is an inference from public write access, not
verified employment; contractor affiliation is invisible. Previous tool
quota limits mean AI clauses in un-fetched files were not checked, and the
claimed checks are `#N` string matches rather than a semantic scan.

Correction 2026-11-18: `react-native-executorch#1581` was evaluated live as a
possible fast lane and rejected. Merged PR #1586 (2026-11-02) already adds the
version summary and supported-model list to `llms.txt`, implementing the
issue's first three checkboxes. The target line in `agentic-engineering#48` was
re-read on GitHub and still lacks the model-dependence caveat, so that issue
remains the first pick.

Correction 2, 2026-11-18: `react-native-svg#3074` is also already fixed. Current
`main` `src/fabric/CircleNativeComponent.ts` imports `codegenNativeComponent`
and `CodegenTypes` from `react-native`; commit `b6269e0` (2026-10-15, PR #3083
"drop support for React Native <0.80") performed the migration the day after
the issue was filed. Both "best candidates" from the first sweep were stale —
candidate discovery now requires a current-`main` code quote before selection.
