# 2026-11-17 — OSS mergeability & where to invest (FDE vs ML/AI)

Answer to the owner's question, in one block.

**Fastest frontend/react-and-similar:** ant-design (5.2h), refine (5.4h),
zustand (8.6h), React cheatsheets (10.5h). Among frameworks, nuxt (6.3h) is the
only genuinely fast *and* AI-permissive target. React itself is slow (53.3h) and
CLA-gated; tldraw's 1.6h is void because external PRs have been auto-closed
since January 2026.

**LLVM "and such":** the door is open for a *tiny* first PR — no CLA, a real
`good first issue` pipeline, 50% of sampled PRs under 24h — but closed for a
substantive first attempt. The 23.7h headline is regular committers self-merging
reverts and typo/NFC fixes; a newcomer's real patch is days-to-weeks. The
practical systems targets are immich (6.8h) and gitea (26.7h).

**Where to spend time:** roughly 80% on FDE fast-merge targets (ant-design,
payload, nuxt, refine), 20% on ML/AI via deer-flow plus paper reproduction.
Reason: 29 of 32 repos are FDE/systems/creative; only three carry a genuine
ML/AI research surface, and it is research-*adjacent engineering* (agent
harness, prompt-injection, memory/RAG), not model research. Your existing work
is already FDE-heavy, so the marginal hour compounds faster there.

Read the raw evidence per cluster in `docs/research/2026-11-17-*-raw.md`.
Numbers are median hours from `created_at` to `merged_at` on recent merged
community PRs; method and caveats at the bottom.

---

## Master table

Sorted by raw median ascending. `n` = genuine community PRs in sample. `Flag`
marks numbers that must not be read literally: `VOID` (target effectively
closed), `SKEW` (staff/bot-inflated), `THIN` (sample too small), `NO DATA`.

| Repo | Cluster | Median h | <24h | n | Flag | Lane |
|---|---|---:|---:|---:|---|---|
| tldraw/tldraw | frameworks | 1.6 | 76% | 38 | VOID | FDE |
| langchain-ai/deepagents | AI/ML | 2.02 | 74% | 50 | SKEW | MLAI |
| ant-design/ant-design | react/ui | 5.2 | 75% | 24 | — | FDE |
| refinedev/refine | react/ui | 5.4 | 73% | 60 | — | FDE |
| nuxt/nuxt | frameworks | 6.3 | 78% | 23 | — | FDE |
| immich-app/immich | systems | 6.8 | 80% | 85 | — | FDE |
| pmndrs/zustand | react/ui | 8.6 | 75% | 28 | — | FDE |
| typescript-cheatsheets/react | react/ui | 10.5 | 62% | 32 | — | FDE |
| langchain-ai/deepagents (outsiders) | AI/ML | 13.27 | 65% | 26 | — | MLAI |
| payloadcms/payload | data/tooling | 17.7 | 56% | 27 | — | FDE |
| llvm/llvm-project | systems | 23.7 | 50% | 166 | SKEW | Systems |
| type-challenges/type-challenges | react/ui | 24.3 | 45% | 33 | — | FDE (types) |
| bytedance/deer-flow | AI/ML | 25.47 | 45% | 187 | — | MLAI |
| go-gitea/gitea | systems | 26.7 | 46% | 103 | — | Systems+FDE |
| prisma/prisma | data/tooling | 27.1 | 49% | 68 | SKEW | FDE |
| vercel/ai | AI/ML recap | 32.8 | 30% | 30 | — | FDE |
| supermemoryai/supermemory | AI/ML | 33.64 | 50% | 28 | SKEW | MLAI |
| facebook/react | frameworks | 53.3 | 39% | 18 | — | FDE |
| facebook/react-native | react/ui | 57.4 | 35% | 51 | — | FDE |
| angular/angular | frameworks | 57.5 | 20% | 30 | — | FDE |
| sveltejs/svelte | frameworks | 64.1 | 18% | 17 | — | FDE |
| drizzle-team/drizzle-orm | data/tooling | 67.6 | 0% | 3 | THIN | FDE |
| prettier/prettier | data/tooling | 131.7 | 22% | 18 | — | FDE |
| facebook/docusaurus | react/ui | 133.5 | 7% | 15 | — | FDE |
| ocaml/ocaml | systems | 146.9 | 25% | 153 | — | Systems |
| saadeghi/daisyui | react/ui | 155.0 | 17% | 89 | — | FDE |
| calcom/cal.com | data/tooling | 175.8 | 9% | 32 | — | FDE |
| django/django | systems | 197.6 | 25% | 92 | — | Systems |
| mermaid-js/mermaid | react/ui | 205.9 | 11% | 19 | — | FDE |
| 3b1b/manim | systems | 358.1 | 21% | 107 | — | Creative |
| GraphiteEditor/Graphite | frameworks | 993.0 | 9% | 11 | — | FDE |
| colinhacks/zod | react/ui | 1988.7 | 5% | 21 | — | FDE (types) |
| oven-sh/bun | data/tooling | N/A | N/A | 0 | NO DATA | Systems |

