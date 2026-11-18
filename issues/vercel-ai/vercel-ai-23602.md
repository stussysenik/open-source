# vercel/ai #23602 — Fikra provider page

Status: published 2026-11-18 as PR https://github.com/vercel/ai/pull/25205
against `vercel/ai` `main`, from fork `stussysenik/ai`, branch
`docs/fikra-provider`, signed commit `74ff9d0` (`%G?` = G, GitHub
`verified: true` / `reason: valid`). PR open, MERGEABLE, un-merged.
Issue: https://github.com/vercel/ai/issues/23602 (unclaimed; 0 open PRs by
issue number and by `Fikra` keyword immediately before work started).
Clone `~/Desktop/vercel-ai`. Target PR conventions:
`docs/vercel-ai-pr-conventions.md`.

## Lane

Docs-only, one of the categories `CONTRIBUTING.md` welcomes without the
"fixing someone else's issue" caveat. The issue author (@dawn-pixellate)
supplied the endpoint, setup facts, and model list; no provider package, no
runtime code, no changeset. Precedents are merged #24167 (Synthorai page) and
#25204 (TokenWatt page), each one provider MDX plus one index link.

## Change

- `content/providers/04-openai-compatible-providers/44-fikra.mdx` — setup,
  provider instance (`createOpenAICompatible`, `name: 'fikra'`,
  `baseURL: 'https://api.fikraapi.co.ke/v1'`, `includeUsage: true`), model
  catalog, capability notes, and `generateText` / `streamText` examples.
- `index.mdx` — one index link between Cheaper Inference and Heroku. `44-`
  prefix because the issue's requested `60-fikra.mdx` collides with
  `60-synthorai.mdx` and would overlap the TokenWatt index hunk.

## Facts

- Fikra's public `GET /v1/models` catalog still carries every model family
  requested in the issue: `deepseek-v4.1-flash` (plus `deepseek-v4.1-flash-1017`
  and `-pinned`, `deepseek-v4-flash-0731` / `-pinned`, `deepseek-v4-pro-pinned`),
  `glm-5.3` / `glm-5.3-flash` / `glm-5.2`, `kimi-k3`, `step-5-preview`,
  `qwen3.8-27b` / `qwen3.8-max`, `mimo-v2.6-pro`,
  `nvidia-nemotron-3.5-super-vl`, `gemini-4-argon`.
- The issue's prices are dated 2026-10-19 and have drifted (live
  `deepseek-v4.1-flash` is $0.1875/$0.75, not $0.045/$0.09). The page lists
  IDs and points to the live catalog, model docs, and pricing page instead of
  hard-coding prices — the same durable shape as the merged TopxAI page.
- Capability claims are grounded in Fikra's endpoint docs, which list `tools`,
  `tool_choice`, and `response_format` as supported parameters and select
  reasoning through reasoning-tier models, not client-side flags. Bearer
  authentication is documented at `docs.fikraapi.co.ke/authentication`.

## Evidence

- Links: HTTP 200 for the site, dashboard, pricing, `docs.fikraapi.co.ke`
  authentication / models / endpoints pages, and the public model catalog.
  `GET /v1` root is 404 by design; `/v1/models` and the base URL used by the
  SDK are correct.
- `pnpm validate:docs` — 563 MDX files validated.
- `pnpm verify:model-capabilities-docs` — up to date.
- `pnpm konsistent:validate` — configuration valid; `pnpm konsistent:check` —
  3681 files, no violations.
- `npx ultracite fix` / `check` on both changed files — correct format, 0
  warnings and 0 errors.
- 4 TypeScript code blocks parsed via `ts.transpileModule` — 0 syntax errors.
- `pnpm run-verifiers --paths <changed files>` — no applicable verifiers.
- `git diff --check` — clean.

## Publishing notes

Body follows the target's own template and the #25204 precedent: Background,
Summary, Contributor Credit, Verification, Checklist, Related Issues. The
`Fixes #23602` closer sits in Related Issues, where the template asks for it.
Documentation box checked; tests and changeset boxes left unchecked as the
template directs for docs.

Live generation was not re-run: no Fikra API key exists on this machine. The
PR states that limit.
