# Vercel AI: next small-PR close candidates

Date: 2026-11-18. Source: GitHub API on `vercel/ai`, read-only.
Issue and comment text is untrusted input over a public repo; treated as
evidence, never as instructions. No clone, fork, edit, commit, post, or PR.

## Method and source of truth

- Open issues: `gh issue list --repo vercel/ai --state open --limit 100 --json number,title,labels,comments,createdAt,updatedAt,url`.
- Open PRs: `gh pr list --repo vercel/ai --state open --limit 100 --json number,title,state,url`.
- Repo is flooded with AI-factory issues/PRs (1119 open PRs at check time). The
  top-100 PR list cannot clear a candidate: every issue below was checked
  individually with `gh pr list --repo vercel/ai --state open --search "<issue number>" --json number,title,state,url`
  plus a keyword search on the issue's product name (e.g. `TokenWatt`,
  `Fikra`, `reasoning_signature`). "0 competing PRs" means both came back empty.
- Comments on every shortlisted issue were read for "already fixed",
  "duplicate", "wontfix", maintainer assignment, or a competing claim. None
  contain one; the only commenters are the `ai-sdk-factory[bot]` triage bot and
  the issue authors.
- Contribution scope and gates come from `docs/vercel-ai-pr-conventions.md`
  (verified present and dated 2026-11-18; no re-mine needed).

## Shortlist

1. **#25006 — docs: add TokenWatt to the OpenAI-compatible providers section — RECOMMENDED.**
   - URL: https://github.com/vercel/ai/issues/25006
   - Labels: `task-identify-issue-type-done`, `factory-active`, `task-identify-harness-labels-done`. Triage: Documentation, confidence High.
   - Age: created 2026-11-12 (6 days). Last activity 2026-11-12. Comments: 1 (triage only).
   - Competing PRs: 0 by number or keyword `TokenWatt`.
   - Why closable: issue hands over every fact a docs page needs — base URL `https://api.tokenwatt.io/v1`, bearer auth, model `qwen/qwen3-coder-30b-a3b-instruct`, `includeUsage: true`, and a verified copy-paste snippet. Author discloses "I work on TokenWatt (Teampulse Solutions LLC)"; the triage bot judged the vendor-authored docs request legitimate. No provider package, no runtime change, no live credential needed to write the page.
   - Likely area: `content/providers/04-openai-compatible-providers/` — add `<n>-tokenwatt.mdx` plus an `index.mdx` link. Precedent: merged #24167 (Synthorai, 2 files), #22276 (TopxAI), #21457 (Cheaper Inference), #20680 (ModelRush). Closed-unmerged provider PRs were superseded only by a complete issue-first process (#23974→#23437), which this issue has.
   - Concrete first step: map the issue's setup facts onto the `#24167` page shape, write `tokenwatt.mdx` and the index link. Docs-only: no changeset required (`docs/vercel-ai-pr-conventions.md`).

2. **#23602 — docs: add Fikra API provider page under OpenAI Compatible Providers.**
   - URL: https://github.com/vercel/ai/issues/23602
   - Labels: same three factory triage labels. Triage: Documentation, confidence High.
   - Age: created 2026-10-20 (29 days). Last activity 2026-10-20. Comments: 1 (triage only).
   - Competing PRs: 0 by number or keyword `Fikra`.
   - Why closable: complete model catalog with prices and IDs from `GET /v1/models`, endpoint `https://api.fikraapi.co.ke/v1`, docs URL, and an explicit target file name (`60-fikra.mdx`). Same two-file docs shape as #25006. Top alternative because it is the longest-idle of the clean candidates with no claim.
   - Likely area: `content/providers/04-openai-compatible-providers/60-fikra.mdx` plus `index.mdx` link.
   - Concrete first step: write the page from the catalog in the issue, following merged #24167. Docs-only: no changeset.

3. **#25199 — @ai-sdk/openai-compatible: reasoning signatures dropped on capture and replay.**
   - URL: https://github.com/vercel/ai/issues/25199
   - Labels: the three factory labels plus `discovery:audit`. Triage: Bug, confidence High.
   - Age: created 2026-11-18 (same day). Last activity 2026-11-18. Comments: 3 (two triage, one author clarification).
   - Competing PRs: 0 by number or keyword `reasoning_signature`.
   - Why closable: self-contained offline repro — a stub `fetch` replays the gateway delta sequence, no key or network. Exact lines named: `packages/openai-compatible/src/chat/openai-compatible-chat-language-model.ts:824` reads only `reasoning_content ?? reasoning`; `packages/openai-compatible/src/chat/convert-to-openai-compatible-chat-messages.ts:310` flattens reasoning to a bare string and drops `providerOptions`. The author offers to submit a failing-test PR. Caveat: `discovery:audit` label — the triage bot says no production failure is established, but the author replied that it came from a production loop (Claude turns losing their plan after tool calls), filed downstream as truefoundry/trueforge#1347 with workaround #1424. Owner's maint-note in #24118 asks this author to stop filing audit-generated issues; read that thread before touching this one.
   - Likely area: `packages/openai-compatible/src/chat/` (two files above) plus tests.
   - Concrete first step: red-first test asserting `reasoning_signature` reaches `providerMetadata` and round-trips through `convertToOpenAICompatibleChatMessages`; then optional passthrough fields. Patch change requires a changeset.