Credible ranking of the fast head (drop the flagged rows): ant-design 5.2h →
refine 5.4h → nuxt 6.3h → immich 6.8h → zustand 8.6h → React cheatsheets 10.5h
→ payload 17.7h. LLVM 23.7h and deer-flow 25.5h are honest but measure
different things (see clusters).

---

## Cluster write-ups

### React/UI (10 repos) — the FDE core

Every repo here is component systems, theming, state, docs tooling or TypeScript
types. None builds ML/AI-research skill. This is the densest concentration of
fast, clean merge paths in the whole set.

- **ant-design/ant-design** — 5.2h / 75% / n=24. Fastest clean median in the
  set. Explicit gate: "merged after one of the collaborators approves." Large
  design system; component API, tokens, a11y, i18n. Strongest FDE target here.
- **refinedev/refine** — 5.4h / 73% / n=60. Checklist gate: linked issue,
  changeset, tests, docs. React admin/enterprise UI. Stale push (2026-09-10)
  means the sample may be front-loaded.
- **pmndrs/zustand** — 8.6h / 75% / n=28. Unusual: "We don't accept direct
  pull requests" — discuss first, maintainer opens the PR. State management,
  React hooks, API/type design.
- **typescript-cheatsheets/react** — 10.5h / 62% / n=32. Docs-only, zero open
  issues, cheatsheet style rules. Tight loop, low ceiling.
- **type-challenges/type-challenges** — 24.3h / 45% / n=33. No contributing
  file or template; 33k open issues are an exercise queue. Best deliberate
  practice for type-level skill, still FDE-adjacent.
- **facebook/react-native** — 57.4h / 35% / n=51. Mandatory changelog category
  + test plan; screenshots/videos for UI. Native component systems, dense
  review culture.
- **facebook/docusaurus** → `meta/docusaurus` — 133.5h / 7% / n=15. Meta CLA
  required; AI disclosed not banned. Median drawn from a deeper 500-PR window,
  not comparable with the others.
- **saadeghi/daisyui** — 155h / 17% / n=89. Issue must be assigned to you
  first (typos exempt). Pure CSS component/theming system, design tokens —
  strongest design signal, slow gate.
- **mermaid-js/mermaid** — 205.9h / 11% / n=19. Must target `develop`, not
  main; changeset + docs + mandatory Vitest. Diagramming/rendering engine.
- **colinhacks/zod** — 1988.7h / 5% / n=21. Batch-merge inflated (one 549-day
  outlier); "maintainer merges in batches," not neglect. Issue first, git hook
  runs tests. Type-level schema design.

### Data / ORM / tooling / runtime (6 repos) — one clear winner

- **payloadcms/payload** — 17.7h / 56% / n=27. Best overall target in the
  cluster: fastest median, real Admin UI (React), field system, Lexical rich
  text, i18n, Playwright visual baselines, and an unusually AI-literate setup
  (root `AGENTS.md` is the source of truth; CI writes the baseline PNGs).
  Caveat: top two logins read as core developers despite `CONTRIBUTOR`.
- **prisma/prisma** → `prisma/orm` — 27.1h / 49% / n=68. Misleading: 65 of 68
  merges are 3 embedded logins on `TML-####` tickets. DCO signoff required;
  "we do not ask whether a PR was AI-assisted — we verify the result." The
  agent-runnable contribution workflow is worth copying; outsider entry is
  narrower than n suggests.
- **prettier/prettier** — 131.7h / 22% / n=18. 30 of 48 page-1 rows were
  `renovate[bot]`; excluded. Explicit AI gate with a "I did not use AI"
  checkbox and changelog file per PR. No new formatting options accepted.
  Good for reviewer-grade, human-verified code.
- **calcom/cal.com** → `calcom/cal.diy` — 175.8h / 9% / n=32. Community fork;
  contributions do not reach Cal.com production (now closed source). Real
  booking/availability UI with required before/after visual demo. Best pure
  design practice here, weakest career signal.
- **drizzle-team/drizzle-orm** — 67.6h / 0% / n=3 (effectively 1). All-core
  approval plus signed commits; Docker integration tests per dialect. Thin
  sample — directional only.
- **oven-sh/bun** — no median. 0 community merges across 1,000 closed PRs; all
  recent merges are core team. ~10GB Rust/LLVM toolchain. Effectively closed to
  community work; worst target in the set for landing PRs.

### AI/ML (3 repos + vercel recap) — engineering, not model research

The honest finding: none of these are model-research teams you join through a
drive-by PR. The transferable surface is agent harnesses, prompt-injection
handling and memory/RAG integration.

