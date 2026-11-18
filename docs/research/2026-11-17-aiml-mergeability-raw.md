# 2026-11-17 — AI/ML repos — mergeability raw findings

Cluster: langchain-ai/deepagents, supermemoryai/supermemory,
bytedance/deer-flow. Plus vercel/ai as a POLICY RECAP only (no re-mining).

Read-only `gh api` calls as `stussysenik`. No clones, no posts, no code edits,
no changes to any campaign file other than this one. Raw page jsonl at
`/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/aiml-latency/`;
saved policy source text at `.../aiml-policy/`; compute script at
`.../aiml_compute.py`.

## Method

- Repo facts: `gh api repos/OWNER/REPO` (stars, open_issues, archived,
  pushed_at, default_branch, license).
- Merge latency: `gh api 'repos/OWNER/REPO/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=N'`,
  pages 1→3. Kept rows with `author_association == "CONTRIBUTOR"` only;
  excluded BOT/MEMBER/OWNER/COLLABORATOR/MANNEQUIN. Hours =
  `(merged_at - created_at)`; median and `pct_under_24h` (strict `< 24`)
  computed in `python3`. All three repos were paginated to page 3.
- **Bot-logIN exclusion:** in these repos `[bot]` accounts carry
  `author_association == "CONTRIBUTOR"`, so every login ending in `[bot]` was
  dropped. This is mandatory here; deepagents alone had 96 bot rows in 235
  merged rows.
- **Affiliation check [I]:** each remaining CONTRIBUTOR login was checked with
  `gh api users/<login>` for `company`/`bio` staff signals. Staff-affiliated
  accounts are reported as a secondary `TRUE_OUTSIDER` cut. This is a profile
  heuristic, not an association fact.
- `gh pr list --json authorAssociation` FAILS here; REST `author_association`
  only, as in `targets/research-log.md`.
- Policy: `CONTRIBUTING.md` + PR template via
  `gh api repos/OWNER/REPO/contents/<path>` (base64 decoded). Off-repo guides
  fetched by URL where the local file was only a pointer.
- vercel/ai numbers and policy are RECAP from `docs/vercel-ai-pr-conventions.md`
  and `docs/research/2026-11-17-vercel-ai-merged-prs-raw.md` — not re-mined.

## langchain-ai/deepagents

| stars | n (literal) | median_h | pct_under_24h |
|---|---|---|---|
| 31,369 | 50 | 2.02 | 74.0 (37/50) |

Repo facts: open_issues=247, archived=false, pushed=2026-11-17T22:41:05Z,
branch=main, license=MIT. Literal range 0.06–384.45h. 96 `[bot]` logins
dropped across 235 merged rows; pages 1–3 all read.

