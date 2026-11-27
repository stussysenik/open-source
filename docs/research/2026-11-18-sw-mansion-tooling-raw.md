# software-mansion TS/tooling repos — raw contribution evidence (2026-11-18)

Read-only research via `gh api` (authenticated as `stussysenik`). No clone, fork, commit, push, or comment.
All claims source-linked. Snapshot date: 2026-11-18 UTC. `author_association` and the 58-login org member list
(https://api.github.com/orgs/software-mansion/members?filter=all) are the two community classifiers.

## Method and caveats

- Community PR = `merged_at != null`, author not a bot (`[bot]` suffix / dependabot / github-actions),
  not in the 58-login org member list, AND `author_association ∈ {CONTRIBUTOR, FIRST_TIME_CONTRIBUTOR, NONE}`.
  `MEMBER`/`OWNER`/`COLLABORATOR` authors are excluded as org-side.
- Merge method inferred from `git/commits/{merge_commit_sha}`: 2 parents = merge commit; 1 parent with message
  `title (#N)` = squash (all observed cases were squash).
- `merged_by` comes from `GET /repos/.../pulls/{n}` (the list endpoint omits it).
- Reviewer classification: `GET /repos/.../pulls/{n}/reviews`; `*_reviewers` are distinct logins, not review count.
- Open PR references to an issue: issue number `#N` or `/issues/N` in any **open** PR title/body.
  This is a string match; a PR that fixes an issue without referencing it would be missed (marked as unknown).
- Search-API (code search) quota was exhausted mid-research; AI-rule findings rely on files fetched by path,
  not on an exhaustive org-wide code search. Explicitly marked UNKNOWN below.
- `open_issues_count` from the repo object includes PRs; `open issues` below excludes them.

## Org-wide AI-assisted-contribution policy (special request)

Source: https://github.com/software-mansion/agentic-engineering

README.md (https://github.com/software-mansion/agentic-engineering/blob/main/README.md):

> ## 🤝 Contributing
> We welcome contributions! Please feel free to submit a Pull Request.

`src/content/docs/getting-started/first-steps-in-mature-projects.mdx`,
section **Agent use must be negotiated**
(https://github.com/software-mansion/agentic-engineering/blob/main/src/content/docs/getting-started/first-steps-in-mature-projects.mdx):

> In mature teams, maintainers may not accept higher agent autonomy, and that's reasonable.
>
> First and foremost, always check whether legal or ethical constraints prevent agent use in a particular project:
>
> In external collaboration, though, behave as a human owner. Do not spam reviewers with slop.
> Consider writing PR descriptions yourself. This also helps ensure you understand the code you are about to ship.
>
> :::note[Remember]
> In the end, you are the one who takes ownership of shipped code.
> :::

Same file, earlier rule:

> Keep diffs surgical and avoid unrelated refactors.

`src/content/docs/becoming-productive/legal-compliance.mdx`
(https://github.com/software-mansion/agentic-engineering/blob/main/src/content/docs/becoming-productive/legal-compliance.mdx):

> Agent-generated code does not shift legal or professional responsibility away from the engineer or organization that ships it.
> That is why human review, provenance checks, and enterprise-specific compliance validation remain essential even when the implementation work is heavily automated.

> Always ask your manager about your specific project's AI policy before enabling an agent in that workspace.

Guide file list inspected (102 blobs on `main`): `AGENTS.md`, `CLAUDE.md` (identical), `README.md`,
`.github/prompts/changelog.md`, `.agents/skills/humanizer/SKILL.md`, and 26 MDX pages under `src/content/docs/`.
The `slop` + `negotiated` wording appears **only** in `first-steps-in-mature-projects.mdx` (GitHub code search,
queries `slop repo:...` and `negotiated repo:...`, both 1 result). No separate CLA/AI-contribution policy file
was found in `agentic-engineering`; its `.github/` contains only `prompts/` and `workflows/`.

UNKNOWN: an org-wide *binding* contributor rule (as opposed to guidance in the public book) was not found.
No repo among the 11 has an AI/LLM restriction in its CONTRIBUTING.md, PR template, or AGENTS.md files fetched
(`byegl/AGENTS.md`, `runntime/AGENTS.md`, `agentic-engineering/AGENTS.md` + `CLAUDE.md` read in full).

---

## radon-ide

Repo: https://github.com/software-mansion/radon-ide

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **YES** (https://github.com/software-mansion/radon-ide/blob/main/.github/pull_request_template.md)
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['close-stale.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 15)
- Workflows: `close-stale.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-10-23T17:50:28Z**
- Merged PRs among the 100 most recently updated closed PRs: **53**; classified community: **20**
- Median open→merge, community top-15: **1.4 h** (n=15)
- Merged by (community top-15): {'halskiszymon': 1, 'kacperkapusciak': 10, 'mateuszaliyev': 2, 'pFornagiel': 2}
- Merge method (community top-15): {'squash/rebase': 15}
- Community author frequency (merged, last 100): {'kacperkapusciak': 12, 'p-malecki': 3, 'franciszekjob': 2, 'pFornagiel': 2, 'halskiszymon': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#1955](https://github.com/software-mansion/radon-ide/pull/1955) | halskiszymon | 0.7 h | halskiszymon | squash/rebase | kacperkapusciak | copilot-pull-request-reviewer[bot] | +164/−2 | 2 | add json-ld and llms.txt for the docs site |
| [#1939](https://github.com/software-mansion/radon-ide/pull/1939) | p-malecki | 135.0 h | mateuszaliyev | squash/rebase | mateuszaliyev | — | +624/−6 | 8 | docs: add dynamic topbar banner |
| [#1935](https://github.com/software-mansion/radon-ide/pull/1935) | p-malecki | 96.3 h | mateuszaliyev | squash/rebase | filip131311, mateuszaliyev | — | +3/−0 | 1 | docs: add dynamic banner serving to readme |
| [#1908](https://github.com/software-mansion/radon-ide/pull/1908) | pFornagiel | 360.1 h | pFornagiel | squash/rebase | kacperkapusciak | — | +19/−13 | 3 | feat: doc updates for 1.16 |
| [#1905](https://github.com/software-mansion/radon-ide/pull/1905) | p-malecki | 0.3 h | kacperkapusciak | squash/rebase | kacperkapusciak | — | +20/−2327 | 20 | docs: migrate legal docs to swmansion.com  |
| [#1904](https://github.com/software-mansion/radon-ide/pull/1904) | kacperkapusciak | 0.0 h | kacperkapusciak | squash/rebase | jwajgelt, latekvo | — | +3/−110 | 5 | chore: remove PostHog integration |
| [#1900](https://github.com/software-mansion/radon-ide/pull/1900) | kacperkapusciak | 2.8 h | kacperkapusciak | squash/rebase | filip131311, jwajgelt | — | +20/−26 | 4 | docs: remove Windows & Linux support |
| [#1898](https://github.com/software-mansion/radon-ide/pull/1898) | pFornagiel | 68.2 h | pFornagiel | squash/rebase | kacperkapusciak | — | +133/−6 | 3 | docs: add docs sidemenu toggle on small screen widths |
| [#1901](https://github.com/software-mansion/radon-ide/pull/1901) | kacperkapusciak | 0.1 h | kacperkapusciak | squash/rebase | filip131311 | — | +38/−36 | 16 | docs: reformat |
| [#1897](https://github.com/software-mansion/radon-ide/pull/1897) | kacperkapusciak | 68.9 h | kacperkapusciak | squash/rebase | filip131311 | — | +6/−2 | 3 | chore: early access to new features |
| [#1895](https://github.com/software-mansion/radon-ide/pull/1895) | kacperkapusciak | 0.6 h | kacperkapusciak | squash/rebase | filip131311 | — | +5/−7 | 4 | chore: update pricing page |
| [#1894](https://github.com/software-mansion/radon-ide/pull/1894) | kacperkapusciak | 0.7 h | kacperkapusciak | squash/rebase | filip131311 | — | +1/−1 | 1 | chore: update Radon Demo video on landing |
| [#1887](https://github.com/software-mansion/radon-ide/pull/1887) | kacperkapusciak | 0.1 h | kacperkapusciak | squash/rebase | filip131311, p-malecki | — | +1/−38 | 3 | chore: update Google Tag Manager |
| [#1885](https://github.com/software-mansion/radon-ide/pull/1885) | kacperkapusciak | 1.4 h | kacperkapusciak | squash/rebase | jwajgelt, kacperkapusciak | — | +92/−47 | 5 | docs: make the Trusted by on Hero dynamically fetch data |
| [#1882](https://github.com/software-mansion/radon-ide/pull/1882) | kacperkapusciak | 1.6 h | kacperkapusciak | squash/rebase | jwajgelt | — | +17/−47 | 1 | chore: update dependabot deps |

### Open-issue health

- Open issues (excluding PRs): **131**; open PRs: **7**
- `good first issue` / `help wanted` open issues: **6** → [1021, 948, 820, 812, 782, 670]
- Top issue labels: {'bug': 86, 'enhancement': 30, 'windows': 10, 'good first issue': 6, 'close when stale': 2, 'documentation': 1, 'Linux': 1}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-10-23. ACTIVE (<90d).

---

## runntime

Repo: https://github.com/software-mansion/runntime

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **YES** (https://github.com/software-mansion/runntime/blob/main/.github/pull_request_template.md)
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['ci.yml', 'docs-build-check.yml', 'npm-publish.yml', 'publish_docs.yml', 'python-tools.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 15)
- Workflows: `ci.yml, docs-build-check.yml, npm-publish.yml, publish_docs.yml, python-tools.yml`
- Agent/LLM-facing or guidance files at root: `AGENTS.md` (https://github.com/software-mansion/runntime/blob/main/AGENTS.md)
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-18T11:47:58Z**
- Merged PRs among the 100 most recently updated closed PRs: **83**; classified community: **4**
- Median open→merge, community top-15: **71.5 h** (n=4)
- Merged by (community top-15): {'chmjkb': 4}
- Merge method (community top-15): {'squash/rebase': 4}
- Community author frequency (merged, last 100): {'iwoplaza': 4}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#84](https://github.com/software-mansion/runntime/pull/84) | iwoplaza | 301.1 h | chmjkb | squash/rebase | chmjkb | — | +2350/−15 | 29 | feat(zoo): encode* APIs for classification, detection, pose and segmentation w |
| [#59](https://github.com/software-mansion/runntime/pull/59) | iwoplaza | 92.6 h | chmjkb | squash/rebase | chmjkb | — | +954/−8 | 13 | feat(zoo): add encodeEstimateDepth for GPU in, GPU out depth estimation |
| [#56](https://github.com/software-mansion/runntime/pull/56) | iwoplaza | 50.2 h | chmjkb | squash/rebase | chmjkb | — | +82/−13 | 3 | perf(zoo): fold DepthART layer_scale into fc2 and run head 3×3 convs on Winogr |
| [#55](https://github.com/software-mansion/runntime/pull/55) | iwoplaza | 50.5 h | chmjkb | squash/rebase | chmjkb | — | +1028/−81 | 8 | perf(core): faster hwc4 convs and move kernels, opt-in Winograd 3×3 conv |

### Open-issue health

- Open issues (excluding PRs): **15**; open PRs: **13**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {'zoo': 6, 'core': 6, 'enhancement': 5, 'bug': 3, 'performance': 3, 'tests': 3, 'kernels': 2, 'high priority': 1, 'documentation': 1}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-18. ACTIVE (<90d).
- Only 4 community PRs in the 100 most recently updated closed PRs — near maintainer-only.

---

## tsover

Repo: https://github.com/software-mansion/tsover

### Contribution gates

- CONTRIBUTING.md: **YES** (https://github.com/software-mansion/tsover/blob/main/CONTRIBUTING.md)
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['checks.yml', 'pages.yml', 'pkg-pr.yml', 'publish.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 9)
- Workflows: `checks.yml, pages.yml, pkg-pr.yml, publish.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-06-19T13:41:19Z**
- Merged PRs among the 100 most recently updated closed PRs: **14**; classified community: **1**
- Median open→merge, community top-15: **165.6 h** (n=1)
- Merged by (community top-15): {'iwoplaza': 1}
- Merge method (community top-15): {'squash/rebase': 1}
- Community author frequency (merged, last 100): {'p-malecki': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#20](https://github.com/software-mansion/tsover/pull/20) | p-malecki | 165.6 h | iwoplaza | squash/rebase | iwoplaza | — | +3/−0 | 1 | docs: add dynamic banner serving to readme |

### Open-issue health

- Open issues (excluding PRs): **4**; open PRs: **5**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-06-19. DORMANT (>90d without a merge)
- Only 1 community PRs in the 100 most recently updated closed PRs — near maintainer-only.

---

## byegl

Repo: https://github.com/software-mansion/byegl

### Contribution gates

- CONTRIBUTING.md: **YES** (https://github.com/software-mansion/byegl/blob/main/CONTRIBUTING.md)
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['ci.yml', 'deploy-docs.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 9)
- Workflows: `ci.yml, deploy-docs.yml`
- Agent/LLM-facing or guidance files at root: `AGENTS.md` (https://github.com/software-mansion/byegl/blob/main/AGENTS.md)
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-03-10T14:31:41Z**
- Merged PRs among the 100 most recently updated closed PRs: **36**; classified community: **1**
- Median open→merge, community top-15: **15.8 h** (n=1)
- Merged by (community top-15): {'iwoplaza': 1}
- Merge method (community top-15): {'squash/rebase': 1}
- Community author frequency (merged, last 100): {'Bahdmanbabzo': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#12](https://github.com/software-mansion/byegl/pull/12) | Bahdmanbabzo | 15.8 h | iwoplaza | squash/rebase | Bahdmanbabzo, iwoplaza | — | +10/−9 | 1 | Pack vertex attributes into input struct for vertex entry. |

### Open-issue health

- Open issues (excluding PRs): **6**; open PRs: **2**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-03-10. DORMANT (>90d without a merge)
- Only 1 community PRs in the 100 most recently updated closed PRs — near maintainer-only.

---

## enriched-markdown

Repo: https://github.com/software-mansion/enriched-markdown

### Contribution gates

- CONTRIBUTING.md: **YES** (https://github.com/software-mansion/enriched-markdown/blob/main/CONTRIBUTING.md)
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['android-benchmarks.yml', 'argent-cloud.yml', 'ci.yml', 'docs-build.yml', 'docs-publish.yml', 'ios-benchmarks.yml', 'publish-android-maven.yml', 'publish-release.yml', 'sync-release-ios-package.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 33)
- Workflows: `android-benchmarks.yml, argent-cloud.yml, ci.yml, docs-build.yml, docs-publish.yml, ios-benchmarks.yml, publish-android-maven.yml, publish-release.yml, sync-release-ios-package.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-17T16:47:08Z**
- Merged PRs among the 100 most recently updated closed PRs: **82**; classified community: **16**
- Median open→merge, community top-15: **60.9 h** (n=15)
- Merged by (community top-15): {'hryhoriiK97': 9, 'jnowakow': 6}
- Merge method (community top-15): {'squash/rebase': 15}
- Community author frequency (merged, last 100): {'juliusmarminge': 6, 'dev265545': 2, 'mvanhorn': 1, 'Cookizza': 1, 'ryuhzk': 1, 'adelbeke': 1, 'thisislvca': 1, 'maxlapides': 1, 'forzys': 1, 'haithamassoli44': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#1143](https://github.com/software-mansion/enriched-markdown/pull/1143) | juliusmarminge | 208.9 h | hryhoriiK97 | squash/rebase | — | — | +110/−17 | 2 | fix(ios): Copy as Markdown no longer splits bold after the first character |
| [#1138](https://github.com/software-mansion/enriched-markdown/pull/1138) | juliusmarminge | 16.7 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +241/−15 | 5 | perf(ios): bound the measurement cache and coalesce pending renders |
| [#1075](https://github.com/software-mansion/enriched-markdown/pull/1075) | Cookizza | 357.9 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +20/−1 | 8 | fix(ios): draw the rounded corners of table borders |
| [#1136](https://github.com/software-mansion/enriched-markdown/pull/1136) | forzys | 38.3 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +2/−0 | 1 | fix(ios): hide placeholder while IME is composing |
| [#1090](https://github.com/software-mansion/enriched-markdown/pull/1090) | mvanhorn | 193.2 h | jnowakow | squash/rebase | eszlamczyk, jnowakow | — | +295/−74 | 34 | fix: allow explicit CommonMark strikethrough parsing |
| [#1088](https://github.com/software-mansion/enriched-markdown/pull/1088) | juliusmarminge | 162.6 h | hryhoriiK97 | squash/rebase | — | — | +391/−20 | 22 | feat: report the document's links through onLinksChange |
| [#1031](https://github.com/software-mansion/enriched-markdown/pull/1031) | thisislvca | 311.1 h | jnowakow | squash/rebase | jnowakow | — | +465/−6 | 26 | feat: add onTextPress to EnrichedMarkdownText |
| [#1063](https://github.com/software-mansion/enriched-markdown/pull/1063) | ryuhzk | 148.2 h | jnowakow | squash/rebase | jnowakow | — | +137/−1 | 2 | fix(android): ignore late render and image work after the view is dropped |
| [#1099](https://github.com/software-mansion/enriched-markdown/pull/1099) | dev265545 | 32.9 h | jnowakow | squash/rebase | jnowakow, maksg | — | +194/−2 | 6 | fix(ios): build the segmented view's rotors from its leaf elements |
| [#1008](https://github.com/software-mansion/enriched-markdown/pull/1008) | maxlapides | 300.3 h | jnowakow | squash/rebase | eszlamczyk | — | +53/−16 | 3 | fix(android): re-render when streamingAnimation changes |
| [#1095](https://github.com/software-mansion/enriched-markdown/pull/1095) | adelbeke | 17.8 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +24/−9 | 8 | fix(macos): restore the macOS build |
| [#1101](https://github.com/software-mansion/enriched-markdown/pull/1101) | dev265545 | 6.4 h | jnowakow | squash/rebase | jnowakow | — | +1/−1 | 1 | fix(android): keep MathContainerView under its real package for R8 |
| [#1089](https://github.com/software-mansion/enriched-markdown/pull/1089) | juliusmarminge | 60.9 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +152/−7 | 6 | fix(android): center inline images on the cap height like iOS |
| [#1087](https://github.com/software-mansion/enriched-markdown/pull/1087) | juliusmarminge | 42.1 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +1/−1 | 1 | fix(android): include the slot's generated shadow node by its codegen path |
| [#1086](https://github.com/software-mansion/enriched-markdown/pull/1086) | juliusmarminge | 41.8 h | hryhoriiK97 | squash/rebase | hryhoriiK97 | — | +1/−1 | 1 | fix(ios): build without video support again |

### Open-issue health

- Open issues (excluding PRs): **68**; open PRs: **54**
- `good first issue` / `help wanted` open issues: **3** → [1084, 1081, 52]
- Top issue labels: {'library: react-native': 55, 'enhancement': 39, 'priority: low': 33, 'bug': 16, 'domain: text': 14, 'priority: medium': 13, 'domain: input': 11, 'platform: ios': 9, 'domain: styling': 9, 'platform: web': 7, 'platform: android': 6, 'domain: code': 4}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-17. ACTIVE (<90d).

---

## react-native-enriched-html

Repo: https://github.com/software-mansion/react-native-enriched-html

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['ci.yml', 'docs-build.yml', 'docs-publish.yml', 'e2e-argent.yml', 'publish.yml', 'test-cpp.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 11)
- Workflows: `ci.yml, docs-build.yml, docs-publish.yml, e2e-argent.yml, publish.yml, test-cpp.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-12T17:15:31Z**
- Merged PRs among the 100 most recently updated closed PRs: **91**; classified community: **6**
- Median open→merge, community top-15: **81.6 h** (n=6)
- Merged by (community top-15): {'exploIF': 3, 'hejsztynx': 2, 'szydlovsky': 1}
- Merge method (community top-15): {'squash/rebase': 6}
- Community author frequency (merged, last 100): {'ystolzenburg': 1, 'RaphaelFakhri': 1, 'Junveloper': 1, 'gabrieldonadel': 1, 'fendent': 1, 'henrikra': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#851](https://github.com/software-mansion/react-native-enriched-html/pull/851) | ystolzenburg | 21.9 h | szydlovsky | squash/rebase | exploIF, szydlovsky | copilot-pull-request-reviewer[bot] | +6/−6 | 2 | chore(web): bump DOMPurify to 3.4.17 |
| [#830](https://github.com/software-mansion/react-native-enriched-html/pull/830) | RaphaelFakhri | 97.6 h | exploIF | squash/rebase | exploIF | copilot-pull-request-reviewer[bot] | +24/−2 | 4 | fix: normalizer adding empty list items for whitespace around blocks |
| [#840](https://github.com/software-mansion/react-native-enriched-html/pull/840) | Junveloper | 45.7 h | exploIF | squash/rebase | exploIF | copilot-pull-request-reviewer[bot] | +5/−0 | 2 | fix(android): keep span constructors that are looked up by reflection |
| [#820](https://github.com/software-mansion/react-native-enriched-html/pull/820) | henrikra | 114.2 h | hejsztynx | squash/rebase | hejsztynx, szydlovsky | copilot-pull-request-reviewer[bot] | +31/−1 | 3 | fix(ios): keep checkbox states after inline images |
| [#519](https://github.com/software-mansion/react-native-enriched-html/pull/519) | fendent | 4039.6 h | hejsztynx | squash/rebase | exploIF, hejsztynx, szydlovsky | copilot-pull-request-reviewer[bot] | +73/−0 | 7 | feat: add autoCorrect and spellCheck props |
| [#787](https://github.com/software-mansion/react-native-enriched-html/pull/787) | gabrieldonadel | 65.6 h | exploIF | squash/rebase | exploIF | copilot-pull-request-reviewer[bot] | +7/−1 | 1 | fix(android): skip explicit Kotlin plugin when AGP registers the kotlin extens |

### Open-issue health

- Open issues (excluding PRs): **34**; open PRs: **33**
- `good first issue` / `help wanted` open issues: **1** → [255]
- Top issue labels: {'enhancement': 22, 'bug': 8, 'Maintainer issue': 2, 'good first issue': 1}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-12. ACTIVE (<90d).

---

## simcam.app

Repo: https://github.com/software-mansion/simcam.app

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in [])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 9)
- Workflows: `(none)`
- Agent/LLM-facing or guidance files at root: `llms.txt, CI.md` (https://github.com/software-mansion/simcam.app/blob/main/llms.txt)
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-07-14T09:21:13Z**
- Merged PRs among the 100 most recently updated closed PRs: **3**; classified community: **0**
- Median open→merge, community top-15: **None h** (n=0)
- Merged by (community top-15): {}
- Merge method (community top-15): {}
- Community author frequency (merged, last 100): {}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|

### Open-issue health

- Open issues (excluding PRs): **2**; open PRs: **0**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-07-14. DORMANT (>90d without a merge)
- ZERO community PRs in the 100 most recently updated closed PRs.

---

## rnrepo

Repo: https://github.com/software-mansion/rnrepo

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **YES** (https://github.com/software-mansion/rnrepo/blob/main/.github/pull_request_template.md)
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['build-example-expo-app.yml', 'build-example-rn-app.yml', 'build-library-android.yml', 'build-library-ios.yml', 'check-build-consistency.yml', 'check-failed-builds.yml', 'daily-react-native-version-check.yml', 'deploy-website.yml', 'lint-and-validate.yml', 'publish-build-tools.yml', 'publish-expo-config-plugin.yml', 'publish-library-android.yml', 'publish-library-ios.yml', 'run-scheduler.yml', 'scripts'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: NONE (labels defined: 5)
- Workflows: `build-example-expo-app.yml, build-example-rn-app.yml, build-library-android.yml, build-library-ios.yml, check-build-consistency.yml, check-failed-builds.yml, daily-react-native-version-check.yml, deploy-website.yml, lint-and-validate.yml, publish-build-tools.yml, publish-expo-config-plugin.yml, publish-library-android.yml, publish-library-ios.yml, run-scheduler.yml, scripts`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-10-16T13:52:24Z**
- Merged PRs among the 100 most recently updated closed PRs: **88**; classified community: **10**
- Median open→merge, community top-15: **17.7 h** (n=10)
- Merged by (community top-15): {'radoslawrolka': 10}
- Merge method (community top-15): {'squash/rebase': 10}
- Community author frequency (merged, last 100): {'konrad-armatys': 3, 'p-malecki': 2, 'popsiclelmlm': 1, 'pawicao': 1, 'halskiszymon': 1, 'gadcam': 1, 'lxr-mwhite': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#445](https://github.com/software-mansion/rnrepo/pull/445) | p-malecki | 23.0 h | radoslawrolka | squash/rebase | radoslawrolka | — | +2235/−1262 | 42 | feat: migrate website to @swmansion/ui-components and Panda CSS |
| [#441](https://github.com/software-mansion/rnrepo/pull/441) | halskiszymon | 0.8 h | radoslawrolka | squash/rebase | radoslawrolka | copilot-pull-request-reviewer[bot] | +105/−2 | 5 | add robots.txt, sitemap, llms.txt and structured data |
| [#383](https://github.com/software-mansion/rnrepo/pull/383) | lxr-mwhite | 231.4 h | radoslawrolka | squash/rebase | WoLewicki, radoslawrolka | copilot-pull-request-reviewer[bot] | +256/−11 | 5 | feat: add allowList support for iOS and Android |
| [#385](https://github.com/software-mansion/rnrepo/pull/385) | pawicao | 1.6 h | radoslawrolka | squash/rebase | radoslawrolka | — | +87/−1 | 3 | Fix RNRepo prebuild substitution prefix matching |
| [#373](https://github.com/software-mansion/rnrepo/pull/373) | konrad-armatys | 17.6 h | radoslawrolka | squash/rebase | radoslawrolka | — | +37/−6 | 2 | fix(ios): mint RNREPO build-phase UUIDs without colliding with CocoaPods objec |
| [#372](https://github.com/software-mansion/rnrepo/pull/372) | gadcam | 17.8 h | radoslawrolka | squash/rebase | radoslawrolka | — | +6/−1 | 2 | Fix intermittent "collector is null" NPE in debug builds (sequential C++ depen |
| [#352](https://github.com/software-mansion/rnrepo/pull/352) | popsiclelmlm | 270.5 h | radoslawrolka | squash/rebase | radoslawrolka | copilot-pull-request-reviewer[bot] | +30/−1 | 2 | fix: resolve worklets framework module map |
| [#353](https://github.com/software-mansion/rnrepo/pull/353) | p-malecki | 90.9 h | radoslawrolka | squash/rebase | radoslawrolka | — | +4/−0 | 1 | Add readme banners |
| [#345](https://github.com/software-mansion/rnrepo/pull/345) | konrad-armatys | 3.7 h | radoslawrolka | squash/rebase | radoslawrolka | copilot-pull-request-reviewer[bot] | +16/−2 | 2 | Support react-native-tvos on iOS |
| [#346](https://github.com/software-mansion/rnrepo/pull/346) | konrad-armatys | 3.3 h | radoslawrolka | squash/rebase | radoslawrolka | copilot-pull-request-reviewer[bot] | +28/−1 | 2 | Support global rnrepo.config.json on iOS |

### Open-issue health

- Open issues (excluding PRs): **6**; open PRs: **4**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {'bug': 3}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-10-16. ACTIVE (<90d).

---

## agentic-engineering

Repo: https://github.com/software-mansion/agentic-engineering

### Contribution gates

- CONTRIBUTING.md: **NO** 
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['ci.yml', 'daily-changelog.yml', 'deploy.yml', 'monthly-link-check.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 10)
- Workflows: `ci.yml, daily-changelog.yml, deploy.yml, monthly-link-check.yml`
- Agent/LLM-facing or guidance files at root: `AGENTS.md, CLAUDE.md` (https://github.com/software-mansion/agentic-engineering/blob/main/AGENTS.md)
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-06T15:05:13Z**
- Merged PRs among the 100 most recently updated closed PRs: **39**; classified community: **22**
- Median open→merge, community top-15: **110.5 h** (n=15)
- Merged by (community top-15): {'mkaput': 15}
- Merge method (community top-15): {'squash/rebase': 15}
- Community author frequency (merged, last 100): {'GrzywN': 10, 'p3t3rzb': 3, 'jnowakow': 2, 'sebryu': 2, 'RaphaelFakhri': 1, 'dpinones': 1, 'pawicao': 1, 'kasperski95': 1, 'lys1k': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#46](https://github.com/software-mansion/agentic-engineering/pull/46) | RaphaelFakhri | 27.8 h | mkaput | squash/rebase | — | — | +2/−1 | 2 | Fix broken Chief of Staff link in prompting techniques |
| [#41](https://github.com/software-mansion/agentic-engineering/pull/41) | kasperski95 | 51.2 h | mkaput | squash/rebase | kasperski95, mkaput | — | +550/−0 | 8 | add spec driven development page |
| [#39](https://github.com/software-mansion/agentic-engineering/pull/39) | jnowakow | 4.0 h | mkaput | squash/rebase | mkaput | — | +3/−1 | 2 | Reference claude section |
| [#35](https://github.com/software-mansion/agentic-engineering/pull/35) | dpinones | 110.5 h | mkaput | squash/rebase | mkaput | — | +75/−17 | 3 | Fix broken tables in documentation pages |
| [#23](https://github.com/software-mansion/agentic-engineering/pull/23) | GrzywN | 1079.1 h | mkaput | squash/rebase | GrzywN, mkaput | — | +150/−3 | 6 | Add section on vulnerability research |
| [#20](https://github.com/software-mansion/agentic-engineering/pull/20) | p3t3rzb | 552.1 h | mkaput | squash/rebase | mkaput | — | +103/−0 | 4 | Add a page on beyond coding |
| [#24](https://github.com/software-mansion/agentic-engineering/pull/24) | jnowakow | 171.7 h | mkaput | squash/rebase | jnowakow, mkaput | chatgpt-codex-connector[bot] | +102/−0 | 3 | Add a page on evals |
| [#26](https://github.com/software-mansion/agentic-engineering/pull/26) | GrzywN | 143.8 h | mkaput | squash/rebase | GrzywN, mkaput | chatgpt-codex-connector[bot], copilot-pull-request-reviewer[bot] | +433/−0 | 10 | Add CHANGELOG Slack workflow |
| [#25](https://github.com/software-mansion/agentic-engineering/pull/25) | pawicao | 21.0 h | mkaput | squash/rebase | mkaput, pawicao | — | +2/−0 | 2 | Add argent to the "Automating mobile app QA" section |
| [#22](https://github.com/software-mansion/agentic-engineering/pull/22) | GrzywN | 20.6 h | mkaput | squash/rebase | GrzywN, mkaput | chatgpt-codex-connector[bot], copilot-pull-request-reviewer[bot] | +124/−81 | 1 | Use GET /claps/batch endpoint for batch fetches |
| [#19](https://github.com/software-mansion/agentic-engineering/pull/19) | lys1k | 116.9 h | mkaput | squash/rebase | mkaput | — | +64/−58 | 1 | Restructure AGENTS.md documentation and add Claude integration section.      |
| [#9](https://github.com/software-mansion/agentic-engineering/pull/9) | p3t3rzb | 499.5 h | mkaput | squash/rebase | mkaput, p3t3rzb | — | +144/−0 | 3 | Add a page on high level harnesses |
| [#13](https://github.com/software-mansion/agentic-engineering/pull/13) | GrzywN | 193.4 h | mkaput | squash/rebase | GrzywN, mkaput | chatgpt-codex-connector[bot] | +365/−0 | 4 | Add per-section clap button |
| [#18](https://github.com/software-mansion/agentic-engineering/pull/18) | GrzywN | 3.6 h | mkaput | squash/rebase | mkaput | — | +122/−91 | 4 | Add responsive feedback banner on pagination for smaller screens |
| [#14](https://github.com/software-mansion/agentic-engineering/pull/14) | GrzywN | 21.0 h | mkaput | squash/rebase | mkaput | — | +48/−0 | 3 | Add a page on autoresearch |

### Open-issue health

- Open issues (excluding PRs): **1**; open PRs: **0**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-06. ACTIVE (<90d).

---

## react-native-screens-docs

Repo: https://github.com/software-mansion/react-native-screens-docs

### Contribution gates

- CONTRIBUTING.md: **YES** (https://github.com/software-mansion/react-native-screens-docs/blob/main/CONTRIBUTING.md)
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['docs-build.yml', 'docs-publish.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 9)
- Workflows: `docs-build.yml, docs-publish.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-16T09:18:18Z**
- Merged PRs among the 100 most recently updated closed PRs: **34**; classified community: **33**
- Median open→merge, community top-15: **238.2 h** (n=15)
- Merged by (community top-15): {'Loloekk': 15}
- Merge method (community top-15): {'squash/rebase': 15}
- Community author frequency (merged, last 100): {'Loloekk': 25, 'kmichalikk': 4, 'm-bert': 2, 'p-malecki': 1, 'Sullyvahnn-v2': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#39](https://github.com/software-mansion/react-native-screens-docs/pull/39) | Loloekk | 238.2 h | Loloekk | squash/rebase | kligarski | — | +93/−12 | 7 | chore(docs): document Split.Column and Split.Inspector in separate sections |
| [#33](https://github.com/software-mansion/react-native-screens-docs/pull/33) | Loloekk | 311.4 h | Loloekk | squash/rebase | Loloekk, kligarski | — | +46/−10 | 3 | chore(docs): heading scale, hash-link spacing and source-link styling… |
| [#32](https://github.com/software-mansion/react-native-screens-docs/pull/32) | Loloekk | 309.2 h | Loloekk | squash/rebase | Loloekk, kligarski | — | +1557/−1234 | 161 | chore(docs): fail gen:api on doc comments that break RFC-1947 and on duplicate |
| [#29](https://github.com/software-mansion/react-native-screens-docs/pull/29) | Loloekk | 317.3 h | Loloekk | squash/rebase | kligarski | — | +187/−17 | 3 | chore(docs): resolve {@link} targets across families and fail on unresolved li |
| [#27](https://github.com/software-mansion/react-native-screens-docs/pull/27) | Loloekk | 316.8 h | Loloekk | squash/rebase | Loloekk, kligarski | — | +156/−40 | 11 | chore(docs): restore React Native's public type names in the API reference |
| [#31](https://github.com/software-mansion/react-native-screens-docs/pull/31) | Loloekk | 289.8 h | Loloekk | squash/rebase | Loloekk, kligarski | copilot-pull-request-reviewer[bot] | +1016/−959 | 132 | chore(docs): source links and struck-through deprecated entries on API referen |
| [#30](https://github.com/software-mansion/react-native-screens-docs/pull/30) | Loloekk | 314.8 h | Loloekk | squash/rebase | kligarski | — | +336/−506 | 128 | chore(docs): API reference heading levels and a Types heading |
| [#28](https://github.com/software-mansion/react-native-screens-docs/pull/28) | Loloekk | 312.9 h | Loloekk | squash/rebase | Loloekk, kligarski | — | +1504/−1373 | 135 | chore(docs): platform chips with version ranges on API reference head… |
| [#38](https://github.com/software-mansion/react-native-screens-docs/pull/38) | Loloekk | 19.1 h | Loloekk | squash/rebase | — | — | +2239/−2520 | 141 | chore(docs): declarations as code blocks with a Type line |
| [#37](https://github.com/software-mansion/react-native-screens-docs/pull/37) | Loloekk | 18.8 h | Loloekk | squash/rebase | — | — | +226/−175 | 17 | chore(docs): label signature sections and list parameters |
| [#36](https://github.com/software-mansion/react-native-screens-docs/pull/36) | Loloekk | 18.7 h | Loloekk | squash/rebase | — | — | +840/−2444 | 124 | chore(docs): render doc tags as lines and callouts as admonitions |
| [#26](https://github.com/software-mansion/react-native-screens-docs/pull/26) | Loloekk | 122.8 h | Loloekk | squash/rebase | kligarski | — | +2239/−2520 | 141 | chore(docs): declarations as code blocks with a Type line |
| [#25](https://github.com/software-mansion/react-native-screens-docs/pull/25) | Loloekk | 169.1 h | Loloekk | squash/rebase | kligarski | — | +226/−175 | 17 | chore(docs): label signature sections and list parameters |
| [#24](https://github.com/software-mansion/react-native-screens-docs/pull/24) | Loloekk | 170.7 h | Loloekk | squash/rebase | kligarski | — | +840/−2444 | 124 | chore(docs): render doc tags as lines and callouts as admonitions |
| [#23](https://github.com/software-mansion/react-native-screens-docs/pull/23) | Loloekk | 171.8 h | Loloekk | squash/rebase | Loloekk, kligarski | — | +1195/−3211 | 124 | chore(docs): parse the versioned @platform tag and check every one |

### Open-issue health

- Open issues (excluding PRs): **0**; open PRs: **3**
- `good first issue` / `help wanted` open issues: **0** → []
- Top issue labels: {}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-16. ACTIVE (<90d).

---

## react-native-svg

Repo: https://github.com/software-mansion/react-native-svg

### Contribution gates

- CONTRIBUTING.md: **YES** (https://github.com/software-mansion/react-native-svg/blob/main/CONTRIBUTING.md)
- PR template: **NO** 
- CLA bot config in `.github/`: **NO** (`.github/` entries checked by API; no CLA workflow in ['android-build-test.yml', 'check-archs-consistency.yml', 'close-when-stale.yml', 'e2e-android.yml', 'e2e-ios.yml', 'ios-build-test.yml', 'js-build-test.yml', 'macos-build-test.yml', 'needs-more-info.yml', 'needs-repro.yml', 'publish.yml', 'windows-build-test.yml'])
- CLA bot comment on a sampled recent community PR: **not observed** (checked PR comments; only `vercel[bot]` deploy-authorization notice on radon-ide#1955)
- Starter labels: ['good first issue', 'help wanted'] (labels defined: 26)
- Workflows: `android-build-test.yml, check-archs-consistency.yml, close-when-stale.yml, e2e-android.yml, e2e-ios.yml, ios-build-test.yml, js-build-test.yml, macos-build-test.yml, needs-more-info.yml, needs-repro.yml, publish.yml, windows-build-test.yml`
- AI/LLM contribution restriction in fetched gate files: **not found**. UNKNOWN for un-fetched files (code-search quota exhausted).

### PR evidence

- Last merged PR (any author): **2026-11-17T15:53:54Z**
- Merged PRs among the 100 most recently updated closed PRs: **41**; classified community: **12**
- Median open→merge, community top-15: **145.6 h** (n=12)
- Merged by (community top-15): {'jakex7': 12}
- Merge method (community top-15): {'squash/rebase': 12}
- Community author frequency (merged, last 100): {'hannojg': 2, 'chrfalch': 2, 'p-malecki': 1, 'davor-bauk-sh': 1, 'Pduhard': 1, 'gooddev97': 1, 'gabrieldonadel': 1, 'amyjchen': 1, 'zoontek': 1, 'roryabraham': 1}

| PR | Author | Open→merge | Merged by | Method | Human reviewers | Bot reviewers | +/− | Files | Title |
|---|---|---:|---|---|---|---|---:|---:|---|
| [#3104](https://github.com/software-mansion/react-native-svg/pull/3104) | Pduhard | 408.8 h | jakex7 | squash/rebase | jakex7 | — | +30/−3 | 5 | fix: keep the Android touch sound module out of web bundles |
| [#3099](https://github.com/software-mansion/react-native-svg/pull/3099) | chrfalch | 237.0 h | jakex7 | squash/rebase | jakex7 | — | +35/−6 | 3 | feat(ios): ship Metal filter kernels as SwiftPM resources |
| [#3098](https://github.com/software-mansion/react-native-svg/pull/3098) | chrfalch | 67.2 h | jakex7 | squash/rebase | jakex7 | — | +371/−0 | 10 | feat(ios): add Swift Package Manager support for React Native's SwiftPM mode |
| [#3022](https://github.com/software-mansion/react-native-svg/pull/3022) | gooddev97 | 462.1 h | jakex7 | squash/rebase | alanAUguy13, jakex7 | — | +1/−1 | 1 | fix: raise iOS/tvOS deployment target to 15.1 for Xcode 27 |
| [#3056](https://github.com/software-mansion/react-native-svg/pull/3056) | roryabraham | 37.7 h | jakex7 | squash/rebase | jakex7 | — | +2/−1 | 1 | fix: allow children on web Defs |
| [#3012](https://github.com/software-mansion/react-native-svg/pull/3012) | zoontek | 118.3 h | jakex7 | squash/rebase | jakex7 | — | +1011/−125 | 6 | refactor: inline the Touchable press state machine |
| [#3011](https://github.com/software-mansion/react-native-svg/pull/3011) | amyjchen | 131.0 h | jakex7 | squash/rebase | jakex7, mrkcsc | — | +1/−1 | 1 | Set the default value for RadialGradientView |
| [#2970](https://github.com/software-mansion/react-native-svg/pull/2970) | p-malecki | 234.2 h | jakex7 | squash/rebase | jakex7 | — | +6/−1 | 1 | docs: add dynamic banner serving to readme |
| [#2923](https://github.com/software-mansion/react-native-svg/pull/2923) | davor-bauk-sh | 831.3 h | jakex7 | squash/rebase | jakex7 | — | +179/−6 | 8 | fix: apply opacity to currentColor for fill and stroke on Apple platforms |
| [#2949](https://github.com/software-mansion/react-native-svg/pull/2949) | hannojg | 0.9 h | jakex7 | squash/rebase | jakex7 | — | +1/−1 | 1 | fix(android): fix LinearGradient when enabling RN props 2.0 |
| [#2948](https://github.com/software-mansion/react-native-svg/pull/2948) | hannojg | 1.9 h | jakex7 | squash/rebase | jakex7 | — | +2/−2 | 1 | fix(android): fix MaskView broken when enabling RN props 2.0 |
| [#2941](https://github.com/software-mansion/react-native-svg/pull/2941) | gabrieldonadel | 160.1 h | jakex7 | squash/rebase | jakex7 | — | +8/−0 | 1 | fix: render SVG on macOS Fabric by opting out of updateLayer |

### Open-issue health

- Open issues (excluding PRs): **168**; open PRs: **109**
- `good first issue` / `help wanted` open issues: **10** → [1284, 1283, 1257, 1256, 1205, 1034, 1019, 919, 872, 150]
- Top issue labels: {'Repro provided': 47, 'bug': 36, 'Missing repro': 31, 'Question': 21, 'Feature request': 15, 'Missing info': 13, 'help wanted': 10, 'enhancement': 9, 'stale': 9, 'good first issue': 8, 'Platform: Android': 5, 'Workaround exists': 4}

### Candidate issues examined

| Issue | Age | Comments | Assignee | Labels | Referenced by open PR |
|---|---:|---:|---|---|---|

### Dormancy / rejection signals

- Last merge 2026-11-17. ACTIVE (<90d).

---

## Ranked synthesis — chance of landing a small, high-quality PR fast

**1. `agentic-engineering` — best overall.**
- https://github.com/software-mansion/agentic-engineering
- Gate: README says "We welcome contributions! Please feel free to submit a Pull Request."
  (https://github.com/software-mansion/agentic-engineering/blob/main/README.md). No CONTRIBUTING.md, no CLA bot.
- Evidence: 22 community PRs in the 100 most recently updated closed PRs (39 merged total); all 15 sampled were
  merged by `mkaput`, 15/15 squash; median open→merge 110.5 h, but the smallest genuine outside PR
  [#46](https://github.com/software-mansion/agentic-engineering/pull/46) (+2/−1, 2 files, zero reviews)
  merged in **27.8 h**.
- Zero open PRs and one open issue → no queue contention. Work is MDX + `bun lint` + `bun run build`;
  AGENTS.md says "there are no tests" (https://github.com/software-mansion/agentic-engineering/blob/main/AGENTS.md).
- Caveats: 10 of 22 "community" PRs are `GrzywN`, likely maintainer-side; the project's own guide warns
  "Do not spam reviewers with slop" — write the PR description yourself.

**2. `react-native-svg` — best for code changes with a real repo process.**
- https://github.com/software-mansion/react-native-svg
- CONTRIBUTING.md: "We prefer small pull requests focused on one change, as those are easier to test/check."
  (https://github.com/software-mansion/react-native-svg/blob/main/CONTRIBUTING.md). PR template + no CLA bot.
- Evidence: 12 community PRs in last 100, all merged by `jakex7`, 12/12 squash, all with human review and no
  bot reviewers; last merge **2026-11-17**. Tiny outside fixes merged fast:
  [#3056](https://github.com/software-mansion/react-native-svg/pull/3056) (+2/−1) in 37.7 h,
  [#3022](https://github.com/software-mansion/react-native-svg/pull/3022) (+1/−1) in 37.7 h.
- 10 `help wanted` + 8 `good first issue` labels; candidate #3074 is TS-only and unclaimed.
- Caveats: **109 open PRs** (heavy contention), median 145.6 h, native/E2E gates for platform changes.

**3. `enriched-markdown` — fastest genuine-outside merge signal, but crowded.**
- https://github.com/software-mansion/enriched-markdown
- CONTRIBUTING.md: "Contributions are always welcome, no matter how large or small!"
  (https://github.com/software-mansion/enriched-markdown/blob/main/CONTRIBUTING.md). PR template + no CLA bot.
- Evidence: 16 community PRs in last 100, median **60.9 h** (fastest of the repos with real outside authors),
  merged by `hryhoriiK97` / `jnowakow`, 15/15 squash; last merge **2026-11-17**.
- Caveats: 54 open PRs; the PR checklist requires "Code compiles and runs on iOS", "... on Android", and
  "E2E tests are passing" (https://github.com/software-mansion/enriched-markdown/blob/main/.github/PULL_REQUEST_TEMPLATE.md),
  so a small PR still pays a heavy validation cost; many recent issues are agent-authored and already have PRs.

Honorable mention: `radon-ide` has six `good first issue` bugs, but 10/15 sampled "community" PRs were merged by
the same contractor (`kacperkapusciak`) and several were self-merged, so the 1.4 h median is **not** an outsider
number; no CONTRIBUTING.md, Vercel team-authorization gate on docs PRs, and every `good first issue` is 617–749 days old.

### Excluded, with the decisive fact
- `runntime` — 4 community PRs in last 100, **all by `iwoplaza`**; issues are that author's work queue with PRs already attached; no starter labels; GPU tests need hardware.
- `rnrepo` — 17.7 h median is attractive, but 10 community PRs are mostly SWM contractors; no CONTRIBUTING.md, no starter labels; last merge 2026-10-16.
- `react-native-enriched-html` — 6 community PRs; its only `good first issue` (#255) is already claimed by open PR #409; 33 open PRs.
- `react-native-screens-docs` — 0 open issues; 25/33 "community" PRs by `Loloekk`, who self-merges; median 238.2 h.
- `tsover` — dormant: last merge 2026-06-19, 1 community PR in 100 closed.
- `byegl` — dormant: last merge 2026-03-10, 1 community PR in 100 closed, no starter labels.
- `simcam.app` — no `.github/` directory, no PR template, no CONTRIBUTING.md; 3 merged PRs total, all by `kmagiera`, 0 community PRs; last merge 2026-07-14. Maintainer-only/dormant.

## Five best concrete candidate issues (unassigned, no open PR reference)

| # | Repo + issue | Age | Comments | Why it is a small, likely-landable diff |
|---|---|---:|---:|---|
| 1 | [agentic-engineering#48 — Language choice and token cost: the gap between Polish and English also depends on the model](https://github.com/software-mansion/agentic-engineering/issues/48) | 0d | 0 | Reporter supplies the exact one-sentence addition for `src/content/docs/expanding-horizons/model-pricing/`; repo has **0 open PRs**; docs-only build. |
| 2 | [react-native-svg#3074 — Migrate Fabric spec imports to the public React Native API](https://github.com/software-mansion/react-native-svg/issues/3074) | 34d | 0 | TS-only import-path migration, affected files named in the issue, no native build; no open PR references it. |
| 3 | [enriched-markdown#1208 — Android: `onChangeState` keeps reporting an inline style as active after it is toggled off](https://github.com/software-mansion/enriched-markdown/issues/1208) | 0d | 0 | Cause already located in `EnrichedMarkdownText...` state reporting; fresh, unassigned, no open PR reference. |
| 4 | [radon-ide#948 — Clicking inspector button to turn off inspection does not work](https://github.com/software-mansion/radon-ide/issues/948) | 644d | 0 | Labeled `good first issue`; self-contained toggle behavior with repro video; unassigned, no open PR reference. Age is a risk — maintainers may have deprioritized it. |
| 5 | [enriched-markdown#1072 — Android: code block box in a right-to-left list item ignores the paragraph direction](https://github.com/software-mansion/enriched-markdown/issues/1072) | 25d | 0 | Cause traced to `CodeBlockSpan` leading-margin handling; minimal repro; unassigned, no open PR reference. |

**Unknowns / limits:** open-PR "claimed" checks are string matches on `#N` in PR title/body, so an unreferenced PR
could exist. Code-search quota was exhausted, so AI/LLM rules in un-fetched files were not exhaustively checked;
no binding org-wide contributor policy was found — only the guidance quoted above. "Likely maintainer-side" labels
for cross-repo recurring authors (`GrzywN`, `Loloekk`, `kacperkapusciak`, `p-malecki`, `halskiszymon`, `iwoplaza`)
are inference from PR frequency and self-merges, not a verified employment record.
