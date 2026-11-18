# 2026-11-17 — frameworks / already-measured repos — mergeability raw findings

Cluster: tldraw/tldraw, facebook/react, angular/angular, sveltejs/svelte,
nuxt/nuxt, GraphiteEditor/Graphite.

Read-only `gh api` calls as `stussysenik`. No clones, no posts, no code edits.
Refresh of `targets/merge-speed.csv` (measured 2026-11-16) plus contribution
policy capture. Raw machine output kept at `/tmp/frames_raw.json`; policy source
text at `/tmp/frames_policies/`.

## Method

- Repo facts: `gh api repos/OWNER/REPO` (stars, open_issues, archived,
  pushed_at, default_branch, license).
- Merge latency: `gh api repos/OWNER/REPO/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=N`,
  pages 1→3, stopping once ≥15 merged PRs with `author_association == "CONTRIBUTOR"`
  are collected. Hours = `(merged_at - created_at)`. Median and
  `pct_under_24h` (strict `< 24`) computed in `python3`.
- Policy: `CONTRIBUTING.md` + PR template via `gh api .../contents/...` base64
  decoded. Graphite has no root/`.github` CONTRIBUTING; its contributor guide
  lives under `website/content/volunteer/guide/` and was fetched explicitly.
- `gh pr list --json authorAssociation` was not used (fails here); REST
  `author_association` only.

### Comparison caveat [I]

The CSV was measured with a different filter: "most recent 50–60 merged PRs",
excluding bot logins, dependency/version bumps, owners, members and
collaborators — that keeps `FIRST_TIMER`, `FIRST_TIME_CONTRIBUTOR` and `NONE`
authors too. This refresh keeps **only** `CONTRIBUTOR` and paginates up to 300
recently-updated closed PRs. Different filter *and* different window, so the
`n` values and medians are not strictly apples-to-apples with the CSV. Material
moves are flagged per repo; the direction of each move is still informative.

## tldraw/tldraw

stars=51,465 | n=38 | median_h=1.6 | pct_under_24h=76.3 | CSV=19.9h / 66% / n=29

Repo facts: open_issues=617, archived=false, pushed=2026-11-17, branch=main,
license=NOASSERTION. Material move: much faster than CSV. 14 of 38 contributor
PRs merged in under 15 minutes; one 1298h outlier. [I] The newly collected
window is dominated by a burst of very fast merges (PRs 11546, 11450, 11547,
…), which pulls the median down.

Policy (cited): `CONTRIBUTING.md` — "We are **not accepting contributions** …
Pull requests are turned off for this repository"; create an issue instead.
Linked issue #7695 "Contributions policy" (opened 2026-01-15, updated
2026-10-13) — "begin **automatically closing pull requests from external
 contributors**", attributed to a rise in AI-generated PRs; "temporary policy".
PR template asks for change type, test plan, unit/e2e tests, release notes,
GIFs/images before-and-after. No CLA/DCO or signed-commit requirement in the
local files. [I] A new community campaign PR would be auto-closed, so the fast
raw latency does not translate to real mergeability.

Learning value: FDE/design-engineering — the repo is a canvas/whiteboard SDK
and the PR template explicitly asks for before/after GIFs and release notes,
i.e. visual-output iteration. [I] Low actionable value while external PRs are
closed.

## facebook/react

stars=252,897 | n=18 | median_h=53.3 | pct_under_24h=38.9 | CSV=30.3h / 50% / n=8

Repo facts (API returns `full_name=react/react`): open_issues=1,561,
archived=false, pushed=2026-11-17, branch=main, license=MIT. Material move:
slower than CSV, and n rose from 8 to 18. Three very long-tail PRs (1467h,
2880h, 3093h) are in the window.

