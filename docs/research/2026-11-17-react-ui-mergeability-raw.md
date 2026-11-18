# 2026-11-17 — React/UI mergeability & contribution surface (raw)

Read-only GitHub research. Goal: where an engineer gains Frontend/Design Engineering (FDE) vs ML/AI-research (MLAI) skill fastest, measured by community-PR merge latency and contribution policy. `[I]` marks inference. No campaign file changed except this record.

## Summary table

Stars are `stargazers_count` at fetch. n = genuine community PRs in sample. `median_h` = median hours from `created_at` to `merged_at`. `<24h` = percent merged within 24h.

| repo | stars | n | median_h | <24h | key gate `[I]` |
|---|---|---:|---:|---:|---|
| facebook/docusaurus | 66,754 | 15 | 133.5 | 7% | Meta CLA to merge + AI disclosure |
| pmndrs/zustand | 58,944 | 28 | 8.6 | 75% | No direct PRs — discuss first, maintainer opens PR |
| facebook/react-native | 126,951 | 51 | 57.4 | 35% | Mandatory changelog + test plan in template |
| refinedev/refine | 36,049 | 60 | 5.4 | 73% | Linked issue + changeset + tests/docs checklist |
| saadeghi/daisyui | 42,880 | 89 | 155.0 | 17% | Issue must be assigned to you first |
| ant-design/ant-design | 100,254 | 24 | 5.2 | 75% | One collaborator approval required |
| mermaid-js/mermaid | 91,139 | 19 | 205.9 | 11% | develop-branch base + changeset + docs + tests |
| colinhacks/zod | 44,341 | 21 | 1988.7 | 5% | Open an issue before work; git hook runs tests |
| type-challenges/type-challenges | 48,575 | 33 | 24.3 | 45% | None documented (no contributing file or template) |
| typescript-cheatsheets/react | 47,094 | 32 | 10.5 | 62% | Docs-only, cheatsheet-style content rules |

---

## facebook/docusaurus → meta/docusaurus

`66,754★ | n=15 | median_h=133.5 | <24h=7%` — 444 open, pushed 2026-11-15, main, MIT.

Facts: archived=false. Redirect confirmed: `full_name` resolves to `meta/docusaurus`. Bots excluded=43. Range 9.6–3786.2h. Median from a 500-PR fetch (5 pages) — see Gaps.

Policy (citations):
- CLA required to merge — "CLAs are required for us to merge your pull request"; first-time PRs get a Meta GitHub Bot link to `code.facebook.com/cla`; ready-to-merge PRs missing CLA and with no author response close within two weeks. `CONTRIBUTING.md:207-213` — `gh api repos/facebook/docusaurus/contents/CONTRIBUTING.md`.
- AI policy = disclose, not banned — "we welcome the use of AI tools"; be transparent if a significant portion is AI-generated, be accountable, be reasonable; "significant changes require prior communication and approval from the team in the form of an issue"; right to close low-effort PRs. `CONTRIBUTING.md:217-223` — same command.
- Invitation signals — good-first-issue/help-wanted/`status:accepting-pr` labels; no assignment needed; ask for PR within 7 days. `CONTRIBUTING.md:20,78-85`.
- Toolchain — small PRs ~300 LOC, descriptive titles, test plan, semantic commit messages, versioned docs; `pnpm install`, `pnpm --filter website start`, `pnpm test`.
- PR template — new API/substantial change needs a linked issue + maintainer approval; link related issues; CLA reminder. `.github/PULL_REQUEST_TEMPLATE.md:11,14,42-44`.

Learning value `[I]`: FDE-strong — docs-platform UI, MDX/component systems, site tooling. MLAI: none.

## pmndrs/zustand

`58,944★ | n=28 | median_h=8.6 | <24h=75%` — 2 open, pushed 2026-11-06, main, MIT.

Facts: archived=false. Bots excluded=0. Range 0.2–2762.8h. Fastest meaningful sample after the approval-gated repos.