**Secondary cut (affiliation-filtered) [I]:** `TRUE_OUTSIDER` n=26,
median 13.27h, 65.4% <24h (17/26). Four profile-confirmed LangChain staff
accounts removed from the literal set: `maratlangchain` (company Langchain),
`ccurme` (bio Engineering @ LangChain), `jkennedyvz` (company @langchain-ai),
`thushanth-bengre-langchain` (company LangChain). The literal 2.02h is heavily
staff-skewed: the sub-15-minute merges are mostly `ccurme` and
`thushanth-bengre-langchain`; the fastest true outsiders are legitimate small
fixes (e.g. #7596 `linted` 0.08h, #7722 `eliornl` 0.11h). Report both figures;
never the literal alone.

Policy (cited): no in-repo `CONTRIBUTING.md`. PR template
`.github/PULL_REQUEST_TEMPLATE.md` (fetched via `gh api repos/langchain-ai/deepagents/contents/.github/PULL_REQUEST_TEMPLATE.md`):
title `type(scope): description`; one package per PR; external contributors
must not add deps or `uv.lock` without approval; "Large pasted AI descriptions
may be ignored or closed"; English only; points to
`https://docs.langchain.com/oss/python/contributing/overview`. That guide
(`Acceptable uses of LLMs`): AI assistants allowed **if every change is
verified** by the contributor; larger changes need a linked issue plus
maintainer approval/assignment; typos/small fixes exempt; low-effort or mass
automated PRs closed. No CLA/DCO found — workflow scan (`pr_lint.yml`,
`pr_lint_trailer.yml`, `block_fork_main_prs.yml`, `close_old_prs.yml`) shows no
cla/dco job [I]. Repo `AGENTS.md` (fetched) states test/lint/benchmark rules.

Learning value: **ML/AI-research-relevant** — README (fetched) describes a real
agent-harness surface: sub-agents, filesystem, context management, persistent
memory, skills, and LangSmith eval. [I] The transferable research skill is
agent-harness and eval work; many individual PRs are still glue/docs, so the
research content is surface-deep unless a contributor targets the agent/eval
modules deliberately.

Method/gaps: literal `CONTRIBUTOR` is the primary metric; outsider cut is a
profile-heuristic [I] and n=26 is moderate. [I] 4 of the 12 outsider logins are
repeat contributors (5, 5, 3, 2 PRs), so effective distinct outsiders ~12.

## supermemoryai/supermemory

| stars | n (literal) | median_h | pct_under_24h |
|---|---|---|---|
| 31,649 | 28 | 33.64 | 50.0 (14/28) |

Repo facts: open_issues=54, archived=false, pushed=2026-11-17T16:37:41Z,
branch=main, license=MIT. Literal range 0.44–396.12h. 2 `[bot]` logins
dropped; pages 1–3 read.

**Secondary cut (affiliation-filtered) [I]:** one account dominates —
`sohamd22` = 19 of 28 literal PRs (7 of them batched ~45h merges). Removing
the two profile-confirmed supermemory staff (`sohamd22`, `ishaanxgupta`,
both company "supermemory") gives `TRUE_OUTSIDER` n=8, median 10.52h, 62.5%
<24h (5/8). This n is too small for a confident median — label [I] and do not
rank on it.

Policy (cited): `CONTRIBUTING.md` (fetched via
`gh api repos/supermemoryai/supermemory/contents/CONTRIBUTING.md`): Bun ≥1.2.17
and Turbo monorepo; `bun run dev:local`; checks `bun run format-lint`,
`bun run check-types`, `bun run build`; invites `good first issue` and
`help wanted`; screenshots required for UI changes; one review required; MIT
license statement (no CLA/DCO) [I]. **No AI-use policy found** in the checked
files [I]. No PR template in `.github/` — only `workflows/` including
`claude-auto-fix-ci.yml` and `claude.yml` [I].

Learning value: **ML/AI-research-relevant** — structure (from CONTRIBUTING
and repo tree) includes `apps/memory-graph-playground`, `packages/tools`
(AI SDK / OpenAI / Voltagent / Mastra memory tools), `packages/memory-graph`,
`openai-sdk-python`, `agent-framework-python`. The memory-graph is a real
RAG/memory surface with an FDE-style visual playground. [I] Best fit here is
memory/RAG integration work; hedge on latency confidence because the outsider
sample is tiny.

Method/gaps: literal set is 68% one staff account, so the 33.64h median is
not representative of community throughput. Outsider cut n=8 is too small.

## bytedance/deer-flow

| stars | n (literal) | median_h | pct_under_24h |
|---|---|---|---|
| 85,448 | 187 | 25.47 | 44.9 (84/187) |

Repo facts: open_issues=1,126, archived=false, pushed=2026-11-17T14:02:31Z,
branch=main, license=MIT. Literal range 0.21–562.85h. 4 `[bot]` logins
dropped. `COLLABORATOR` authors (`AnnaSuSu`, `Totoro-qaq`) excluded by
association. No profile-affiliation exclusions identified, so `TRUE_OUTSIDER`
is identical to literal (n=187). Pages 1–3 read; n>15 already on page 1.

Policy (cited): `CONTRIBUTING.md` and `.github/pull_request_template.md`
(fetched via `gh api .../contents/CONTRIBUTING.md` and
`.../contents/.github/pull_request_template.md`).
- **Mandatory AI-assistance disclosure** — three fields: tools used / how
  used / a "human-read-and-responsibility" checkbox. "PRs that ignore it may
  be asked to fill it in before review."
- No CLA/DCO named; MIT by contributing [I].
- PR template: `Fixes #` (optional), Why, What changed; a **Surface area**
  checkbox list that includes **Agents / LangGraph** with a prompt-layer
  trust-level self-check (model-supplied / user-influenceable values kept on
  an untrusted, sanitized channel); Screenshots; Bug-fix verification
  red-first; Validation with exact commands —
  `cd backend && make lint && make test`;
  `cd frontend && pnpm format && pnpm lint && pnpm typecheck && BETTER_AUTH_SECRET=local-dev-secret pnpm build && make test`;
  E2E `cd frontend && make test-e2e`. Do not modify `CHANGELOG.md` /
  `CHANGELOG_zh.md`. Toolchain: Docker recommended, pnpm, uv, nginx;
  `make check`, `make install`, `make dev`.

Learning value: **ML/AI-research-relevant (strongest in cluster)** — the
Agents/LangGraph surface and the explicit prompt-layer trust-level check are a
genuine prompt-injection / agent-safety research surface. [I] A contribution
that exercises the untrusted-channel handling builds real agent-security
skill; the disclosure rule also makes it the most policy-explicit target for
AI-assisted work.

Method/gaps: large n but heavy repeat contributors (`hyeonsang010716` 18,
`yetuge` 9, `hata33` 9), so effective distinct outsiders are fewer than 187.
No affiliation signal found — the literal set is also the outsider set.

## vercel/ai — POLICY RECAP ONLY (no re-mining)

| stars | n | median_h | pct_under_24h |
|---|---|---|---|
| — | 30 | 32.8 | 30.0 (9/30) |

Source: `docs/vercel-ai-pr-conventions.md` and
`docs/research/2026-11-17-vercel-ai-merged-prs-raw.md` (read, not re-mined).

Policy recap (cited from those files): **every commit must be signed** or the
PR is non-mergeable; patch changes require a changeset; no CLA/DCO found; no
formal contributor AI-use policy (one voluntary disclosure in #24323); a
non-formal on-ramp where `pull request welcome` issues all have competing open
PRs. Learning value: FDE — the Vercel AI SDK is a TS provider-integration and
typing surface; the transferable skill is signed-commit/changeset hygiene, not
ML research.

## Cluster verdict

Raw literal latency ranks deepagents (2.02h) ≫ deer-flow (25.47h) ≈
vercel-ai (32.8h) ≈ supermemory (33.64h), but the fast head is misleading:
deepagents' 2.02h is staff/bot-skewed (true outsiders 13.27h) and supermemory's
33.64h is 19 of 28 PRs from one staff account (outsiders n=8, too small to
rank). [I] The strongest ML/AI-research targets are **bytedance/deer-flow**
(prompt-injection/agent-trust surface plus a mandatory AI-disclosure rule) and
**langchain-ai/deepagents** (agent-harness/eval surface), with
supermemoryai/supermemory a memory/RAG third choice on a thin outsider sample;
vercel/ai is the FDE-tier SDK-hygiene comparison, not an ML research target.