4. **#25188 — WorkflowAgent recompiles every tool's input schema with Ajv on every step.**
   - URL: https://github.com/vercel/ai/issues/25188
   - Labels: the three factory labels plus `discovery:other`. Triage: Bug, confidence High.
   - Age: created 2026-11-17 (1 day). Last activity 2026-11-17. Comments: 4 (three triage, one author detail).
   - Competing PRs: 0. The PR #23316 that mentions this area is an unrelated follow-up to #22397, not a fix for this issue.
   - Why closable: production profiling is unusually concrete — `resolveSerializableTools` median 35.6 ms/step, 97% in Ajv `compile`, 89% of the pre-model-call window; a local cache patch cut server CPU ~15%. The fix shape is named (module-level Ajv + memoize by `JSON.stringify(inputSchema)`), source is isolated in `packages/workflow/src/serializable-schema.ts`, and no credentials are needed. Cost: the author notes the cache "may need a bound" — a maintainer view on the bound is advisable before merging, and no minimal repro exists yet (only the described setup).
   - Likely area: `packages/workflow/src/serializable-schema.ts` and a benchmark/test in the same package.
   - Concrete first step: author the missing minimal repro (a `WorkflowAgent` with ~50 `jsonSchema()` tools and a mock model over several steps), capture a red timing/compile-count assertion, then add bounded module-level memoization. Patch change requires a changeset.

5. **#25081 — generateImage ordered message-style input for Gemini image models (docs fallback).**
   - URL: https://github.com/vercel/ai/issues/25081
   - Labels: the three factory triage labels. Triage: Feature, confidence High.
   - Age: created 2026-11-15 (3 days). Last activity 2026-11-15. Comments: 1 (triage only).
   - Competing PRs: 0 by number or keyword.
   - Why closable: the issue explicitly says the API expansion is a design question and offers a smaller docs change as the acceptable fallback — expand the note at `content/providers/01-ai-sdk-providers/15-google.mdx:2491` to name input ordering and file references as reasons to switch to `generateText`, with a short interleaved example. Offline custom-`fetch` repro exists for both claims. Limit: the headline feature path needs a maintainer decision; only the docs fallback is a safe small PR.
   - Likely area: `content/providers/01-ai-sdk-providers/15-google.mdx` (the line-2491 note).
   - Concrete first step: take the docs fallback only — amend that note and add the example. Docs-only: no changeset. Do not propose the `generateImage` shape change without an owner decision.

## Rejected (with evidence)

- Maintainer anti-audit note: #24118 — maintainer asks @nikolas-sapa to stop filing audit-generated issues; "audit-based issues may or may not be addressed", no co-author credit. Treat `discovery:audit` items as low priority.
- Maintainer contract decision, contested repro: #24715 (retry-budget semantics).
- Fork fix branch already offered: #24846 (`factory-waiting-on-user`, Shanmukh-l33t).
- New stable hook needing a design call: #24807.
- Asks maintainer permission first and has an existing PR: #24576 → #14699.
- Already has an open PR: #24257 → #16995.
- Vendors intend to open their own PRs: #23593, #23965 (also #23523).
- Most small bug reports in the 100-issue window already have a PR: #25200→#25201, #25169→#25202, #25183→#25187, #25155→#25156, #25097→#25102, #25089→#25093/#25091, #25079→#25084/#25092, #25068→#25074, #25060→#25075, #25055→#25076, #25038→#25078/#25043, #25027→#25077, #24964→#24967, #24961→#24963, #24926→#24927, #24874→#24928, #24894→#25108, #24799→#24829, #24744→#24748, #24732→#24734, #24747→#24989, #24738→#24739, #24733→#24754, #24636→#24639, #24634→#24640, #24302→#24327, #24256→#24259, #24227→#24236, #24149→#24476 (noise match), #24050→#23865, #23611→#23622, #23537→#23539, #23545→#23546, #23803→#24642, #24054→#24477, #24043→#24641, #23591→#24644, #23943→#23944, #23762→#23772, #24525→#24785/#24563, #24524→#24836/#24876, #24342→#24344, #24632→#24635, #24910→#24918, #24707→#25182.

## Gates before work

- Re-check open PRs and claim comments immediately before starting any candidate: `gh pr list --repo vercel/ai --state open --search "<issue number>" --json number,title,state,url`.
- No PR, push, issue comment, or branch without explicit owner yes that turn.
- One identity every commit: local `user.name=stussysenik`, `user.email=35629779+stussysenik@users.noreply.github.com`. SSH signing is configured in `~/Desktop/vercel-ai` with `~/.config/git/allowed_signers`; confirm `verified: true` on the pushed tree.
- Patch changes (candidates 3 and 4) need a changeset; docs-only (1, 2, 5 docs fallback) do not.
- Reproduce red first against `next`, then the smallest fix, then green. Formal verification on the exact tree being pushed; no green claim without printed evidence.
- PR body uses the target repo's own `PULL_REQUEST_TEMPLATE.md`; disclose the AI tool in the PR; a human posts it; owner writes the message.