Policy (citations):
- No direct PRs — "We don't accept direct pull requests from contributors"; use a discussion to report/propose, share a fork branch when a maintainer asks; a maintainer opens the PR. `CONTRIBUTING.md:54,66-72` — `gh api repos/pmndrs/zustand/contents/CONTRIBUTING.md`.
- No CLA, no DCO, no signed-commit rule, no AI policy found.
- Commit convention — conventional commits (`feat`, `fix`, `refactor`, `chore`, `docs`, `test`). `CONTRIBUTING.md:15-41`.
- Toolchain — `pnpm install`, failing test in `tests/`, `pnpm run build`, `pnpm run test`, `pnpm run fix:format`; docs via separate `pmndrs/docs` clone.
- PR template — "Fixes #", Summary, `pnpm run fix` checklist. `.github/pull_request_template.md`. Note: template exists but the guide says maintainers open PRs from fork branches.

Learning value `[I]`: FDE — state-management library, React hooks, API/type design. MLAI: none.

## facebook/react-native → react/react-native

`126,951★ | n=51 | median_h=57.4 | <24h=35%` — 1,417 open, pushed 2026-11-17, main, MIT.

Facts: archived=false. Redirect confirmed: `full_name` resolves to `react/react-native`. Bots excluded=0. Range 0.6–761.1h. Largest sample after daisyui/refine.

Policy (citations):
- CONTRIBUTING.md is a stub — "all contributions are welcome", points to `https://reactnative.dev/contributing/overview` (external, not fetched). `CONTRIBUTING.md:1-6` — `gh api repos/facebook/react-native/contents/CONTRIBUTING.md`.
- PR template — three mandatory fields: Summary (motivation), Changelog (category `[ANDROID|GENERAL|IOS|INTERNAL]` + type `[BREAKING|ADDED|CHANGED|DEPRECATED|REMOVED|FIXED|SECURITY]`), Test Plan (commands/output, screenshots/videos for UI changes). `.github/PULL_REQUEST_TEMPLATE.md:1-21`.
- No CLA/DCO/AI policy in the in-repo files checked.

Learning value `[I]`: FDE — native-UI component systems, cross-platform rendering, dense review culture. MLAI: none.

## refinedev/refine

`36,049★ | n=60 | median_h=5.4 | <24h=73%` — 78 open, pushed 2026-09-10, main, MIT.

Facts: archived=false. Bots excluded=1. Range 0.1–2307.8h. Stale push date (2026-09-10) vs others; sample may be front-loaded.

Policy (citations):
- CONTRIBUTING.md is a stub pointing to `https://refine.dev/docs/contributing/` (external, not fetched). `CONTRIBUTING.md` — `gh api repos/refinedev/refine/contents/CONTRIBUTING.md`.
- PR checklist — commit convention, related issue(s) linked, tests added, docs added/updated, changeset added. `.github/pull_request_template.md:1-12`.
- No CLA/DCO/AI policy found in repo files.

Learning value `[I]`: FDE — React admin/enterprise UI, component libraries, docs. MLAI: none.

## saadeghi/daisyui

`42,880★ | n=89 | median_h=155.0 | <24h=17%` — 51 open, pushed 2026-11-16, master, MIT.

Facts: archived=false. Bots excluded=0. Range 0.0–1841.6h. Largest n (89). Slow despite high volume — assignment gate + maintainer capacity `[I]`.

Policy (citations):
- PR must fix an open issue **assigned to you**; comment and ask to be assigned first; don't work on issues assigned to others. Exceptions: typos and docs-site mistakes need no issue. `.github/CONTRIBUTING.md:24-28` — `gh api repos/saadeghi/daisyui/contents/.github/CONTRIBUTING.md`.
- Commit message must start `fix: #<issue> [description]` to auto-close and enter changelog. `.github/CONTRIBUTING.md:16`.
- Translation path via Fink localization editor. `.github/CONTRIBUTING.md:30-33`.
- Toolchain — Bun: `bun install`, `bun run build`, `bun run dev`; guide includes a mermaid diagram of the CSS build pipeline (components/themes/utilities → generated CSS). `.github/CONTRIBUTING.md:35-163`.
- No PR template in `.github/` (confirmed by directory listing). No CLA/DCO/AI policy found.

Learning value `[I]`: FDE-strongest here — pure CSS component/theming system, design tokens, docs site. MLAI: none.

## ant-design/ant-design

`100,254★ | n=24 | median_h=5.2 | <24h=75%` — 1,154 open, pushed 2026-11-17, master, MIT.

Facts: archived=false. Bots excluded=8. Range 0.2–2596.5h. Fastest median in the set; "merged after one of the collaborators approves" is the explicit gate.

