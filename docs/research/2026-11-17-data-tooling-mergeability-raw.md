# 2026-11-17 — Data / ORM / tooling / runtime mergeability (raw)

Scope: 6 repos, read-only GitHub REST via `gh` (authenticated as `stussysenik`).
Slug `prisma/prisma` resolves to `prisma/orm`; `calcom/cal.com` resolves to
`calcom/cal.diy` (both renamed; GitHub API follows the redirect). Both original
slugs are kept as the section keys, matching the assignment.

All merge-latency numbers are computed from live REST data pulled this session.
Inferences are tagged `[I]`.

## Method

Repo facts (exact command per repo):

```
gh api repos/OWNER/REPO --jq '{full_name,stargazers_count,open_issues_count,archived,pushed_at,default_branch,license:.license.spdx_id}'
```

Merge latency (page 1, then pages 2–3 when page 1 yielded <15 community PRs):

```
gh api "repos/OWNER/REPO/pulls?state=closed&sort=updated&direction=desc&per_page=100" \
  --jq '.[] | select(.merged_at != null) | {n:.number,login:.user.login,aa:.author_association,c:.created_at,m:.merged_at}'
```

Filters applied in this order:
1. Keep only `aa == "CONTRIBUTOR"` (drops BOT / MEMBER / OWNER / COLLABORATOR / MANNEQUIN / NONE).
2. Drop bot logins regardless of `author_association` — the house method excludes bot logins, and GitHub mislabels bots as `CONTRIBUTOR` in three of these repos.
3. Deduplicate by PR number across pages.
4. `hours = (merged_at - created_at)`; median and `pct_under_24h` via `python3` `statistics.median`.

`gh pr list --json authorAssociation` does not work here; REST `author_association` only.

Policy facts come from root `CONTRIBUTING.md` and the repo PR template, both read via:

```
gh api repos/OWNER/REPO/contents/CONTRIBUTING.md --jq .content | base64 -d
gh api repos/OWNER/REPO/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .content | base64 -d
```

Starter-issue labels came from `gh api "repos/OWNER/REPO/labels?per_page=100" --jq '.[].name'` (plus `page=2` for prisma/payload).

---

## drizzle-team/drizzle-orm

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 36,289 | 3 | 67.6 | 0% |

Repo facts: `archived=false`, `pushed_at=2026-11-17T18:00:17Z`, `default_branch=main`, license `Apache-2.0`, 2,061 open issues.

Merge detail: only 3 CONTRIBUTOR merges in 300 closed PRs scanned (pages 1–3):
`#6672`, `#6652` (both `AlexBlokh`), `#6301` (`shaneikennedy`). Median 67.6h,
range 48.9–100.8h. Page-1 merged associations: 35 MEMBER, 6 COLLABORATOR, 2 CONTRIBUTOR.

`[I]` The 3-PR sample is contaminated: `CONTRIBUTING.md` names `@AlexBlokh` as a core contributor.
Excluding him leaves n=1 (`#6301`, 100.8h). Treat 67.6h as directional only.

Policy facts (cited):
- `CONTRIBUTING.md:5` — "Everything that is going to be merged should be approved by all core contributors members." Gate: 3-person core sign-off.
- `CONTRIBUTING.md:153` — "All commits should be signed before submitting a PR." (cryptographic signing, not DCO).
- `CONTRIBUTING.md:198-207` — detailed PR description, commit-message format (`<subject>` / blank / `<body>`), tests required for features and bug fixes.
- `CONTRIBUTING.md:66,126` — `npm install -g pnpm`; `pnpm install && pnpm build`.
- `CONTRIBUTING.md:171-181` — integration tests spin up Docker containers per database/dialect; `cd integration-tests && pnpm test`; `cd drizzle-kit && pnpm test`.
- No CLA, no DCO, no explicit AI-use policy in `CONTRIBUTING.md`; no PR template found (`.github/` lists only `ISSUE_TEMPLATE`).
- Labels: `good first issue` present.

Learning value — **FDE (frontend-adjacent)**: type-safe SQL ORM, query-builder API design and heavy TypeScript type-level work; integration-test discipline with real databases. No ML/AI surface. `[I]` Thin community merge surface makes it a poor place to accumulate merged PRs quickly.

---

## prisma/prisma (resolves to `prisma/orm`)

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 47,678 | 68 | 27.1 | 49% |

Repo facts: `archived=false`, `pushed_at=2026-11-17T22:41:44Z`, `default_branch=main`, license `Apache-2.0`, 2,819 open issues.

Merge detail: 68 CONTRIBUTOR merges on page 1, range 0.3–2377.4h. Page-1 merged associations: 68 CONTRIBUTOR, 1 NONE — no MEMBER/COLLABORATOR merges at all in the window.

