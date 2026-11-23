# Similar-to-TresJS / Vue-Vite OSS targets — ranked check (2026-11-22)

Scope: read-only evaluation of Vue-ecosystem and Three.js/rendering repos as
contribution targets similar to `Tresjs/tres` and the Vue/Vite stack.

No-write disclaimer: no clone, fork, commit, push, PR, issue comment, label or
any other change was made to any target repo. All facts come from GitHub REST
and GraphQL read calls plus in-repo policy files fetched through the contents
API. This is the only file written.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

Method: merged window 2026-10-23 → 2026-11-22 (30 days). Community PR =
`authorAssociation` in `NONE`, `CONTRIBUTOR`, `FIRST_TIMER`,
`FIRST_TIME_CONTRIBUTOR`; bots and bot logins mislabeled `CONTRIBUTOR`
(`[bot]`, `-bot`, `dependabot`, `renovate`, `github-actions`, `antfubot`,
`vitest-release-bot`) excluded. `Median h` is `createdAt`→`mergedAt`, with
dependency/version-bump PRs removed. `%<24h` is strict. Flags: VOID (closed to
outsiders), SKEW (staff/bot/one-author inflated), THIN (n<10), NO DATA (0
community merges) — same vocabulary as `docs/oss-mergeability-2026-11-17.md`.
Thin and zero samples widened to 90 days (2026-08-24 →) and labeled.

Canonical fetch used throughout, one page of 100 with cursor pagination:

```
gh api graphql -f 'query=query($q:String!,$after:String){search(query:$q,type:ISSUE,first:100,after:$after){issueCount pageInfo{hasNextPage endCursor} nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}}' -f 'q=repo:<slug> is:pr is:merged merged:>=2026-10-23'
```

