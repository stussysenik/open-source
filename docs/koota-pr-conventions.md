# koota fix-PR conventions

What `pmndrs/koota` expects for a small core fix PR. Derived from primary
sources only: the 30 merged community PRs mined 2026-11-22, the repo's
`package.json` and workflows, and the PRs/issues cited below. Read before
editing our issue #324 fix PR. Our own rules live in `docs/process.md`.

Shape and depth mirror `docs/typegpu-pr-conventions.md`; every fact here is
koota evidence. Raw data: `docs/research/2026-11-22-koota-merged-prs-raw.md`.

Structural facts:

1. Target `canary`, not `main`. `main` is stale (last tip push 2026-08-25); the
   PR base moved at #251. #308's base is `canary`. #260, a core Or/Not fix,
   was closed and re-opened as #265 solely to change the base to `canary`.
2. No PR template, no `CONTRIBUTING.md`, no CLA, no Code of Conduct, no
   `SECURITY.md`. No required headings; bodies are free-form prose, 0–48 lines.
3. Merge method changed mid-history: 18 true merges through #158, then 12
   squashes from #181 onward, verified by parent counts on all 30 merge
   commits. Recent PRs are squashed. No rebase merges observed.
4. Merge actors: `krispya` 28/30, `ospira` 2/30 (#299, #284). One check gates
   CI: `test`. No lint, typecheck or CLA check appears in `gh pr checks`.
5. ISC license, 773 stars. `AGENTS.md` and `skills/koota` are in the repo.

## Hard gates (checked by the repo, not by taste)

1. `pnpm test` must pass. CI runs `pnpm install --frozen-lockfile`, `pnpm test`,
   `pnpm test:build` on Node 24 (`.github/workflows/pr-checks.yml`).
   gh pr checks 308 --repo pmndrs/koota   →   test  pass  52s
   #299 and #367 show the same single `test` check. Fork PRs do get CI here;
   no maintainer approval gate was observed.
2. `test:build` builds the bundle, generates tests from `dist`, and runs them —
   a second gate beyond the source suite (#281 reported 172 passed, 2 expected
   fail through this path).
3. `lint` (`oxlint .`), `typecheck` (recursive `tsc --noEmit`) and `format`
   (prettier with the repo's `.config/prettier` config) exist as scripts but
   are not gating checks on the sampled PRs. Run them anyway and report results.
4. Engines: node `>=24.11.0`, pnpm `>=11.0.0` (root `package.json`). Our local
   run used Node v24.13.1, inside that range.
5. Keep the diff to one concern. #267 was ready except for unrelated
   lockfile/package changes; the author closed it and re-opened a clean #269,
   which merged. A stray lockfile change is a merge blocker in practice.

## Title convention

1. No scoped conventional prefixes in the sample. Distribution over 30 merged
   titles: no prefix 13, emoji/other 6, `fix:` 7, `docs:` 2, `feat:` 1,
   `refactor:` 1. There is no `fix(core):` precedent — an earlier draft of our
   title used that form; prefer the unscoped shape below.
2. Three accepted shapes for a core fix:
   - `🐛 core: <lowercase cause> (#281, #299, #33, #21)` — closest analogue to
     our fix.
   - `fix: <Capitalized summary>` (#152, #116, #109, #32, #14).
   - plain imperative sentence case (#308 `Test that onQueryAdd sees trait
     data`, #284 `Finish the destroy cascade …`, #250 `prevent spurious
     useTrait re-render on mount`).
3. Recent maintainer-adjacent titles drop the prefix entirely. Merged titles
   do not carry issue numbers; keep `#324` in the body, not the title.
4. Recommended for our PR:

```
🐛 core: fix Or across bitmask generations
```

   Plain alternative: `fix: match Or across bitmask generations`.

## Body convention

1. A closer is optional, not required. Only 2/30 merged bodies had one: #189
   `Fixes #188` (the entire body) and #308 `Refs #248` (first line). 28/30 had
   none. `Closes` appears in no merged body, but #260 and #301 (both
   closed-unmerged) used `Closes`/`Fixes`, so a closer is accepted. Use
   `Fixes #324` as the first line; it is precedented and unambiguous.
2. Strongest accepted shape is root-cause-first, with a repro before the fix:
   repro → `### The problem` → `### The cause` → `### The fix` →
   `### Verification`. #281 (36 lines) and #284 (48 lines) are the models.
   #33 uses the shorter `### The problem` + `### Changes`.
3. Name the exact file and the wrong behavior. #281 names `createQueryHash`
   in `packages/core/src/query/utils/create-query-hash.ts` and the shared
   `sortBuf`; #284 names `destroyEntity` in
   `packages/core/src/entity/entity.ts` and cites test lines `:324`, `:348`.
   Our body should name `checkQuery` in
   `packages/core/src/query/utils/check-query.ts` and `checkQueryTracking`,
   and state that each generation ANDs its own `or` mask.
4. Give a runnable repro. #299, #281, #284, #250 and #33 all lead with a code
   block. Issue #324 already supplies a 40-trait repro; reuse it rather than
   describing the bug abstractly.
5. Length is not a gate. The sample runs from 0 lines (#8) to 48 (#284); #251
   merged at 7 paragraphs and 149 days. Write to the evidence, not a target.
6. No required checklist block and no mandatory AI line.

## AI contribution policy

No formal rule exists. No CONTRIBUTING.md, no PR template, no CLA, no AI
policy file. Primary source: the 30-merged-PR mine plus `gh api` over the repo
metadata.

What the repo does instead:

1. Disclosure is accepted with no fixed wording. #299 ends with "🤖 Generated
   with [Claude Code](https://claude.com/claude-code)" and merged in 5 days.
2. Honest verification gaps are accepted. #299 says vitest, tsc, oxlint and
   prettier were not run in that environment, and describes the reduced test
   harness it used instead. It still merged. State what was not run; never
   present a reduced harness as a full gate.
3. The project ships an official AI agent skill (`skills/koota`, README line
   11), and #251's maintainer wrote "I had the agent take a look and fixed
   some issues it found". Agent use is endorsed, not merely tolerated.
4. The one rejection tied to AI was about value, not tooling: #262 self-closed
   after maintainers flagged typo-sweep PRs as AI-generated spam. Our change
   is a behavioral core fix with a red-first test, not a typo sweep.
5. An AI line is optional. Include one only if an assistant was used, in the
   #299 style; it costs nothing and matches merged practice.

## Verification / evidence expectations

1. Red-first proof is the accepted pattern. #281: "without the source change
   fails on `expected [ 2 ] to deeply equal [ 3 ]`"; #301: "still fails on
   `canary` without the change (`expected undefined to be 2049`)". Our red is
   `AssertionError: expected [ 1069 ] to include 1067` — name it verbatim.
2. Exact pass counts and commands. #281 reports core 136 passed / 1 expected
   fail, `pnpm test` green across collections (23), core (136), react (36),
   plus `test:build` 172 passed / 2 expected fail. #299 reports "all 223 core
   tests pass" under its reduced harness. Our equivalent:
   `pnpm test` — core 515, collections 28, react 69, svelte 57; all exit 0 on
   Node v24.13.1.
3. Report the named test scope, not just a total: "14/14 Or-branch tests"
   is the green proof for our change; pair it with the full-suite counts.
4. `pnpm typecheck` and `pnpm lint` both exit 0 locally. They are not CI
   checks here, so label them as local evidence, not as passed remote gates.
5. State what was not run. #299's honesty was accepted; a false full-gate
   claim would not be. `gh pr checks <n>` should show `test pass` before any
   claim of green CI.

## Review dynamics

1. No maintainer submitted a review object on any of the 30 merges. The only
   two reviews in the whole sample are self-reviews by the author on #149 and
   #144. Discussion happens in issue comments. Do not read a zero-review state
   as "needs no review" — it is simply this repo's habit.
2. The maintainer engages in-thread, often with a design question before
   merging: #281 "I think there might be a simpler solution 🤔. I'm going to
   ponder it for a day." then "I did some slight tweaks and moved this to
   canary"; #152 misread the repro, corrected himself, then approved. Expect a
   substantive question and answer it with evidence.
3. Long waits are maintainer latency, not rejection. #251 sat 149 days; when
   asked "Is there anything holding back this PR?" krispya replied "No, I just
   got preoccupied and forgot to get back to this." #250 waited 16 days with
   only "Thanks for this! I'll review it this week." Nudge once after a week,
   not repeatedly.
4. A correct fix can die on process alone. #260 (Or/Not core fix) was closed
   "in favor of" #265, whose entire body was "Merge into canary rather than
   main" — and #265 merged 3 minutes after opening. Retarget first, then ask
   for review.
5. krispya is the merge actor on 28/30; ospira on 2 (#299, #284). Request
   krispya, with ospira as alternate. Do not self-close: no merged PR in the
   sample did, while #262 and #267 self-closed to be replaced.

## Merged-PR sample

| PR | author → actor | created → merged | shape | closer |
|---|---|---|---|---|
| [#308](https://github.com/pmndrs/koota/pull/308) | oyobbeb → krispya | 10/29 → 11/06 | prose + repro | `Refs #248` |
| [#299](https://github.com/pmndrs/koota/pull/299) | MaxFreedomPollard → ospira | 10/23 → 10/28 | prose + repro, AI line | none |
| [#284](https://github.com/pmndrs/koota/pull/284) | MaxFreedomPollard → ospira | 09/15 → 10/28 | problem / cause / fix | none |
| [#281](https://github.com/pmndrs/koota/pull/281) | MaxFreedomPollard → krispya | 09/07 → 09/08 | 4 named sections + verification | none |
| [#251](https://github.com/pmndrs/koota/pull/251) | michealparks → krispya | 04/07 → 09/04 | 3 paragraphs | none |
| [#269](https://github.com/pmndrs/koota/pull/269) | EduardF1 → krispya | 07/27 → 08/04 | 1 line (clean replacement) | none |
| [#250](https://github.com/pmndrs/koota/pull/250) | jkb0o → krispya | 03/24 → 04/09 | `### The problem` + repro | none |
| [#189](https://github.com/pmndrs/koota/pull/189) | mdirolf → krispya | 12/10 → 12/12 | closer only | `Fixes #188` |
| [#152](https://github.com/pmndrs/koota/pull/152) | iwoplaza → krispya | 08/10 → 08/10 | problem + Changes | none |
| [#33](https://github.com/pmndrs/koota/pull/33) | iwoplaza → krispya | 01/01 → 01/02 | problem + Changes | none |

Closest analogue to our PR is #281: same repo area (core query), same
outsider-author pattern, root-cause-first body, repro, red-first proof, exact
pass counts, merged in under a day.

## What separates accepted from churn-prone

Accepted unchanged:

1. Root cause named at file/function level with a runnable repro (#281, #284,
   #299, #33).
2. Red-first assertion plus exact commands and pass counts (#281, #301-style
   repro even on the closed PR).
3. One concern, no unrelated lockfile or formatting churn (#269 replaced #267
   for exactly this).
4. Correct base branch — `canary` (#260 → #265, which merged in 3 minutes).
5. House-shaped title and an in-thread answer to the maintainer's design
   question (#281, #152). Size is not the gate: #284 merged at 48 lines.

Churn-prone / fatal:

1. Wrong base — #260's correct Or/Not fix died and had to be re-opened as
   #265. This is the single closest failure mode to our PR.
2. Unrelated changes — #267 was "good to merge" once the lockfile churn was
   removed; it took a replacement PR.
3. Low-value AI sweeps — #262 self-closed after spam flags.
4. No repro or no red-first proof — the merged core fixes all had both; the
   one 7-line body (#251) was a feature PR, not a bugfix.
5. Long silence — #251 needed a public nudge after 149 days.

## Checklist for OUR #324 PR

Body skeleton (adjust counts only after watching the commands pass):

```md
🐛 core: fix Or across bitmask generations

Fixes #324

### The problem

`Or(A, B)` behaves like `A, B` when A and B were registered in different bitmask
generations. A world starts a new generation after about 31 traits; the static
`or` mask is kept per generation, and both `checkQuery`
(packages/core/src/query/utils/check-query.ts) and the static part of
`checkQueryTracking` test each generation on its own:

    if (or !== 0 && (entityMask & or) === 0) return false;

With A in generation 0 and B in generation 1, an entity with only A fails the
generation 1 check and one with only B fails the generation 0 check.

<the issue #324 40-trait repro, verbatim>

### The cause

Each generation ANDs its own `or` mask before the loop result is returned. An
entity needs a bit in every generation, so the per-generation check turns Or
into And. Both the populate path and the incremental path go through these
checks, so a query created over existing entities and a query that receives
entities later are both affected.

### The fix

A shared `matchesOrMasks` helper evaluates the static Or across all generations:
it tracks whether any generation has Or bits and whether any of them matched,
and fails after the loop only when Or bits existed and none matched. Wired into
all three query paths so populate and incremental behavior agree. Multiple
`Or(...)` modifiers in one generation keep their existing merged-mask behavior.

### Verification

Red first: the new test fails on canary with
`AssertionError: expected [ 1069 ] to include 1067`.
Green: 14/14 Or-branch tests pass with the change.

pnpm test — core 515, collections 28, react 69, svelte 57; exit 0
pnpm typecheck — exit 0 (local; not a CI check here)
pnpm lint — exit 0 (local; not a CI check here)
Node v24.13.1
```

Checklist:

1. Open against `canary`, never `main` — #260/#265 is the exact precedent for
   this bug class. Verify with `gh pr view <n> --json baseRefName`.
2. Title: `🐛 core: fix Or across bitmask generations`; no `(core)` scope, no
   `(#324)` suffix, no Capitalized summary after `core:`.
3. First line `Fixes #324`; mention the issue only there and in the repro.
4. Keep the repro verbatim from issue #324. Do not paraphrase the 40-trait
   setup — the generation split is the whole point.
5. Evidence: red assertion verbatim, then 14/14, then the four suite counts and
   the two local-only commands with their exit codes. State that `typecheck`
   and `lint` are not remote gates here.
6. Checks: only `test` will appear in `gh pr checks <n>`; wait for `test pass`
   before claiming green CI. No CLA gate.
7. Review: request krispya (28/30 merge actor), ospira as alternate. Expect a
   design question; answer with the issue repro and the red/green pair.
   Nudge once after a week. Do not self-close.
8. If an assistant was used, add the #299-style disclosure line at the end.
   Keep the diff to the three query paths plus tests — no lockfile, no format
   churn, no unrelated refactor.
