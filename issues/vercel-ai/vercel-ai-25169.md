# vercel/ai #25169 — configurable transcription polling timeout for `@ai-sdk/revai`

Status: published 2026-11-18 as PR https://github.com/vercel/ai/pull/25202
against `vercel/ai` `main`, from fork `stussysenik/ai`, branch
`fix/revai-poll-timeout`, signed commit `095316ae0c` (`%G?` = G, GitHub
`verified: true` / `reason: valid`). PR open, MERGEABLE, un-merged.
Issue: https://github.com/vercel/ai/issues/25169 (unclaimed, no competing PR)
Clone `~/Desktop/vercel-ai` (shallow). Target PR conventions:
`docs/vercel-ai-pr-conventions.md`.

## Lane

The repo discourages verbatim fixes of others' issues, so the lane is our own
failing test/repro plus a focused fix, mirroring the merged Gladia #24573
polling-timeout pattern rather than copying an issue's proposed patch. Scope is
the `@ai-sdk/revai` half only; `@ai-sdk/fal` stays for its own change. The PR
body credits @abhiramshaji-cyber (report) and @gr2m (#24573 shape).

## The bug

`RevaiTranscriptionModel.doGenerate` polled with a hard-coded catalog timeout
(60000 ms for `machine`), so `TranscriptionJobPollingTimedOut` fired on long
audio even when the job finished later. No provider or per-call override.

## The fix

- `revai-transcription-model-options.ts`: shared `revaiPollingOptionsShape()`
  (`pollTimeoutMs`, positive int, nullish) spread into the options schema.
- `revai-provider.ts`: `pollTimeoutMs` provider setting, validated at creation
  with `InvalidArgumentError`, threaded into config.
- `revai-transcription-model.ts`: resolution order per-call → provider →
  catalog; error message now names the budget (`after ${timeoutMs} ms`).
- `revai-config.ts`, `revai-model-catalog.ts`: config field and catalog entry.
- `160-revai.mdx`: provider setting, per-call option, and a note that polling
  settings are not sent to the Rev.ai API.
- `.changeset/revai-poll-timeout.md`: patch changeset.

`pollTimeoutMs` is read only from a key allowlist in `getArgs`, so it never
enters the form-data `config` sent to the API (covered by a test).

## Evidence

- RED first: two tests failed only on the missing `after 20 ms` message suffix.
- GREEN: 6 new test declarations plus existing tests; 18/18 node and 18/18 edge.
- `pnpm --filter @ai-sdk/revai test`: 18/18 node and 18/18 edge, re-run on the
  pushed tree.
- `pnpm --filter @ai-sdk/revai build`: clean; standalone fetch-mocked repro
  resolved at 1.0 s after 1 poll with `...timed out after 200 ms`.
- `pnpm --filter @ai-sdk/revai type-check`: clean.
- `pnpm check`: clean (one long line wrapped by the formatter).
- `pnpm konsistent:validate` + `pnpm konsistent:check`: clean.
- `pnpm validate:docs`: clean (562 MDX files).
- `pnpm run-verifiers --paths <changed files>`: no applicable verifiers.
- `pnpm type-check:full`: fails only in `examples/nuxt-openai/*` (missing
  example deps from the filtered install), none in `packages/revai/*`. Package
  type-check is the relevant gate and passes.

## Publishing notes

Live E2E was blocked: no Rev.ai credentials on this machine, so a real job
running past 60 s could not be produced. The PR states this limit; the
deadline/precedence/validation/no-wire-leak behavior is covered through the
public `doGenerate` path with a mocked job endpoint plus unit tests.

The first push carried commit `1e4c062d5f`, authored/committed as `mx.zou
<itsmxzou@gmail.com>` from the machine's global git config. GitHub reported
`verified: false` / `reason: unknown_key`, a merge blocker for this repo's
signed-commit gate. Amended in place to author/committer `stussysenik
<35629779+stussysenik@users.noreply.github.com>` with the same tree
(`0e428fece0`), re-signed, force-pushed with lease, and re-checked:
GitHub `verified: true` / `reason: valid`. Lesson: set identity explicitly
before committing in this repo; the global config is another account's.

Two Vercel preview checks are `failure` with "Authorization required to
deploy" — standard for a first-time fork PR, not a code failure. Socket
Security passed; three Vercel review checks were pending at publish time.