Policy (cited): `CONTRIBUTING.md` is a pointer to the off-repo guide at
reactjs.org/docs/how-to-contribute.html [I]. `PULL_REQUEST_TEMPLATE.md` —
fork and branch from `main`; run `yarn`, `yarn test`, `yarn test --prod`,
`yarn prettier`, `yarn lint`, `yarn flow`; "If you haven't already, complete the
CLA" (CLA required). Three mandatory fields: Summary, How did you test this
change? — "If you leave this empty, your PR will very likely be closed."
No DCO, signed-commit rule, AI policy, or explicit linked-issue requirement in
the local files [I]. No starter-issue invitation labels in the local files [I].

Learning value: ML/AI-research-adjacent only in the sense of a huge, highly
contested runtime — the real skill is deep compiler/renderer internals and
process discipline. [I] Prefer FDE: the transferable artifact is rigorous
test/CLA hygiene on a 250k-star codebase, not AI research.

## angular/angular

stars=101,606 | n=30 | median_h=57.5 | pct_under_24h=20.0 | CSV=54.4h / 32% / n=50

Repo facts: open_issues=959, archived=false, pushed=2026-11-17, branch=main,
license=MIT. Median close to CSV; `pct_under_24h` fell from 32% to 20% and n
fell from 50 to 30. Two extreme outliers (1775h, 6569h).

Policy (cited): `CONTRIBUTING.md` — CLA required, "We cannot accept code
without a signed CLA"; author all commits with the email associated with the
CLA signature. Search for an existing PR; issue must clearly describe the
problem (minimal reproduction); "Discussing the design in an issue upfront";
"Ideally the PR should be tied to an issue, but this is not required";
"Do not open pull requests that are addressing feature requests that are not
labeled as 'help wanted'"; micro-optimizations need a benchmark; changes must
be well tested. Precise commit-message conventions; toolchain detail deferred
to `contributing-docs/building-and-testing-angular.md` [I]. PR template adds
commit-message/tests/docs checklist, PR Type, Issue Number, breaking-change
question. No AI-use policy in the checked files [I]. "help wanted" is the
starter-ish invitation label named for feature work.

Learning value: FDE — Angular is a full framework with heavy design-upfront
culture; the transferable skill is structured issue→design→PR discipline on a
Google-CLA codebase. [I] Not an ML/AI-research target.

## sveltejs/svelte

stars=89,564 | n=17 | median_h=64.1 | pct_under_24h=17.6 | CSV=71.2h / 18% / n=11

Repo facts: open_issues=1,314, archived=false, pushed=2026-11-17, branch=main,
license=MIT. Broadly stable vs CSV (slightly faster median, same low 24h rate);
n rose 11→17.

Policy (cited): `CONTRIBUTING.md` — "A good starting point would be issues
tagged [good first issue]" (starter invitation label), plus triage work;
toolchain `pnpm install`, `pnpm dev`, `pnpm test`, `pnpm check`, `pnpm lint`,
`npx changeset`; Chromium via `pnpm playwright install chromium`. PR template
— "It's really useful if your PR references an issue … ahead of time" and RFC
for large changes; prefix title `feat:`/`fix:`/`chore:`/`docs:`; test plan
required; failing-then-passing test ideal; changeset required for changes under
`packages/svelte/src`; `pnpm test` and `pnpm lint`. No CLA/DCO, signed commits,
or AI policy in the checked files [I].

Learning value: FDE — compiler-driven UI with a changeset/runtime-test matrix;
good for learning tight, typed contribution hygiene and DOM-update internals.
[I] ML/AI relevance minimal.

## nuxt/nuxt

stars=61,074 | n=23 | median_h=6.3 | pct_under_24h=78.3 | CSV=472.5h / 0% / n=2

Repo facts: open_issues=468, archived=false, pushed=2026-11-17, branch=main,
license=MIT. Material move: the largest swing in the cluster. [I] CSV had only
2 contributor PRs (hence 472.5h); the refreshed window has 23 recent merges,
18 of them under 24h, so the earlier number was a tiny-sample artifact rather
than a true policy change. Two long tails (918h, 1781h).