`[I]` Critical concentration caveat: 65 of 68 merges come from 3 logins — `wmadden-electric` (25), `StevenMcClankerton` (24), `lazerg` (16). Only 6 unique logins total. Titles carry `TML-####` ticket IDs, ADRs, retrospectives and Prisma 8 scorecard work, i.e. an embedded/rewritten-core crew classified as CONTRIBUTOR, not drive-by community contributions. The 27.1h median measures that crew's pipeline, not an open-community gate. `orgs/prisma/members/<login>` returned 404 for all three, but private org membership is not visible through that endpoint, so membership is unproven.

Policy facts (cited):
- `CONTRIBUTING.md:80-99` — DCO 1.1 required on every commit; `git commit -s`; CI status check fails on a missing/mismatched `Signed-off-by:` trailer. Explicitly "not a Contributor License Agreement."
- `CONTRIBUTING.md:19` — "please open an issue first" for substantive changes; maintainers respond within 5 business days. Target `main` for Prisma 8, `v7` for Prisma 7.
- `CONTRIBUTING.md:28` — pnpm via Corepack only; git with commit signoff configured.
- `CONTRIBUTING.md:42-78` — `pnpm install --frozen-lockfile`, `pnpm build`, `pnpm typecheck`, `pnpm lint`, `pnpm test:packages`, `pnpm test:e2e`, `pnpm test:integration`, `pnpm test:all`.
- `CONTRIBUTING.md:133` — "We do not ask whether a PR was AI-assisted. We do verify the result." `:137` offers a `contrib-pr` agent skill; `:139` says it is a "pit of success, not a gate."
- `CONTRIBUTING.md:121-130` — "Fix the cause, everywhere it occurs": search all database targets/families and fix every occurrence with a test.
- `.github/PULL_REQUEST_TEMPLATE.md` — required sections: Linked issue, Summary, Testing performed, Skill update; checklist blocks merge on DCO signoff, tests, "fix everywhere," and the Skill update section.
- Labels: no good-first-issue/starter/help-wanted label found across 2 pages of labels (gap — may use a differently named label).

Learning value — **FDE (TS/tooling)**: large TypeScript ORM, API design, docs/skills-as-product, and a polished agent-runnable contribution workflow worth copying. No ML/AI research surface. `[I]` Realistic entry for an outsider is narrower than n=68 suggests.

---

## prettier/prettier

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 52,417 | 18 | 131.7 | 22% |

Repo facts: `archived=false`, `pushed_at=2026-11-17T07:14:16Z`, `default_branch=main`, license `MIT`, 1,482 open issues.

Merge detail: page 1 had 48 CONTRIBUTOR rows, but 30 are `renovate[bot]`; after bot exclusion n=18, range 6.1–1563.9h. Page-1 merged associations: 48 CONTRIBUTOR (incl. 30 bots), 23 MEMBER, 4 COLLABORATOR. Top human contributor: `lazerg` (4), same login active in Prisma.

Policy facts (cited):
- `CONTRIBUTING.md:153-158` — "## AI usage policy": only submit code you fully understand and have tested; be prepared to explain changes; do not ignore issue and PR templates; "Low-quality AI content will be closed immediately."
- `.github/PULL_REQUEST_TEMPLATE.md` — "Pull requests that do not follow the template may be closed without review"; explicit checkboxes "I did _not_ use AI to generate this PR" and, if not checked, "I have reviewed the AI-generated content before submitting." Also requires tests, docs for API/CLI changes, and a `changelog_unreleased/*/XXXX.md` file for user-facing changes.
- `CONTRIBUTING.md:87` — "not accepting pull requests that add new formatting options"; options philosophy is fixed. Strong scope gate.
- `CONTRIBUTING.md:6-14` — `yarn`, `yarn test`, Jest snapshots; `yarn test -u` then `git diff`; always update snapshots when opening a PR. `:91` `yarn fix` for ESLint + Prettier. `:95` `yarn generate-changelog`.
- `CONTRIBUTING.md:108-129` — profiling toolchain (`PRETTIER_PERF_REPEAT=1000 yarn perf`, `yarn perf:inspect`, `yarn perf:benchmark`, hyperfine `compare.sh`).
- Labels: `good first issue`, `help wanted`, `difficulty:easy` present.

Learning value — **FDE (tooling craft)**: parser/printer architecture, snapshot testing, formatter performance profiling and strict template discipline. No ML/AI research surface. `[I]` The explicit AI-disclosure gate makes it a good place to practice reviewer-grade, human-verified code rather than volume.

---

