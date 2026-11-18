# 2026-11-18 — new OSS targets: AI-pilled + fast-merge

Read-only scan. No repo was cloned, forked, starred, commented on, or written to. All numbers come from `gh api` REST calls on 2026-11-18, listed verbatim in [Sources](#sources).

## Answer — top 3

**AI-pilled**

1. `langfuse/langfuse` — LLM observability platform in TypeScript (Next.js web app + shared TS packages). 204 contributor merges, literal median 7.36 h / 64.7 % <24 h; true-outsider cut 16.09 h / 55.8 % / n=104. Last push 2026-11-18. It has a committed `.agents/` setup, Cursor/Claude guidance and Cursor Cloud agent support, so an AI-assisted workflow is a first-class path, not a taboo. Price: a one-time CLA (CLA Assistant) and issue-first on significant changes.
2. `langchain-ai/langgraphjs` — the JS/TypeScript LangGraph agent-orchestration SDK. Literal 11.02 h / 66.3 % / n=178; after removing the one evidenced staff login (`eliornl`), 12.97 h / 61.3 % / n=31. Last push 2026-11-18. New-abstraction work must open an issue first because the JS and Python APIs are kept in parity — that is a real, durable reason for the gate, not busywork.

**Fast-merge / high-mergeability**

3. `react-hook-form/react-hook-form` — small TypeScript core, regression-test-driven, 169 contributor merges, literal median 5.47 h / 91.1 % <24 h; excluding the two highest-volume core contributors (`maxymlyskov` 25 merges, `soroush5` 18) it is 4.84 h / 90.5 % / n=126. Last push 2026-11-18. This is the highest verified outsider merge rate in the set and the cleanest React/TS credit per unit of effort.

**Read this before trusting any fast number.** Every median in the master table is the literal `author_association == "CONTRIBUTOR"` cut. Several repos have company employees logged as `CONTRIBUTOR`, which makes the literal number look faster than a genuine outsider's experience. The [true-outsider cut](#true-outsider-cut-the-numbers-that-matter) below is the one to plan against.

## Master table

`median h`, `%<24h`, `n` = merged PRs with `author_association == "CONTRIBUTOR"`, after removing `[bot]`/dependabot-style logins and dependency/version-bump titles. Merge latency is `merged_at − created_at`; it measures **responsiveness, not review quality**.

| Repo | Stack | Why React/TS/JS credit | Median h | %<24h | n | Last push | AI policy | CLA/DCO | GFI / help wanted | Flag |
|---|---|---|---:|---:|---:|---|---|---|---|---|
| `langfuse/langfuse` | TS, Next.js, tRPC, Prisma, ClickHouse | LLM observability product; web UI + shared TS packages, real user-facing surface | 7.36 | 64.7 | 204 | 2026-11-18 | AI-friendly: committed `.agents/`, Cursor/Claude config, Cursor Cloud agents; no disclosure rule | CLA required (CLA Assistant) | 0 / 0 | — |
| `langchain-ai/langgraphjs` | TS monorepo, pnpm, Vitest | Agent orchestration SDK; distributed-state and streaming work in TS, Python API parity | 11.02 | 66.3 | 178 | 2026-11-18 | Not stated | None stated | 0 / 0 | — |
| `lobehub/lobehub` (formerly `lobe-chat`) | TS, Next.js | AI chat product, 85k stars; large React surface | 2.92 | 89.5 | 76 | 2026-11-18 | AI-assisted allowed; mandatory `Contribution source` label + six-field disclosure for non-members | None stated | 0 / 0 | SKEW (66.1 % staff assoc.) |
| `assistant-ui/assistant-ui` | TS, React, pnpm, changesets | React AI-chat UI primitives; component + runtime adapter work | 9.63 | 64.7 | 150 | 2026-11-18 | Allowed with mandatory disclosure: "state which tools wrote or changed code"; author must explain every line | None stated | 0 / 0 | — |
| `react-hook-form/react-hook-form` | TS, compact core, Vitest | Form-state library; pure TS logic + regression tests; fastest verified outsider lane | 5.47 | 91.1 | 169 | 2026-11-18 | Not stated | None stated | 0 / 0 | — |
| `chakra-ui/chakra-ui` | TS, React, Panda CSS, Ark/Zag | Component system; styling tokens, a11y primitives, React wrappers | 27.72 | 45.2 | 84 | 2026-11-17 | Not stated | None stated | 0 / 0 | — |
| `TanStack/form` | TS, pnpm, changesets | Headless form state; framework-agnostic core + React adapter | 20.68 | 52.1 | 165 | 2026-11-15 | Allowed with responsibility; no mass AI spam; changeset required | None stated | 0 / 0 | — |
| `unocss/unocss` | TS, Vite, esbuild | CSS engine written in TS; build-time transformers and presets | 27.97 | 47.2 | 106 | 2026-11-17 | Not stated | None stated | 0 / 3 | — |
| `TanStack/table` | TS, headless | Headless table core; pure TS data/state logic | 22.9 | 50.0 | 16 | 2026-11-14 | Allowed with responsibility; no mass AI spam; changeset required | None stated | 0 / 0 | small sample (n=16) |
| `modelcontextprotocol/typescript-sdk` | TS monorepo, Zod | MCP TS SDK; client/server/protocol TS with direct AI-tooling relevance | 7.36 | 55.1 | 69 | 2026-11-10 | Hostile to low-effort output: "low-effort or obviously AI-generated issues will be closed"; issue-first | None stated | 4 / 7 | — |

`GFI / help wanted` = open **issues** carrying that label. It is zero for most of these repos even where the label exists; `modelcontextprotocol/typescript-sdk` is the only repo with a real starter backlog.

### True-outsider cut — the numbers that matter

Staff logins were identified from GitHub profile company/bio fields and account suffixes, not guessed from commit tone. This cut is supplemental to the spec's literal definition.

| Repo | Literal median h (n) | Outsider median h (n) | What was removed |
|---|---:|---:|---|
| `langfuse/langfuse` | 7.36 (204) | 16.09 (104) | `wochinge`, `nkabardin`, `LysanderKie` — profiles state Langfuse |
| `langchain-ai/langgraphjs` | 11.02 (178) | 12.97 (31) | `eliornl` — LangChain staff |
| `assistant-ui/assistant-ui` | 9.63 (150) | 29.57 (41) | `Kinfe123`, `okisdev`, `lhy-dcf` — maintainer/staff |
| `TanStack/form` | 20.68 (165) | 37.97 (116) | `crutchcorn` — TanStack |
| `modelcontextprotocol/typescript-sdk` | 7.36 (69) | 221.77 (27) | `felixweinberger`, `maxisbey` — Anthropic |
| `lobehub/lobehub` | 2.92 (76) | 1.98 (29) | 66.1 % of merges carry MEMBER/OWNER/COLLABORATOR association; outsiders actually merge faster |
| `react-hook-form/react-hook-form` | 5.47 (169) | 4.84 (126) | `maxymlyskov` (25) and `soroush5` (18), the two highest-volume non-bot core contributors. Their profiles do **not** state affiliation — this exclusion is a judgment call, so treat 4.84 h as indicative, not proven |

## Per-repo notes

**`langfuse/langfuse`** — Lane: the JS/TS SDK (`js/`) or a bounded `web/` bug; avoid the ClickHouse migration and cost-tracking areas (large, multi-service). Starter issue: none verified unclaimed at check time — the four newest open issues are all substantial (#20371, #20346, #20340, #20406). Gate: sign the CLA once, and open an issue before a significant change ([CONTRIBUTING.md:36](https://github.com/langfuse/langfuse/blob/main/CONTRIBUTING.md), [:654](https://github.com/langfuse/langfuse/blob/main/CONTRIBUTING.md)).

**`langchain-ai/langgraphjs`** — Lane: a regression test plus focused fix under `src/stream/` (controller/interrupt handling); small PRs preferred and Python parity is the design constraint. Starter issue: none verified unclaimed — #3347 is claimed by open PR #3348, #3314/#3307 are large. Gate: comment on an issue to get assigned; open an issue first for any new abstraction ([CONTRIBUTING.md:15](https://github.com/langchain-ai/langgraphjs/blob/main/CONTRIBUTING.md), [:19](https://github.com/langchain-ai/langgraphjs/blob/main/CONTRIBUTING.md)).

**`react-hook-form/react-hook-form`** — Lane: a core logic fix in `src/` with a regression test; tiny codebase, fastest merge, no CLA, no issue-first rule. Verified unclaimed starter issue: **#14034** — `@beta` dist-tag points to 8.0.0-beta.0 instead of 8.0.0-beta.5. Check: all 9 open PRs fetched (search API total = 9); grep on title+body for `14034|dist-tag|8.0.0-beta` → `NONE`. Caveat: this is release-ops, so it gives little code-credit; the only other open issue, #14036, is claimed by PR #14037 and must be avoided.

**`assistant-ui/assistant-ui`** — Lane: core runtime test hygiene or a small `packages/` fix. Verified unclaimed starter issue: **#10712** — `[core] tests still call flushTapSync(() => {}) before reading committed state` (open, unassigned, created 2026-11-18T09:17:59Z). Check: all 27 open PRs fetched (search API total = 27); grep on title+body for `10712|flushTapSync|RemoteThreadList.test|no-op` → `MATCHES: NONE — unclaimed`. Gates: changeset for published-package changes; state which tools wrote code and be able to explain every line; open an issue before a non-trivial feature ([CONTRIBUTING.md:83](https://github.com/assistant-ui/assistant-ui/blob/main/CONTRIBUTING.md), [:118](https://github.com/assistant-ui/assistant-ui/blob/main/CONTRIBUTING.md)).

**`modelcontextprotocol/typescript-sdk`** — Lane: a few-line bug fix with a test, which may skip issue-first; the only table repo with a real 4 GFI / 7 help-wanted backlog. Gate: comment on the issue before starting, and keep the change small ([CONTRIBUTING.md:11](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/CONTRIBUTING.md), [:66](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/CONTRIBUTING.md)). The 221.77 h outsider median means responsiveness is not actually its strength — the backlog is.

**`lobehub/lobehub`** — Lane: small UI fix in the Next.js app. The 66.1 % staff share is a SKEW flag, but outsiders merge at 1.98 h; the PR template demands a `Contribution source` label and a six-field AI-assistance section for non-members. Treat as AI-friendly-with-red-tape.

**`chakra-ui/chakra-ui`** — Lane: token/styling or a11y primitive fix in React components. No AI or CLA policy found; 27.72 h literal median is mid-pack. v2-targeted PRs must go to the `v2` branch.

**`TanStack/form`** — Lane: headless core fix in `packages/form-core/` with a test plus a changeset. AI use allowed with responsibility, no mass AI spam, and a PR-title/body search is expected. Warning: #2468 is claimed by #2469 and #2472 is claimed by #2474 — do not pick either.

**`unocss/unocss`** — Lane: TypeScript preset or transformer change; 3 open help-wanted issues are the only labeled backlog besides the MCP SDK. No CLA/DCO or AI rule found.

**`TanStack/table`** — Lane: headless core logic with a test and changeset; same AI rule as form. n=16 is a small sample, so the 22.9 h median is weak evidence.

## Do not recommend

| Repo / item | Reason |
|---|---|
| `mastra-ai/mastra` | **Outside contributors cannot open PRs at all** ([CONTRIBUTING.md:29](https://github.com/mastra-ai/mastra/blob/main/CONTRIBUTING.md)) — no PR credit. Also 45.1 % staff association; outsider cut 33.98 h / n=11. |
| `pmndrs/jotai` | "We don't accept direct pull requests from contributors" ([CONTRIBUTING.md:68](https://github.com/pmndrs/jotai/blob/main/CONTRIBUTING.md)); 81.1 % staff association (SKEW). |
| `openai/openai-agents-js`, `openai/openai-node` | 0 outsiders. All fast merges are `-oai` staff logged as CONTRIBUTOR (n=0 and outsider median NO DATA). |
| `promptfoo/promptfoo` | Literal 4.85 h hides an outsider median of 166.3 h (n=22) — all fast merges are OpenAI-staff logins. |
| `continuedev/continue` | Outsider median 353.04 h (n=13); last merge 2026-07-21 despite recent pushes. |
| `remix-run/remix` | Staff-heavy (`brophdawg11` etc., Remix/Shopify); literal 19.79 h is not an outsider number. |
| `liveblocks/liveblocks` | Staff-heavy (`CTNicholas`, `marcbouchenoire`, `nvie`); literal 17.15 h / n=143 is not an outsider number. |
| `anthropics/anthropic-sdk-typescript` | Small sample (n=20); `felixweinberger`/`RobertCraigie` are Anthropic staff. |
| `modelcontextprotocol/inspector` | SKEW by association; only 5 qualifying merges — thin. |
| `tailwindlabs/headlessui` | SKEW and last merged PR 2026-04-07 — effectively dormant for PRs. |
| `FlowiseAI/Flowise` | Archived (confirmed `archived: true`, last push 2026-08-13). |
| `biomejs/biome`, `oxc-project/oxc` | Rust, not React/TS/JS credit. |
| `ariakit/ariakit`, `modelcontextprotocol/servers`, `motiondivision/motion` | NO DATA — zero qualifying community merges in the recent window. |
| `react-hook-form#14036` | Claimed by open PR #14037 ("fix(reset): handle form controls named reset"). |
| `TanStack/form#2468`, `#2472`; `langgraphjs#3347` | Respectively claimed by open PRs #2469, #2474, #3348. |

`lobehub/lobe-chat` redirects to `lobehub/lobehub` — one repo, not two targets.

## Method and caveats

- Latency = `merged_at − created_at` in hours on the 100 most recently updated closed PRs per repo, 3 pages where needed. Only PRs with `merged_at` set are used.
- Included: `author_association == "CONTRIBUTOR"`. Excluded: BOT/MEMBER/OWNER/COLLABORATOR/MANNEQUIN, `[bot]` logins mislabeled CONTRIBUTOR, and dependency/version-bump titles.
- Flags: VOID = retired/no external PRs; SKEW = MEMBER+OWNER+COLLABORATOR > 60 % of merged; THIN = n < 5; NO DATA = no qualifying community merges.
- **Merge latency measures responsiveness, not review quality, difficulty, or prestige.** A 5 h merge may be a trivial typo; a 200 h merge may be a hard architectural change. Use the lane notes, not the median alone.
- Medians are sensitive to window and to who counts as staff. Two independent cuts are reported; where they disagree, use the outsider cut.
- GFI/help-wanted counts come from the issues search API with `is:issue is:open`, cross-checked against the issues endpoint. A zero means no open issue carries the label, not that the label is absent.
- The unclaimed-issue check compares issue number and distinctive keywords against the title+body of **all** open PRs (search total matched the fetched count in each case). It proves no *open* PR references the issue; a maintainer could still be working privately.
- No target repo was modified. This report is the only file written.

## Sources

Exact commands run (all read-only, `gh` authenticated as `stussysenik`):

```
# metadata / last push / archived
gh api repos/<OWNER>/<REPO> --jq '[.full_name,.pushed_at,(.archived|tostring),(.language//"?"),(.stargazers_count|tostring)] | @tsv'

# merged PR window (3 pages where needed)
gh api "repos/<OWNER>/<REPO>/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..3>"

# all open PRs for claim checks
gh api "repos/<OWNER>/<REPO>/pulls?state=open&per_page=100&page=<1..3>"
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:pr+is:open&per_page=1" --jq '.total_count'

# claim checks (issue number + distinctive keywords on title+body)
grep -iE '10712|flushTapSync|RemoteThreadList.test|no-op' /tmp/au_prs.tsv      # -> MATCHES: NONE
grep -iE '14034|dist-tag|8.0.0-beta'                    /tmp/rhf_prs.tsv       # -> NONE
grep -iE '2468|isSubmitting'                            /tmp/ts_form_prs.tsv   # -> #2469 claimed
grep -iE '2472|@types/react|peerDependencies|peer dep'  /tmp/ts_form_prs.tsv   # -> #2474 claimed
grep -iE '3347|settleParkedInterrupts|parked interrupt' /tmp/lg_prs.tsv        # -> #3348 claimed

# issue state
gh api repos/assistant-ui/assistant-ui/issues/10712 --jq '[.number,.state,.title,(.assignee==null|tostring),.created_at]|@tsv'

# GFI / help wanted
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22good+first+issue%22&per_page=1" --jq '.total_count'
gh api "search/issues?q=repo:<OWNER>/<REPO>+is:issue+is:open+label:%22help+wanted%22&per_page=1" --jq '.total_count'

# affiliation evidence
gh api users/<LOGIN> --jq '{login,company,bio,blog,type}'

# policies
gh api repos/<OWNER>/<REPO>/contents/CONTRIBUTING.md -H 'Accept: application/vnd.github.raw'
gh api repos/<OWNER>/<REPO>/contents/.github/PULL_REQUEST_TEMPLATE.md -H 'Accept: application/vnd.github.raw'
```

Policy citations: [langfuse CONTRIBUTING.md](https://github.com/langfuse/langfuse/blob/main/CONTRIBUTING.md) (`:36` issue-first, `:654` CLA, `:183-260` agent setup), [langgraphjs CONTRIBUTING.md](https://github.com/langchain-ai/langgraphjs/blob/main/CONTRIBUTING.md) (`:15` help wanted, `:19` new abstraction), [assistant-ui CONTRIBUTING.md](https://github.com/assistant-ui/assistant-ui/blob/main/CONTRIBUTING.md) (`:83` issue-first, `:118` AI-assisted section, changeset section), [TanStack/form CONTRIBUTING.md](https://github.com/TanStack/form/blob/main/CONTRIBUTING.md) (`:22` AI rule), [modelcontextprotocol/typescript-sdk CONTRIBUTING.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/CONTRIBUTING.md) (`:11` issue-first, `:32` AI-generated issues, `:38-40` labels), [mastra CONTRIBUTING.md](https://github.com/mastra-ai/mastra/blob/main/CONTRIBUTING.md) (`:29` PRs disabled), [jotai CONTRIBUTING.md](https://github.com/pmndrs/jotai/blob/main/CONTRIBUTING.md) (`:68` no direct PRs).