Policy (citations):
- CONTRIBUTING.md is a stub pointing to `https://ant.design/docs/react/contributing` (+ `-cn`). `.github/CONTRIBUTING.md:1-21` — `gh api repos/ant-design/ant-design/contents/.github/CONTRIBUTING.md`.
- PR template — "Your pull requests will be merged after one of the collaborators approves"; feature/bugfix branch from `master`; 18 change-type checkboxes (incl. component style, a11y, i18n); Related Issues (`close #xxxx`); Background and Solution with screenshots/GIFs for UI changes; bilingual changelog table. `.github/PULL_REQUEST_TEMPLATE.md:1-51`.
- Workflows Security Guide required reading for GitHub Actions changes. `.github/CONTRIBUTING.md:9`.
- No CLA/DCO/AI policy found in repo files.

Learning value `[I]`: FDE-strong — large design system, component API/token/accessibility work. MLAI: none.

## mermaid-js/mermaid

`91,139★ | n=19 | median_h=205.9 | <24h=11%` — 2,040 open, pushed 2026-11-17, develop, MIT.

Facts: archived=false. Bots excluded=2. Range 1.3–610.1h. Default branch is `develop`, not master — PRs must target it.

Policy (citations):
- CONTRIBUTING.md is a stub pointing to `packages/mermaid/src/docs/community/contributing.md` (fetched). `CONTRIBUTING.md:1-3` — `gh api repos/mermaid-js/mermaid/contents/CONTRIBUTING.md`; full guide via `gh api repos/mermaid-js/mermaid/contents/packages/mermaid/src/docs/community/contributing.md`.
- Full guide — fork, Git-Flow-inspired branching, all work based on `develop`; branch names `[feature|bug|chore|docs]/[issue]_[desc]`; Vitest unit tests mandatory; `pnpm install`, `pnpm test`, `pnpm run build`, `pnpm run dev` (port 9000); docs must use `MERMAID_RELEASE_VERSION`.
- PR template — "Resolves #", read contributing guidelines, add unit/e2e tests, add docs, run `pnpm changeset` (features=`minor`, fixes=`patch`, prefix `feat:`/`fix:`/`chore:`). `.github/pull_request_template.md:1-18`.
- No CLA/DCO/AI policy found.

Learning value `[I]`: FDE — diagramming/rendering engine, SVG/layout, docs tooling. MLAI: none.

## colinhacks/zod

`44,341★ | n=21 | median_h=1988.7 | <24h=5%` — 128 open, pushed 2026-11-16, main, MIT.

