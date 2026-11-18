# vercel/ai #25006 — TokenWatt provider page

Status: published 2026-11-18 as PR https://github.com/vercel/ai/pull/25204
against `vercel/ai` `main`, from fork `stussysenik/ai`, branch
`docs/tokenwatt-provider`, signed commit `f94312c9` (`%G?` = G, GitHub
`verified: true` / `reason: valid`). PR open, MERGEABLE, un-merged.
Issue: https://github.com/vercel/ai/issues/25006 (unclaimed; 0 open PRs by
issue number and by `TokenWatt` keyword immediately before work started).
Clone `~/Desktop/vercel-ai`. Target PR conventions:
`docs/vercel-ai-pr-conventions.md`.

## Lane

Docs-only, one of the categories `CONTRIBUTING.md` welcomes without the
"fixing someone else's issue" caveat. The issue author is TokenWatt
(Teampulse Solutions LLC) and supplied every setup fact; no provider package,
no runtime code, no changeset. Precedent is merged #24167 (Synthorai page),
which added one provider MDX plus one index link and passed after verbatim
verification.

## Change

- `content/providers/04-openai-compatible-providers/70-tokenwatt.mdx` — setup,
  provider instance (`createOpenAICompatible`, `name: 'tokenwatt'`,
  `baseURL: 'https://api.tokenwatt.io/v1'`, `includeUsage: true`), model catalog
  note, and `generateText` / `streamText` examples with the issue's model ID.
- `index.mdx` — one index link. `70-` prefix because `65-meta.mdx` is the
  current highest.

## Evidence

- Links: HTTP 200 for the API page, status page, model catalog, and the
  `#ai-sdk` section.
- Catalog: `qwen/qwen3-coder-30b-a3b-instruct` present in the public catalog.
- `pnpm validate:docs` — 563 MDX files validated.
- `pnpm verify:model-capabilities-docs` — up to date.
- `pnpm konsistent:check` — 3681 files, no violations.
- `pnpm exec ultracite check` on both changed files — correct format, 0
  warnings and 0 errors.
- 25 TypeScript code blocks parsed via `ts.createSourceFile` — 0 syntax errors.
- `git diff --check` — clean.
- `pnpm run-verifiers --paths <changed files>` — no applicable verifiers.

## Publishing notes

Body follows the target's own template and the #24167 precedent: Background,
Summary, Contributor Credit, Verification, Checklist, Related Issues. The
`Fixes #25006` closer sits in Related Issues, where the template asks for it.
Documentation box checked; tests and changeset boxes left unchecked as the
template directs for docs.

Live generation was not re-run: the issue author verified both calls on
2026-11-12 with an API key and no key exists on this machine. The PR states
that limit. Two Vercel preview checks fail with "Authorization required to
deploy" — first-time fork authorization, not a code failure; three Vercel
review checks were pending at publish time.