## oven-sh/bun (user linked `/issues`)

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 96,729 | 0 | N/A | N/A |

Repo facts: `archived=false`, `pushed_at=2026-11-17T22:38:16Z`, `default_branch=main`, license `NOASSERTION`, 7,020 open issues.

Merge detail: **0 CONTRIBUTOR merges** across the 1,000 most recently updated closed PRs (pages 1–10), and 0 via search API (`is:pr is:merged`, both `sort=updated` and `sort=created`, 100 results each). Page-1 merged associations: 3 MEMBER only; `sort=created` page 1: 79 MEMBER, 5 COLLABORATOR; search `sort=updated`: 92 MEMBER, 8 COLLABORATOR. Verified across all 10 pages: 3 merges total, all MEMBER. This is a real signal, not a filter artifact: bun's recent merges are almost entirely the core team's own PRs.

Policy facts (cited):
- `CONTRIBUTING.md:1` — "Configuring a development environment for Bun can take 10-30 minutes ... You will need ~10GB of free disk space."
- `CONTRIBUTING.md:47` — "Bun is written in Rust and requires a specific nightly toolchain (pinned in `rust-toolchain.toml`)"; install via rustup. `:97` LLVM 23.1.1 enforced by the build system; mismatches cause runtime memory-allocation failures.
- `CONTRIBUTING.md:156,180,183` — `bun run build`, `bun bd <args>`, `bun bd test foo.test.ts`; `:188` prefer `cargo check -p <crate>` / `bun run watch` over full rebuilds.
- `CONTRIBUTING.md:199-210` — codegen scripts (`src/codegen/bindgen.ts`, `bundle-modules.ts`) generate Rust/C++/TS bindings.
- `CONTRIBUTING.md:224-230` — PR release builds via `bunx bun-pr <branch-name>`.
- `.github/pull_request_template.md` — only two prompts: "What does this PR do?" and "How did you verify your code works?"
- No CLA, DCO, signed-commit, AI-use or linked-issue requirement found in `CONTRIBUTING.md` or the PR template.
- Labels: `good first issue` present.

Learning value — **neither FDE nor ML/AI; systems/runtime engineering**: Rust/C++/Zig-adjacent runtime, JS engine bindings, bundler and codegen. `[I]` The `src/js/{node,bun,thirdparty}` module layer is frontend-tooling-adjacent, but the 0-community-merge record makes bun the worst target in this cluster for getting PRs landed.

---

## calcom/cal.com (resolves to `calcom/cal.diy`)

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 50,139 | 32 | 175.8 | 9% |

Repo facts: `archived=false`, `pushed_at=2026-11-13T19:35:07Z` (oldest push in cluster), `default_branch=main`, license `MIT`, 1,645 open issues.

Merge detail: page 1 had 34 CONTRIBUTOR rows; 2 are bots (`cal-com-ci[bot]`, `devin-ai-integration[bot]`), so n=32, range 2.5–2990.4h. Page-1 merged associations: 34 CONTRIBUTOR, 6 MEMBER. 26 unique human contributor logins — the broadest community surface in this cluster.

Policy facts (cited):
- `CONTRIBUTING.md:3` — "Cal.diy is a community-driven, open-source fork of Cal.com. Contributions made here **do not** get merged into Cal.com's production service — Cal.com is now closed-source."
- `CONTRIBUTING.md:15` — feature requests require a core team member to approve and remove the `🚨 needs approval` label before coding/PR; bugs, security, performance and docs can start immediately.
- `CONTRIBUTING.md:42` — GitHub Copilot auto-summarize allowed for PR summaries, but "make sure to verify it for accuracy and relevance." `:46` require "Closes #123" / "Fixes #456" keyword links.
- `.github/PULL_REQUEST_TEMPLATE.md` — "Fixes #XXXX" required; visual demo (video or before/after screenshots) "strongly recommended"; self-review, docs and automated tests mandatory; split PRs >500 lines or >10 files.
- `CONTRIBUTING.md:160,188` — `yarn build`; `yarn lint`; `:177` `npx playwright install` for `yarn test-e2e`.
- Labels: `good first issue`, `🚨 needs approval` (approval label; matches CONTRIBUTING).

Learning value — **FDE (strongest in cluster)**: real product UI — booking page, availability, timezone calculation — in Next.js/React with required before/after visual demos and e2e tests. No ML/AI surface. `[I]` Best pure design-engineering practice here, but the slow 175.8h median and the fork's decoupling from Cal.com production cap its career signal.

---

## payloadcms/payload

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| 45,868 | 27 | 17.7 | 56% |

Repo facts: `archived=false`, `pushed_at=2026-11-17T22:19:57Z`, `default_branch=main`, license `MIT`, 1,621 open issues.