Facts: archived=false. Bots excluded=3. Range 2.7–13183.1h (549 days). Slowest median by an order of magnitude. Inflated by a batch merge on 2026-08-25 and one 549-day outlier (PR #4004, created 2025-02-22, merged 2026-08-25) — genuine, not a data error. Treat as "maintainer merges in large batches", not per-PR neglect `[I]`.

Policy (citations):
- Open an issue before starting work; maintainers may redirect. `CONTRIBUTING.md:9` — `gh api repos/colinhacks/zod/contents/CONTRIBUTING.md`.
- Toolchain — Nub v0.8.3 (`curl .../install.sh | bash -s -- 0.8.3`), `nub install --frozen-lockfile`, `nub run build`, `nub run test`, `nub run test:watch`, `nub run --filter @zod/docs dev`, `nub run --filter @zod/resolution test:all`. `CONTRIBUTING.md:22-87`.
- Git hooks run tests before `git push`; run `nub run test` before PR. `CONTRIBUTING.md:89-93`.
- License — contributing agrees to MIT. `CONTRIBUTING.md:99-102`. Note: this is a license grant, not a CLA.
- No PR template in `.github/` (directory listing: only `scripts`, `workflows`). No DCO/AI policy found.

Learning value `[I]`: Type-level programming adjacent to FDE — TS types, schema/validation API design, declaration testing. MLAI: none, but closest thing here to "research-flavoured" type work `[I]`.

## type-challenges/type-challenges

`48,575★ | n=33 | median_h=24.3 | <24h=45%` — 33,349 open, pushed 2026-10-26, main, MIT.

Facts: archived=false. Bots excluded=21 (high bot share). Range 0.5–2182.3h. 33,349 open issues = effectively an exercise queue, not a bug tracker `[I]`.

Policy (citations):
- No CONTRIBUTING.md and no PR template — both paths return 404. `.github/` contains only `FUNDING.yml`, `ISSUE_TEMPLATE`, `workflows`. Commands: `gh api repos/type-challenges/type-challenges/contents/CONTRIBUTING.md`, `gh api repos/type-challenges/type-challenges/contents/.github/PULL_REQUEST_TEMPLATE.md`, `gh api repos/type-challenges/type-challenges/contents/.github`.
- No CLA/DCO/AI policy observable.

Learning value `[I]`: Pure TypeScript type-system training — conditional/inferred/generic types. Strongest "deliberate practice" for type skill, still FDE-adjacent rather than MLAI.

## typescript-cheatsheets/react

`47,094★ | n=32 | median_h=10.5 | <24h=62%` — 0 open, pushed 2026-09-09, main, MIT.

Facts: archived=false. Bots excluded=3. Range 0.1–2171.3h. Zero open issues — docs-only repo with a tight loop.

Policy (citations):
- CONTRIBUTING.md — cheatsheet style: simple, searchable, copy-paste-ready examples; 1–2 sentence explanations (longer in `details` tags); React + TypeScript only; TypeScript Playground links for examples >4 lines. `CONTRIBUTING.md:5-15` — `gh api repos/typescript-cheatsheets/react/contents/CONTRIBUTING.md`.
- Content lives in `/docs`; `/docs/basic` compiles into README; `/website` is a Docusaurus 2 site with Algolia search on Netlify. `CONTRIBUTING.md:17-23`.
- Toolchain — `yarn`, then `cd website && yarn start`. `CONTRIBUTING.md:25-31`.
- No PR template in `.github/` (only `workflows`). No CLA/DCO/AI policy found.

Learning value `[I]`: FDE — technical writing, Docusaurus site, React+TS patterns. MLAI: none.

---

## Method

Facts: `gh api repos/OWNER/REPO --jq '{full_name,stargazers_count,open_issues_count,archived,pushed_at,default_branch,license:.license.spdx_id}'`.

PR latency: `gh api "repos/OWNER/REPO/pulls?state=closed&sort=updated&direction=desc&per_page=100[&page=N]" --jq '.[] | select(.merged_at != null) | {n:.number,login:.user.login,aa:.author_association,c:.created_at,m:.merged_at}'`; paginated to 300 (page 5 for docusaurus). hours = `merged_at - created_at`; median and `<24h` computed over the filtered sample. Reproduce: `python3 compute.py` in the temp workspace.

Filter (house method, `targets/research-log.md`): keep only `aa=="CONTRIBUTOR"`; exclude bot logins (`/bot/i`), dependency/version bumps, and owners/members/collaborators. Note: `gh pr list --json authorAssociation` is not a valid field — REST `author_association` only.

Policy: `gh api repos/OWNER/REPO/contents/<PATH>` with base64 decode; 404 JSON is rejected (otherwise it decodes to garbage). CONTRIBUTING.md + `.github/PULL_REQUEST_TEMPLATE.md` (or lowercase variant) fetched per repo; external stubs (react-native, refine, ant-design, mermaid) were followed only where the doc was in-repo (mermaid). CLA/DCO, AI policy, invitation signals, linked-issue rules and toolchain commands extracted by keyword scan + targeted read.

## Gaps / caveats

- Docusaurus deviation: only 2 genuine community PRs in the first 300; paginated to page 5 (500 PRs) to reach n=15. Its median is on a deeper, older window than the others — not directly comparable `[I]`.
- Zod's median is batch-merge inflated (see repo note); the 549-day outlier is real but not representative of typical contributor wait.
- Four repos (zod, daisyui, type-challenges, typescript-cheatsheets/react) have no PR template — confirmed via `.github/` directory listing, not an absent fetch.
- Three repos (react-native, refine, ant-design) point to external contribution guides not fetched here; their policy facts come from in-repo stubs and PR templates only.
- `author_association=="CONTRIBUTOR"` is a GitHub label, not a guarantee of first-time status; "community PR" here means non-bot, non-owner contributor.
- Merge latency measures maintainer throughput, not time-to-first-review or time-to-merge-after-approval; a slow median can mean selective merging, not neglect `[I]`.
- All 10 repos are MIT, archived=false — no license or maintenance disqualifiers in the set.