Already covered elsewhere and not re-researched: vuejs/core, Tresjs/tres,
vitejs/vite, nuxt/nuxt, mui/material-ui, radix, carbon, tldraw, bun, prettier,
docusaurus, zod, daisyui, mermaid, shadcn, onlook, fumadocs, openui, penpot,
opencode, immich, llvm, react, svelte, angular. `pmndrs/zustand` is a recap only
(8.6h / 75% / n=28 in the 2026-11-17 doc; "We don't accept direct pull
requests" — discuss first), no re-measure. [F] local file read

## Ranked table

Sorted by bump-cleaned median ascending. Raw medians and skew-adjusted numbers
are in the per-repo notes.

| Repo | Median h | %<24h | n | Flag | AI policy | Starter issues | Gate notes |
|---|---:|---:|---:|---|---|---|---|
| `vuejs/pinia` | 3.0 | 71% | 7 | SKEW, THIN | none found | 0 | PR template: "include a test"; `npm test`; 4 workflows; fast tail is one author's docs-link PRs |
| `mrdoob/three.js` | 7.1 | 83% | 163 | — | none found; `llms.txt` exists | 0 (any label) | branch from `dev`; example + screenshot encouraged; no CLA/DCO found; 6 workflows |
| `vuejs/router` | 14.2 | 65% | 17 | SKEW | none found | 0 | `AGENTS.md` contract-first (docs/types/tests); check Playwright image pin; 6 workflows |
| `vitest-dev/vitest` | 18.6 | 57% | 28 | GATED | explicit, AI-permissive with disclosure | 0; 2 `approved`, both have open PRs | 1-PR cap for non-write access; first-timer PRs auto-close unless tied to an untaken `approved` issue; 15 workflows |
| `unocss/unocss` | 23.1 | 57% | 30 | SKEW | none found | 3 `help wanted`, newest 2026-09-29 | `.github/CODEOWNERS`; pnpm + Node>=24; conventional commits; `pnpm test` + `pnpm typecheck`; 6 workflows |
| `vueuse/vueuse` | 544.7 | 0% | 7 | THIN, SLOW | anti-AI: primarily-AI PR "may be closed" | 3 `good first issue`, newest 2026-05-09 | PR template checklist + own-understanding checkbox; pnpm; 4 workflows; last community merge 2026-11-10 |

## Per-repo notes

### 1. vuejs/pinia — 3.0h headline is a docs-link farm

- **[F]** 9 PRs merged in 30d; 8 community. Median 3.0h, 75% <24h, 88%
  <72h; bump-cleaned n=7, median 3.0h, 71% <24h. Last community merge
  2026-11-22T07:45:08Z — active, not retired.
  `gh api graphql -f 'query=search(query:"repo:vuejs/pinia is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){issueCount nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** One author `abdul-karim-mia` owns 4/8 PRs, all canonical-URL/doc
  link edits (#3216, #3215, #3214, #3213). Drop that author: n=4, median
  23.4h. Drop docs/chore too: n=2, median 133.4h. The 3.0h number is SKEW,
  not a merge lane. Same pattern appears in `vuejs/router`.
  `gh api graphql -f 'query=search(query:"repo:vuejs/pinia is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){nodes{... on PullRequest{number author{login} title}}}'`
- **[F]** 90-day widen (2026-08-24): total 23, community 19, median 3.2h,
  79% <24h, cleaned median 3.2h — the skew persists across a larger sample.
  `.github/CONTRIBUTING.md` requires tests for features/bugfixes; PR template
  says "Please make sure to include a test!". No CLA/DCO/AI policy file found.
  `gh api repos/vuejs/pinia/contents/.github/CONTRIBUTING.md`;
  `gh api repos/vuejs/pinia/contents/.github/PULL_REQUEST_TEMPLATE.md`
- **[F]** 0 open `good first issue` / `help wanted` / `beginner friendly`.
  `gh api graphql -f 'query=search(query:"repo:vuejs/pinia is:issue is:open label:\"good first issue\"", type: ISSUE, first:100){issueCount}'`
- **[I]** Not a first-PR target: the only fast merges are low-value doc
  edits from one account, and the two substantive merges took ~133h.

### 2. mrdoob/three.js — robust fastest real rendering surface

- **[F]** 298 PRs merged in 30d; 164 community. Median 7.2h, 83% <24h,
  95% <72h; bump-cleaned n=163, median 7.1h, 83% <24h. Last community
  merge 2026-11-22T13:56:31Z; repo `pushed_at` 2026-11-22T15:35:17Z,
  `archived=false`, default branch `dev`. Active, not retired.
  `gh api graphql -f 'query=search(query:"repo:mrdoob/three.js is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){issueCount nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}'`;
  `gh api repos/mrdoob/three.js --jq '{archived,pushed_at,default_branch}'`
- **[F]** Skew test passes. Top authors `HEOJUNFO` 28, `bhouston` 20,
  `arodic` 9. Drop both top authors: n=116, median 9.0h, 82% <24h, 95%
  <72h. Drop docs as well: n=113, median 8.7h, 81% <24h. The fast median
  survives every cut.
  `gh api graphql -f 'query=search(query:"repo:mrdoob/three.js is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){nodes{... on PullRequest{author{login} title createdAt mergedAt}}}'`
- **[F]** Community merges are substantive rendering work: WebGPURenderer
  tangent fixes, Gaussian Splat `dispose()`, TAA reprojection, FXAA shader
  warnings, GLTFExporter camera names. Real design/rendering surface, not
  docs. [F] same GraphQL dataset
- **[F]** Gate is light. `.github/CONTRIBUTING.md` (79 lines): Node.js,
  `npm ci`, `npm run test` (lint + unit), branch from `dev`, no build files,
  "good to also add an example and screenshot", separate branch per patch.
  No CLA, DCO or AI/LLM restriction in the contributing or PR template.
  PR template asks for related issue + description + optional funding line.
  6 workflow files. `llms.txt` at root points to
  `https://threejs.org/docs/llms.txt` and `llms-full.txt` for inline TSL docs.
  `gh api repos/mrdoob/three.js/contents/.github/CONTRIBUTING.md`;
  `gh api repos/mrdoob/three.js/contents/.github/pull_request_template.md`;
  `gh api repos/mrdoob/three.js/contents/.github/workflows --jq length`;
  `gh api repos/mrdoob/three.js/contents/llms.txt`
- **[F]** 0 open issues with `good first issue` or `help wanted` (412 open
  total). Entry is via unlabeled bug issues in loaders/shaders/renderers.
  `gh api graphql -f 'query=search(query:"repo:mrdoob/three.js is:issue is:open label:\"good first issue\"", type: ISSUE, first:100){issueCount}'`;
  `gh api repos/mrdoob/three.js --jq .open_issues_count`
- **[I]** Best fit: high-volume, fast, verified loop on a genuine 3D surface.
  Ramp cost is real (WebGL/WebGPU internals), but small loader/shader fixes
  have a self-contained repro and an example screenshot as proof.

### 3. vuejs/router — decent raw median, thin substantive lane

- **[F]** 53 merged in 30d; 17 community. Median 14.2h, 65% <24h, 76%
  <72h; bump-cleaned median 14.2h (n=17). Last community merge
  2026-11-22T07:44:10Z; `pushed_at` 2026-11-22T07:44:11Z. Active.
  `gh api graphql -f 'query=search(query:"repo:vuejs/router is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){issueCount nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** SKEW: `abdul-karim-mia` again owns 4/17 canonical-link doc PRs.
  Drop that author: n=13, median 21.1h. Drop docs: n=4, median 128.3h,
  only 25% <24h. One `dependabot` PR was mislabeled `CONTRIBUTOR` and is
  excluded. `gh api graphql -f 'query=search(query:"repo:vuejs/router is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){nodes{... on PullRequest{author{login} title}}}'`
- **[F]** `AGENTS.md` is contract-first: check docs, types and tests before
  declaring a bug fixed; assert generated code with inline snapshots or
  `toContain`; pin the Playwright container image when upgrading Playwright.
  `CLAUDE.md` (123 lines) and 6 workflows. 0 starter-label issues.
  `gh api repos/vuejs/router/contents/AGENTS.md`;
  `gh api repos/vuejs/router/contents/.github/workflows --jq length`
- **[I]** Good Vue-stack familiarity, but the fast lane is docs; real code
  fixes are ~128h on n=4. Third choice at best.

### 4. vitest-dev/vitest — best AI policy, closed entry gate

- **[F]** 146 merged in 30d; 31 community after dropping `vitest-release-bot`
  (2 PRs mislabeled `CONTRIBUTOR`). Median 19.2h, 58% <24h, 77% <72h;
  bump-cleaned n=28, median 18.6h, 57% <24h. Last community merge
  2026-11-19T12:26:17Z. Active.
  `gh api graphql -f 'query=search(query:"repo:vitest-dev/vitest is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){issueCount nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** Skew test passes: top 3 authors `magurotuna` 5, `maschwenk` 3,
  `aslushnikov` 3; drop them → n=20, median 17.1h; drop docs/devops → n=16,
  median 18.6h, 62% <24h. The speed is real.
  `gh api graphql -f 'query=search(query:"repo:vitest-dev/vitest is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){nodes{... on PullRequest{author{login} title createdAt mergedAt}}}'`
- **[F]** Explicit AI policy — `AI_POLICY.md` welcomes AI use under two
  rules: "Never let an LLM speak for you" and "Never let an LLM think for
  you". AI may generate code; descriptions must be in the contributor's own
  voice; contributions must be fully understood and explainable. Based on
  Human Voice policy 1.0.0 (2026-09-23). `AGENTS.md` line 9 forbids an agent
  posting without manual operator approval; line 9 also warns that a fully
  automated PR can get the author banned.
  `gh api repos/vitest-dev/vitest/contents/AI_POLICY.md`;
  `gh api repos/vitest-dev/vitest/contents/AGENTS.md`
- **[F]** Hard gate, `AGENTS.md:264-266`: "limit of 1 PR if you don't have
  write access"; "A PR from a user who has not contributed before and is not
  an approved contributor is closed automatically as soon as it is opened,
  unless it fixes an open issue with the `approved` label that has no other
  open PR". 15 workflows. `pnpm` monorepo, oxlint/oxfmt, build before test.
  `gh api repos/vitest-dev/vitest/contents/AGENTS.md`;
  `gh api repos/vitest-dev/vitest/contents/.github/workflows --jq length`
- **[F]** Only 2 open `approved` issues: #11660 and #9006. Both already have
  an open PR (#11909 and #11848). So no untaken approved issue exists for a
  first PR. 0 `good first issue` / `help wanted`.
  `gh api graphql -f 'query=search(query:"repo:vitest-dev/vitest is:issue is:open label:\"approved\"", type: ISSUE, first:100){issueCount nodes{... on Issue{number}}}'`;
  `gh api graphql -f 'query=search(query:"repo:vitest-dev/vitest is:pr 11660", type: ISSUE, first:20){nodes{... on PullRequest{number state}}}'`
- **[I]** The AI policy fits the campaign perfectly, but the entry door is
  shut until a new `approved` issue appears with no PR. Watch, do not lead.

### 5. unocss/unocss — real design surface, moderate skew

- **[F]** 54 merged in 30d; 31 community. Median 23.0h, 58% <24h, 71%
  <72h; bump-cleaned n=30, median 23.1h, 57% <24h. Last community merge
  2026-11-22T13:45:47Z; `pushed_at` 2026-11-22T13:49:40Z. Active.
  `gh api graphql -f 'query=search(query:"repo:unocss/unocss is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){issueCount nodes{... on PullRequest{number createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** Moderate SKEW: `hexlabelposition` 6, `AndrewBogdanovTSS` 4.
  Drop both: n=21, median 29.3h, 48% <24h. Drop docs/chore/tests: n=15,
  median 67.8h, 33% <24h. No AI policy file found; `.github/CODEOWNERS`
  exists (7 lines), 6 workflows, no CLA/DCO found.
  `gh api graphql -f 'query=search(query:"repo:unocss/unocss is:pr is:merged merged:>=2026-10-23", type: ISSUE, first:100){nodes{... on PullRequest{author{login} title createdAt mergedAt}}}'`;
  `gh api repos/unocss/unocss/contents/.github/CODEOWNERS`
- **[F]** Gate from `.github/CONTRIBUTING.md`: pnpm workspaces, pnpm 12.16.1
  via Corepack, Node >= 24, `pnpm install --frozen-lockfile`, test in the
  playground (`pnpm play`), `pnpm test` + `pnpm typecheck`, conventional
  commits, PR to `main`. 3 open `help wanted` issues, newest updated
  2026-09-29. 0 `good first issue`.
  `gh api repos/unocss/unocss/contents/.github/CONTRIBUTING.md`;
  `gh api graphql -f 'query=search(query:"repo:unocss/unocss is:issue is:open label:\"help wanted\"", type: ISSUE, first:100){issueCount nodes{... on Issue{updatedAt}}}'`
- **[I]** Best Vue/Vite-adjacent design surface (presets, tokens, inspector)
  after three.js; substantive lane is slower than the headline suggests.

### 6. vueuse/vueuse — slow and explicitly AI-wary

- **[F]** 9 merged in 30d; 7 community. Median 544.7h, 0% <24h, 14%
  <72h; bump-cleaned median 544.7h. 90-day widen: total 31, community 19,
  median 469.9h, 5% <24h, cleaned median 497.6h — slow, not a small-sample
  artifact. Last community merge 2026-11-10T11:55:29Z.
  `gh api graphql -f 'query=search(query:"repo:vueuse/vueuse is:pr is:merged merged:>=2026-08-24", type: ISSUE, first:100){issueCount nodes{... on PullRequest{createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** PR template checkbox: "Confirm that this PR is based on your own
  understanding and review of the project, not solely generated or
  summarized by AI tools"; note: "If this PR is deemed to be primarily
  generated by AI tools, it may be closed." `CONTRIBUTING.md` warns of being
  "inundated with an overwhelming number of feature requests and pull
  requests". 3 open `good first issue`, newest updated 2026-05-09 (stale).
  `gh api repos/vueuse/vueuse/contents/.github/PULL_REQUEST_TEMPLATE.md`;
  `gh api repos/vueuse/vueuse/contents/CONTRIBUTING.md`;
  `gh api graphql -f 'query=search(query:"repo:vueuse/vueuse is:issue is:open label:\"good first issue\"", type: ISSUE, first:100){issueCount nodes{... on Issue{updatedAt}}}'`
- **[I]** Reject: slow median plus an AI-generated-PR close policy conflicts
  with an AI-assisted campaign.

## Excluded families (measured, not ranked)

- **[F]** `pmndrs/react-three-fiber` — 0 merged PRs in 30d; 90d total 103,
  community 23, median 300.9h, 22% <24h; bump-cleaned n=22, median 412.1h.
  Last community merge 2026-10-14, last any 2026-10-21; `pushed_at`
  2026-10-21. 0 starter issues. NO DATA (30d) / stalled in 90d — the v10
  alpha transition is consuming the team. Verified with `gh api graphql -f
  'query=search(query:"repo:pmndrs/react-three-fiber is:pr is:merged
  merged:>=2026-08-24", type: ISSUE, first:100){issueCount nodes{... on
  PullRequest{createdAt mergedAt authorAssociation author{login} title}}}'`
- **[F]** `pmndrs/drei` — 0 merged PRs in 30d; 90d total 24, community 0 →
  NO DATA. Last any merge 2026-10-21. 1 `help wanted` (2026-09-01). Same
  GraphQL query with `repo:pmndrs/drei`.
- **[F]** `vue-macros/vue-macros` — 1 merged PR in 30d (n=1, 22.0h); 90d
  still 1. THIN / effectively inactive. Same GraphQL query with
  `repo:vue-macros/vue-macros`.
- **[F]** `antfu/eslint-config` — 3 merged in 30d (n=3, median 447.4h); 90d
  total 4, median 252.3h after dropping `antfubot`. Last merged 2026-10-23.
  THIN / slow. Same GraphQL query with `repo:antfu/eslint-config`.
- **[I]** The 3D-React family looks backed up by a v10 migration, not a
  healthy outside-contributor lane. That leaves three.js as the only live
  rendering target in this set.

## Top 3 recommendation

1. **[I]** `mrdoob/three.js` — 7.1h cleaned median on n=163, still 8.7h after
   removing both top authors and docs, 81% <24h, real WebGL/WebGPU rendering
   work, screenshot/example proof path, no CLA/AI ban, active on 2026-11-22.
   Best match for the campaign's fast-verifiable-loop + design-surface goal.
2. **[I]** `unocss/unocss` — 23.1h cleaned on n=30, Vue/Vite-native preset and
   inspector surface with a browser-visible result, 3 `help wanted` issues.
   Accept the moderate skew (67.8h on substantive PRs) as the price of a
   design surface.
3. **[I]** `vitest-dev/vitest` — 18.6h cleaned on n=28 and the best explicit
   AI-with-disclosure policy in the set, but blocked at entry: 1-PR cap,
   first-timer auto-close, and both `approved` issues already have open PRs.
   Recheck only when a new untaken `approved` issue appears.

Not recommended despite the head of the table: `vuejs/pinia` (3.0h is four
docs-link PRs by one account; substantive n=2 at 133.4h) and `vuejs/router`
(14.2h falls to 128.3h on non-docs, n=4). [I] from the skew cuts above.

## One pick, one fork

- Pick: `mrdoob/three.js` — the only target in this set with a robust
  sub-10h substantive median on a large sample and a genuine 3D rendering
  surface.
- Fork: `unocss/unocss` — Vue/Vite-native design/token work if three.js ramp
  cost or issue availability turns out to be the blocker.
- Do not start: vitest until an untaken `approved` issue exists, vueuse, or
  either pmndrs repo.