Policy (cited): `CONTRIBUTING.md` — "we love contributions of all kinds!";
full guides off-repo at nuxt.com/docs/community/contribution. Setup: fork,
latest Node, `corepack enable`, `pnpm install --frozen-lockfile`,
`pnpm dev:prepare`. Features: open a feature request issue first and "should
be confirmed by a team member before building out a feature in a PR"; bug
fixes check existing issue; batch typo fixes. Conventional Commits with monorepo
scopes; tests at cheapest layer; Playwright Chromium for fixtures/e2e.
**AI-Assisted Contributions** — "thoughtful use of AI tools" allowed with two
principles: "Never let an LLM speak for you" (own words for comments/issues/PR
descriptions) and "Never let an LLM think for you" (submit only what you fully
understand). Notably: automated agents may add `🤖🤖🤖` to the end of a PR/issue
title to opt in to a fast-track merge/issue flow. No PR template found at
standard paths [I]. No CLA/DCO or signed-commit requirement in local files [I].

Learning value: FDE — Nuxt's agent fast-track and explicit AI policy make it
the most directly actionable framework target for an AI-assisted contribution
campaign. [I] ML/AI research content is minimal; the transferable skill is
full-stack framework build/test layering.

## GraphiteEditor/Graphite

stars=27,970 | n=11 | median_h=993.0 | pct_under_24h=9.1 | CSV=807.6h / 0% / n=6

Repo facts: open_issues=386, archived=false, pushed=2026-11-17, branch=master,
license=Apache-2.0. Still the slowest in the cluster; median worsened from 808h
to 993h. Required 3 pages to reach 11 contributor PRs. Only 1 of 11 merged
under 24h; five took >1600h.

Policy (cited): no root/`.github` CONTRIBUTING.md [I]; guide at
`website/content/volunteer/guide/starting-a-task/`. `ai-contribution-policy.md`
— "**zero-tolerance** for contributing undisclosed AI-generated content";
"AI slop, 'vibe-coded', or agent-written PRs are strictly forbidden and may be
treated as malicious spam attacks … resulting in a ban"; non-agent tooling may
assist single lines (no disclosure) or generate <40-line snippets (disclosure
required); PR descriptions and reviewer replies must be human-written; AI lines
must be justified as self-review comments on the diff. `submitting-a-contribution.md`
— draft PR until ready, kebab-case branch (never `master`), self-review,
`Closes`/`Resolves`/`Fixes` for issues (or Discord message link), comment on the
issue for assignment after merge, `cargo test --all-features`, `cargo fmt`,
`cargo clippy`, fork CI needs maintainer approval, two-stage QA + code review
(often by founder Keavon), squash-merge to `master`, "aim to review within a few
days". PR template repeats the zero-tolerance rule, requires a strictly
human-written description, before/after video and screenshots, and task links.
No CLA/DCO or signed-commit requirement in checked docs [I]. Discord
`#✅code-todo-list` is the task source [I].

Learning value: FDE (strongest in cluster) — a Rust/WASM graphics editor with
a rigorous QA/design-review bar; high visual/design-engineering learning value.
[I] Effectively closed to AI-assisted/agent PRs, so as a campaign target it is
a poor fit despite the skill fit.

## Cluster verdict

Raw latency ranks tldraw (1.6h) ≫ nuxt (6.3h) ≫ React (53h) ≈ Angular (58h) ≈
Svelte (64h) ≫ Graphite (993h), but two fastest numbers are misleading: tldraw
has publicly closed external PRs since 2026-01, while nuxt's 6.3h is a
recovered small-sample swing rather than a new policy. [I] The genuinely
highest-mergeability framework targets here are **nuxt/nuxt** (explicit AI
policy plus an agent fast-track) and, with caveats, the slow-but-open
React/Angular/Svelte set; Graphite's design-engineering value is real but its
zero-tolerance AI rule makes it a non-target for AI-assisted work.
