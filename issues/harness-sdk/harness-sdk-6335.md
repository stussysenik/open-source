# harness-sdk #6335 — TS AgentSkills lists skills in fetch-completion and locale order

Status: published 2026-11-24 as PR
https://github.com/strands-agents/harness-sdk/pull/6513 on owner yes — branch
`fix/skills-deterministic-order`, commit `c14ebb6`, base `main`. No issue comment
or review reply.
Issue: https://github.com/strands-agents/harness-sdk/issues/6335
Repo: `strands-agents/harness-sdk`, base `main` `4a7f065`. Clone
`~/Desktop/harness-sdk`, local identity `stussysenik`. Filed by
`strandly-the-agent` at `lizradway`'s request; `## Human Overview` in the issue
is intentionally blank per `team/AI_USAGE_POLICY.md`. Labels: `bug`,
`area-devx`, `typescript`, `area-skills`.

## Root cause

Two sources of nondeterminism in
`strands-ts/src/vended-plugins/skills/agent-skills.ts`:

1. `_resolveSkills` inserts each URL skill into `resolved` inside the `fromUrl`
   `.then`, so listing order follows network completion, and URL skills always
   come after every `Skill` instance regardless of configuration order.
2. Parent-directory entries are sorted with `String.prototype.localeCompare`,
   whose collation depends on the process locale.

Both feed `<available_skills>` in the system prompt, so the prompt differs
between process starts and defeats prompt caching.

## Repro

Two assertion tests in
`strands-ts/src/vended-plugins/skills/__tests__/agent-skills.test.node.ts`:

- URL order: `fetch` returns deferred `text()` promises released in reverse of
  source order (`charlie, bravo, alpha`) through `setTimeout(resolve, 0)`;
  expects `alpha, local, bravo, charlie`
- Directory order: `localeCompare` is spied to invert code-unit order; expects
  `aardvark, data-viz, pdf-tools, zebra`

RED before fix: URL case produced `local, charlie, bravo, alpha` (completion
order, local first), directory case produced the reversed list.

`setImmediate` was replaced with `setTimeout(resolve, 0)` because the repo's
eslint config flags it as `no-undef`.

## Fix

`_resolveSkills` (44 insertions / 21 deletions including the test):

- allocate one `slots` entry per source, in source order
- a URL fills its own slot when its fetch settles; failures leave the slot empty
- after `Promise.all`, insert all filled slots into `resolved` in source order,
  emitting the duplicate-name warnings there
- parent-directory sort changed from `a.name.localeCompare(b.name)` to a
  code-unit comparison (`a.name < b.name ? -1 : a.name > b.name ? 1 : 0`)

Deferring insertion into a microtask is safe: every `_skills` reader awaits
`_ready` — `getAvailableSkills:169`, `initAgent:138`, and the hook at `:148`.

## Gates on the exact tree

- full test file 41/41
- `npm test` — 7066 passed / 8 skipped (7074)
- `npm run type-check` — exit 0
- `npm run lint` — exit 0
- `npm run format:check` — exit 0 (Prettier applied to both touched files)

## Publishing

Blocked on explicit owner yes in the publishing turn. On yes: create
`stussysenik/harness-sdk` fork, push `fix/skills-deterministic-order` and read the
tip back, open PR against `main` using the target template. Leave `## Human
Overview` for the human — never fill it (AI policy). Title shape from mined
conventions: `fix(skills): order sources deterministically`. Conventions:
`docs/harness-sdk-conventions.md`; verbatim evidence:
`docs/research/2026-11-24-harness-sdk-merged-prs.md`.