- **bytedance/deer-flow** — 25.47h / 45% / n=187. Strongest research target:
  an Agents/LangGraph surface with an explicit prompt-layer trust-level
  self-check (model-supplied and user-influenceable values kept on an
  untrusted, sanitized channel). Mandatory three-field AI disclosure. Contribution that exercises untrusted-channel handling builds real agent-security
  skill. Heavy repeat contributors (~12 distinct outsiders effectively).
- **langchain-ai/deepagents** — literal 2.02h / 74% / n=50; true outsiders
  13.27h / 65% / n=26. The literal number is staff/bot-skewed (96 bot rows
  dropped; sub-15-minute merges are four LangChain staff accounts). Never
  quote the literal alone. Real agent-harness/eval surface (sub-agents,
  context management, persistent memory, LangSmith eval), but individual PRs
  are often glue/docs.
- **supermemoryai/supermemory** — 33.64h / 50% / n=28; outsiders 10.52h but
  n=8. 19 of 28 literal PRs are one staff account. Memory-graph/RAG surface
  with an FDE-style playground; best fit is memory/RAG integration. Do not
  rank on the thin outsider median.
- **vercel/ai** (recap, no re-mining) — 32.8h / 30% / n=30. TS provider-integration
  and typing surface. Every commit must be signed; patch changesets only. All
  four `pull request welcome` issues have competing open PRs. This is FDE SDK
  hygiene, not ML research.

### Systems / "LLVM and such" (6 repos)

- **immich-app/immich** — 6.8h / 80% / n=85. Fastest systems-adjacent target.
  Explicit `good-first-issue` path; strongest LLM ban in the set (LLM-written
  `good first issue` PRs are auto-closed). Services/repositories boundary is
  enforced in the PR template. Full-stack TypeScript, fast feedback, and the
  ban forces genuine understanding — highest learning value per hour.
- **go-gitea/gitea** — 26.7h / 46% / n=103. Best speed/contributor-volume
  balance. AI allowed with disclosure; Conventional Commits; before/after
  screenshots required for UI. A small `enhance(web):` fix teaches Go+frontend
  split and merge-queue governance — the best systems-plus-FDE blend.
- **llvm/llvm-project** — 23.7h / 50% / n=166. See the direct answer above.
  No CLA (the old certification is gone); GitHub PRs only, RFCs on Discourse;
  2-3 reviewers from `Maintainers.md`, LIT/FileCheck tests, buildbot CI.
  AI forbidden on `good first issue`, autonomous agents banned. Treat as a
  long-horizon systems investment, not a quick merge.
- **ocaml/ocaml** — 146.9h / 25% / n=153. Core-maintainer approval required;
  RFC-vs-PR scoping decision is uniquely instructive for language evolution.
  Slow but highly disciplined.
- **django/django** — 197.6h / 25% / n=92. Trac ticket required (non-trivial
  PRs without one are closed); strictest AI-disclosure checkbox in the set.
  Great for process discipline, weak FDE.
- **3b1b/manim** — 358.1h / 21% / n=107. Slowest; single-maintainer-bound
  (OWNER count equals CONTRIBUTOR). This is ManimGL for 3Blue1Brown videos,
  not the community fork where the active surface lives. Lowest career-transfer
  value.

### Frameworks / already-measured (6 repos)

Refresh of `targets/merge-speed.csv`; different filter and window, so the CSV
values are directional only.

- **nuxt/nuxt** — 6.3h / 78% / n=23 (CSV had 472.5h on n=2 — tiny-sample
  artifact, corrected). Explicit AI policy: "never let an LLM speak for you,"
  "never let an LLM think for you," and a `🤖🤖🤖` title opt-in to an agent
  fast-track. The most directly actionable framework target for an AI-assisted
  campaign.
- **facebook/react** — 53.3h / 39% / n=18. CLA required; test section mandatory
  ("if you leave this empty, your PR will very likely be closed"). 250k-star
  codebase; the transferable skill is test/CLA hygiene, not AI research.
- **angular/angular** — 57.5h / 20% / n=30. Google CLA; feature PRs need a
  `help wanted` issue; design discussed in an issue upfront. Structured
  issue→design→PR discipline.
- **sveltejs/svelte** — 64.1h / 18% / n=17. Changeset + issue/RFC discussed
  ahead; compiler-driven UI, DOM-update internals.
- **tldraw/tldraw** — 1.6h / 76% / n=38 — **VOID**. CONTRIBUTING says "not
  accepting contributions"; external PRs auto-closed since 2026-01 (issue
  #7695) over AI-generated PRs. The speed is real for the old window and
  worthless for a new campaign.
- **GraphiteEditor/Graphite** — 993h / 9% / n=11. Slowest genuine target.
  Zero-tolerance undisclosed AI; agent PRs "strictly forbidden … may be treated
  as malicious spam." Strongest design-engineering learning value in the set,
  effectively closed to AI-assisted work.