Merge detail: page 1 had 34 CONTRIBUTOR rows; 7 are bots (`payload-release-bot[bot]` ×4, `audit-deps-bot[bot]` ×3), so n=27, range 0.4–790.4h. Page-1 merged associations: 43 MEMBER, 34 CONTRIBUTOR, 5 COLLABORATOR, 2 NONE. Top human logins: `JarrodMFlesch` (9), `DanRibbens` (9), `GermanJablo` (5) — `[I]` these top two read as core/embedded Payload developers despite CONTRIBUTOR association; `orgs/payloadcms/members/<login>` was 404 for all three, which is inconclusive for private membership.

Policy facts (cited):
- `CONTRIBUTING.md:41-92` — "## AI Code Tool Compatibility": explicit support matrix for Claude Code / Cursor / VS Code + Copilot (context, skills, hooks, MCP); single root `AGENTS.md` is the source of truth; `.agents/skills/<name>/SKILL.md`; auto-format hooks in `.claude/hooks/`; Playwright MCP against `localhost:3000`. AI-assisted development is welcomed and configured, not banned.
- `CONTRIBUTING.md:35-39` — "PNPM IS REQUIRED! Yarn or npm will not work"; `pnpm install`; exact Node/pnpm versions from `.tool-versions` via mise; `pnpm reinstall`.
- `CONTRIBUTING.md:96-121` — test directories (`fields`, `collections`), `*int.spec.ts` (vitest) and `*e2e.spec.ts` (Playwright), `pnpm dev:generate-types`, `pnpm dev my-test-dir`.
- `CONTRIBUTING.md:233` — "Never commit a baseline PNG from any other source — a manual screenshot, a screenshot tool, an editor extension, an AI agent's screenshot capability, or a browser's own 'save image' ... Only a PNG written by the commands above is guaranteed to match what CI renders."
- `.github/PULL_REQUEST_TEMPLATE.md` — target `main` for v4; `3.x` accepts bug fixes only, no new features; conventional-commit PR titles (`feat:`, `fix(plugin-seo):`); before/after screenshots or code diffs; link issues/discussions; `What? / Why? / How?` plus `Fixes #`.
- Labels: no good-first-issue/starter label found across 2 pages of labels; `created-by: Contributor` is the only contributor-ish label (gap).

Learning value — **FDE (strong pairing of surface and speed)**: Admin UI (React), field system, Lexical rich text, i18n, Playwright visual-regression baselines and an unusually AI-literate contribution setup. No ML/AI research surface — the AI content here is about using coding tools, not model research. `[I]` Best overall target in this cluster: fastest median, highest share under 24h, and a real design-engineering surface.

---

## Method / gaps

1. **Window** — `state=closed&sort=updated&direction=desc&per_page=100` (pages 1–3 when page 1 <15 community PRs). "Updated" ordering surfaces recently-touched closed PRs, so this is not strictly the 100 most recently *created* PRs. House method uses the same ordering; kept for comparability with prior research (`targets/research-log.md`).
2. **Association limits** — `author_association` is GitHub's coarse label. `CONTRIBUTOR` includes embedded/contracted/team-adjacent developers (Prisma, Payload, Drizzle), so n overstates the truly open community surface. `NONE` (first-timers) is excluded by the assignment's filter; it was negligible here (Prisma 1, Payload 2, 0 elsewhere).
3. **Bot mislabels** — bots appeared as `CONTRIBUTOR` in prettier (30 `renovate[bot]`), payload (7) and calcom (2). Bot logins were excluded per house method; raw counts are reported above for auditability.
4. **No dependency/version-bump title filtering** — the assignment's fetch fields omit PR titles, so title-based dependency-bump exclusion (used in `targets/research-log.md`) could not be applied. Bot-login exclusion is a partial proxy; this may slightly inflate prettier/payload/calcom samples. `[I]`
5. **Small samples** — drizzle n=3 (effectively 1 `[I]`), prettier n=18, payload n=27. Only prisma (68) and calcom (32) have reasonably sized samples. Bun n=0, so no median exists; that is reported as a finding, not missing data.
6. **Two slug redirects** — `prisma/prisma` → `prisma/orm`, `calcom/cal.com` → `calcom/cal.diy`. All API calls used the original slugs and followed the redirects; repo facts show the canonical `full_name`.
7. **Outliers left in** — medians are outlier-robust by construction; ranges are reported so long-tail PRs (e.g. prisma 2377.4h, calcom 2990.4h) remain visible. No trimming applied.
8. **No code was cloned, edited, or posted.** Only this raw file was written in the campaign repo.