---

## Where to spend time: FDE vs ML/AI

Recommendation: **~80% FDE, ~20% ML/AI.**

The split follows the evidence, not a belief about which field "matters."
Of the 32 repos, 29 are FDE, systems or creative tooling. Only three
(deer-flow, deepagents, supermemory) expose a real ML/AI research surface, and
what they offer is research-adjacent engineering — agent harnesses, eval,
prompt-injection defense, memory/RAG — not model training or architecture work.
vercel/ai is explicitly FDE SDK hygiene.

Your existing portfolio is already FDE-heavy. The marginal hour spent on a
fast FDE merge target therefore compounds: it adds merged PRs to a story that
is already coherent. A first ML/AI contribution, by contrast, starts a second
story from zero, and the fastest-looking ML/AI numbers (deepagents 2.02h,
supermemory 33.64h) are the two most staff-skewed in the dataset.

Concretely:

- **FDE (primary):** land a clean PR in ant-design, payload, nuxt or refine —
  targets with a real design surface and sub-18h clean medians. Use immich if
  you want the same loop with an architecture guardrail (and no LLM shortcut).
- **ML/AI (secondary):** lead with deer-flow — strongest research surface,
  mandatory AI disclosure, honest n=187. Add paper reproduction alongside it
  if the goal is actual research literacy; the OSS PR alone only demonstrates
  engineering around a research system.
- **Avoid:** tldraw and bun (effectively closed), Graphite (agent ban), the
  staff-skewed headliners quoted at face value, and any target where the median
  is a batch-merge artifact (zod).

One fork to commit to: **spend the next block on an ant-design or payload PR
(FDE), with deer-flow as the ML/AI side track** — or tell me to lead with
deer-flow and invert the split.

---

## Method & caveats

- **Metric:** median hours from `created_at` to `merged_at` on recent merged
  community PRs; `% under 24h` is strict `< 24`; `n` is the genuine community
  sample. Read-only `gh api` REST as `stussysenik`; no clone, code, push, PR or
  comment on any target repo.
- **Filter:** keep `author_association == "CONTRIBUTOR"`; exclude
  BOT/MEMBER/OWNER/COLLABORATOR/MANNEQUIN and bot logins mislabeled as
  CONTRIBUTOR. `gh pr list --json authorAssociation` fails here; REST
  `author_association` only. House method in `targets/research-log.md`.
- **Window:** `state=closed&sort=updated&direction=desc`, pages 1-3 (page 5 for
  docusaurus; pages 1-10 for bun). This is "recently-updated closed PRs," not
  strictly "recently created" — docusaurus and bun use deeper windows than the
  rest.
- **Association is coarse:** `CONTRIBUTOR` includes embedded/contracted/team
  developers (prisma, payload, drizzle) and bot logins. Where detected, the
  honest figure is reported beside the literal one (deepagents, supermemory).
- **Latency ≠ review speed:** it measures maintainer throughput, not
  time-to-first-review. A slow median can mean selective or batched merging
  (zod), not neglect. A fast median can mean trivial self-merges (LLVM).
- **Skew flagged, not hidden:** VOID (tldraw), SKEW (deepagents, supermemory,
  llvm, prisma, payload), THIN (drizzle), NO DATA (bun) are marked in the
  master table.
- **CSV comparison:** `targets/merge-speed.csv` used a different filter
  (kept FIRST_TIMER/NONE, excluded version bumps) and window. Its values are
  directional: nuxt 472.5h→6.3h and Graphite 807.6h→993h are the two material
  moves; the rest are broadly stable.
- **Slug redirects:** `facebook/docusaurus`→`meta/docusaurus`,
  `facebook/react-native`→`react/react-native`, `prisma/prisma`→`prisma/orm`,
  `calcom/cal.com`→`calcom/cal.diy` (GitHub API follows them).
- **No target repo was cloned, forked, committed, pushed or posted to.** All
  facts are from public REST data and in-repo policy files.

## Sources

- `docs/research/2026-11-17-react-ui-mergeability-raw.md` (10 repos)
- `docs/research/2026-11-17-data-tooling-mergeability-raw.md` (6 repos)
- `docs/research/2026-11-17-aiml-mergeability-raw.md` (3 repos + vercel recap)
- `docs/research/2026-11-17-systems-mergeability-raw.md` (6 repos)
- `docs/research/2026-11-17-frameworks-mergeability-raw.md` (6 repos)
- `docs/research/2026-11-17-staff-eng-oss-materials.md` (career reasoning sources)
- `docs/vercel-ai-pr-conventions.md` (vercel/ai policy recap exemplar)
- `targets/merge-speed.csv`, `targets/research-log.md` (baseline method)
