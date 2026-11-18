# TypeGPU fix-PR conventions

What `software-mansion/TypeGPU` expects for a small fix PR. Derived from primary
sources only: `CONTRIBUTING.md` @ `main`, `.github/workflows/*.yml`, root
`package.json` scripts, and the PRs/issues cited below. Read before editing our
issue #3251 fix PR. Our own rules live in `docs/process.md`.

Shape and depth mirror `docs/storybook-pr-conventions.md`; every fact here is
TypeGPU evidence.

Structural facts:

1. No PR template. `.github/` holds only `FUNDING.yml`, `dependabot.yml`,
   `workflows/` (`gh api repos/software-mansion/TypeGPU/contents/.github`).
   `.github/PULL_REQUEST_TEMPLATE.md` and lowercase variant return empty.
2. No CLA gate found. No CLA workflow in `.github/workflows`, no CLA check in
   `gh pr checks 3378 --repo software-mansion/TypeGPU` or `gh pr checks 3252`.
3. No required headings. Bodies are free-form prose; headings are optional.
4. Merge method is squash everywhere, including releases — tags point at
   1-parent Continuous-Releases bump commits (e.g. `v0.12.10` → `(#3328)`);
   no merge or rebase merges observed anywhere in the sample (2026-11-17 mine).

## Hard gates (checked by the repo, not by taste)

1. `pnpm test` must pass — `CONTRIBUTING.md` § Development, step 5. The script is
   types + style + unit-and-attest + built-unit-and-attest + circular-deps
   (root `package.json:25`, `gh api repos/software-mansion/TypeGPU/contents/package.json`).
2. `test:style` = `oxlint -c oxlint.config.ts --max-warnings=0 --type-aware` +
   prettier (`.astro`) + `oxfmt --check` (`package.json:28`). `test:types` runs
   recursive tsc (`package.json:27`).
3. `test:circular-deps` = `pnpm dpdm -T --exit-code circular:1 packages/**/src/index.ts …`
   (`package.json:26`). Workflow `Test style, types and circular deps` job
   `build-and-test` runs `pnpm test:style && pnpm test:types && pnpm run test:circular-deps`
   (`.github/workflows/test-misc.yml:1,37`). Both failed #3251 attempts tripped
   this gate and fixed it in later commits: #3302 (pullfrog finding 2026-10-31,
   fix `ab3466e`), #3323 (pullfrog finding 2026-11-06, fix `5835125`).
4. Unit tests run as `pnpm vitest run --project='!browser' packages/typegpu`
   (`package.json:30`; used verbatim in #3323 body). Browser/GPU are separate
   workflows: `test-gpu.yml`, `test-docs.yml`, `test-built-unit.yml`,
   `resolution-time.yml`, `treeshake-test.yml`, `pkg-pr.yml`, `pullfrog.yml`.
5. CI checks observed on merged [#3378](https://github.com/software-mansion/TypeGPU/pull/3378):
   `Continuous Releases`, `build-and-publish`, `build-and-test` (5 jobs),
   `pullfrog`, `resolution-time`, `treeshake-test` (`gh pr checks 3378`).
6. A human approval is the norm. 26/27 recent community merges had ≥1 human
   APPROVED (17/27 ≥2 distinct approvers); iwoplaza merges nearly all of them.
   Exception observed 2026-11-17: #3265 merged with zero human approvals
   (Copilot COMMENT only + an "Looks good!" issue comment). Treat the human
   approval as required; expect the long tail — 6/27 waited ≥14 d, driven by
   reviewer latency, not size. Source: 2026-11-17 merged-PR mine
   (`docs/research/2026-11-17-typegpu-merged-prs-raw.md`).

## Title convention

1. Conventional-commit prefix + colon + space + **Capitalized** sentence-case
   summary. Prefixes observed in merged titles: `fix` (16/27), `feat` (5/27),
   `chore` (2/27), `docs`, `perf`, `dev` (#2746, `dev: add fast-unit test
   scripts …`). `impr` is TypeGPU's own "improvement" prefix. One merged title
   carried no prefix at all: #2470 `@typegpu/geometry Improve line rendering
   APIs`.
2. Scope in parentheses between prefix and colon, no space after prefix:
   `fix(@typegpu/react): Always call \`use\` …` (#3378),
   `fix(tgpu-gen): Sort structs …` (#3317), `chore(@typegpu/prune): Add a build`
   (#3355), `feat(unplugin-typegpu): …` (#3009). Scoped packages use `@typegpu/x`,
   tools use a bare name (`tgpu-gen`, `unplugin-typegpu`).
3. No issue number in the title — as a rule, not a law. One merged title
   carried one: #3168 `feat(@typegpu/sdf): … (#3063)`. Both failed #3251
   attempts deviated: [#3302](https://github.com/software-mansion/TypeGPU/pull/3302)
   used a lowercase summary, [#3323](https://github.com/software-mansion/TypeGPU/pull/3323)
   appended ` (#3251)`.
4. Issue titles follow the same shape: [#3251](https://github.com/software-mansion/TypeGPU/issues/3251)
   `fix: Array to array conversion`, [#2521](https://github.com/software-mansion/TypeGPU/issues/2521)
   `fix: Array casts`.
5. Commit messages: Conventional Commit recommended, not required
   (`CONTRIBUTING.md` § Development, step 4).

## Body convention

1. First line is usually the issue closer: `Fixes #3353 ` (#3378),
   `Closes #2708  ` (#3307), `Closes #3250` (#3252). Both `Fixes` and `Closes`
   appear; `Closes` dominates community fix PRs.
2. Inline-at-end is also accepted: `… Closes #3304.` (#3309), `… Closes #3308.`
   (#3310), `Fixes #3316` as last line (#3317). Placement is not enforced.
3. Small-fix shape (community): closer → root cause in prose (what the code does
   wrong, with a concrete snippet) → what changed → `## Changes` bullets →
   `## Testing` with counts and red-first proof → scope note → AI line.
   Examples: [#3252](https://github.com/software-mansion/TypeGPU/pull/3252),
   [#3317](https://github.com/software-mansion/TypeGPU/pull/3317),
   [#3275](https://github.com/software-mansion/TypeGPU/pull/3275).
4. Maintainer PRs use evidence headings: `## Empirical check` + results table,
   `## Test`, `## Side note (not changed here)` (#3322); `Changes:` bullet list
   plus a size deltas paragraph (#3371). Copy the headings, not the length.
5. Length: 1 sentence (#3297) to ~38 lines (#3252, #3322). Typical fix body is
   10–25 lines. No fixed length, no checklist block.
6. AI disclosure is customary but not gated: `Note: I used Claude Code while
   working on this.` (#3252, merged). #3323 and #3302 used no AI line and still
   passed bots; their problem was review, not prose.
7. Ask for review explicitly. `CONTRIBUTING.md` also asks contributors to enable
   "Allow edits from maintainers".

## AI contribution policy

No formal rule exists. `CONTRIBUTING.md` says nothing about AI and `.github/`
has no policy file, PR template or CLA check. Primary source: grep over
`CONTRIBUTING.md`, `README.md` and `.github/` in the clone at `4faaec9`.

What the repo does instead:

1. AI use is disclosed in the body, with no fixed wording. Merged examples:
   #3252 "Note: I used Claude Code while working on this."; #2304 "This
   contribution was developed with AI assistance (Claude Code)."; #2996 a
   Claude Code badge; #3200 "Code, tests and prose are AI-assisted (GPT-6.1
   Sol, openai-codex/gpt-6.1-sol)."; #3204 "Claude is a coauthor because I
   asked it to split my changes into a stack of 3". Each was approved by
   iwoplaza, cieplypolar or aleksanderkatan.
2. Disclosure is not mandatory: #3302 and #3323 used no AI line and reached
   bot-clean reviews. Their problem was review, not prose.
3. The repo runs AI in its own CI: `.github/workflows/pullfrog.yml` runs
   `pullfrog/pullfrog@v0` with Anthropic, OpenAI, Google, xAI, DeepSeek and
   OpenCode keys, including `CLAUDE_CODE_OAUTH_TOKEN`. Copilot also reviews.
   pullfrog posted an "Implement a fix" link on issue #3251, so AI fixes are
   actively solicited.
4. Bots COMMENT; they do not approve. Every PR above still needed a human
   APPROVED review (`gh api repos/software-mansion/TypeGPU/pulls/<n>/reviews`).

Our line "Note: I used an AI coding assistant (OpenCode) while working on
this." matches #3252. Keep it.

## Verification / evidence expectations

1. Name the exact tests and pass counts: `33 tests` (#3317), `32 tests` (#3275),
   `3704 passed and 2 skipped (310 files)` (#3252), `206 files, 3087 tests
   passed` (#3323).
2. Red-first proof is the strongest pattern. `Without the gen.mjs change, the
   new test fails with Error: Unknown data type: Cell` (#3317); `On main the
   WGSL assertion fails … With the change, vitest run --project=!browser gives
   3704 passed` (#3252).
3. Name commands: `vitest run --project=!browser`, `tsc -p
   packages/typegpu/tsconfig.json`, `pnpm --filter typegpu run test:types`,
   `oxlint`, `oxfmt --check`, `pnpm test:circular-deps` (#3252, #3317, #3323).
4. State what was NOT run: `I didn't run the browser project or the built-package
   tests.` (#3252); the Windows 20-preexisting-failures note in #3302.
5. Bots review within minutes of opening (Copilot at +9s, pullfrog at +3m53s on
   #3317; reviews API). Answer each finding in-thread with a fix SHA — the
   author of #3323 did this repeatedly (`4f0a1c7`, `e2274bd`, `36d7714`,
   `5835125`) and got a clean CI each time.

## Review dynamics — why #3251 stayed open (key finding)

1. 2026-05-20: [#2521](https://github.com/software-mansion/TypeGPU/issues/2521)
   opened by aleksanderkatan (duplicate root cause). Still open, 0 comments.
2. 2026-10-21 11:36: #3251 opened by aleksanderkatan; pullfrog bot at 11:38
   calls it a possible duplicate of #2521.
3. 2026-10-31 21:02: #3302 opened by DevShoaib78 — **convert** arrays. Reviews
   are bots only (pullfrog cycle finding, two Copilot findings).
4. 2026-11-05 11:05:40: iwoplaza on #3251: **"We want to throw in this case"**
   (`gh api repos/software-mansion/TypeGPU/issues/3251/comments`).
5. 2026-11-05 11:06:50: iwoplaza closes #3302 — closing actor confirmed by
   timeline `closed` event. His comment: "Hi! Thanks for the contribution.
   However, the issue wasn't complete, we didn't decide what to do in the case
   brought up in the example. We decided we'd like to throw an error when
   encountering a case where converting an array into another array type would
   be necessary."
6. 2026-11-05 12:06:16: #3323 opened by Emreceyhnn — **throw** on incompatible
   array types, explicitly citing iwoplaza's decision. iwoplaza was
   auto-mentioned/subscribed at 12:06:18 but never submitted a review.
7. 2026-11-05 → 11-07: bots only on #3323 — Copilot (3 findings: implicit-pointer
   alias, fixed-target assignment, `@location` elements) and pullfrog (cycle via
   `texture.ts`). Author fixed all and replied with pass counts.
   `gh api repos/software-mansion/TypeGPU/pulls/3323/reviews` shows **no human
   reviews**; the timeline has no human `reviewed` event.
8. 2026-11-13 00:53:59: #3323 **closed by its own author** (Emreceyhnn), ~8 days
   after opening, with zero human maintainer review and no merge. Timeline
   `closed` actor = Emreceyhnn (`gh api repos/software-mansion/TypeGPU/issues/3323/timeline`).
9. As of this research both #3251 and #2521 remain open. The right approach
   existed, passed CI and was documented in #3323; it died from lack of human
   review plus self-close, not from a technical defect.

## Review loop mechanics (learned on #3389, 2026-11-18)

Bots drive the loop; humans decide the outcome. Four facts about the loop:

1. A finding can be **corrected in a reply**. pullfrog's first pass flagged a
   problem that was already fixed; the real finding was a later reply
   (`in_reply_to_id` set, no new review event). Enumerate
   `pulls/{n}/comments` sorted newest-first after every push, and resolve the
   owner's permalink (`#discussion_r<id>`) with `pulls/comments/<id>`.
2. `gh pr view --json reviews` shows **no** body for a corrected reply. Reading
   only review bodies misses work.
3. A bot's "no blocking issues" is not progress toward merge. `iwoplaza`,
   `reczkok` and `aleksanderkatan` are the merge actors; #3307 took 14 days and
   merged only after iwoplaza and two others reviewed. A PR with zero human
   reviews is pending, not close.
4. Bots re-review on every push, so pushing resets the visible state to
   "fresh bot comments" while human review stays at zero. Push only when the
   commit closes a real thread.
5. **CI never runs on a fork PR until a maintainer approves it.** Every job
   reports `completed/action_required` (`gh run list --branch <b>`), and
   `gh pr checks` shows only `pullfrog pass`, which is a bot app, not CI.
   #3307 shows the sequence: `action_required` → approval → `success`. Never
   describe a fork PR as CI-green; say "full gate list reproduced locally on
   `<sha>`; remote workflows await approval".

## Merged-PR sample

| PR | author → approver | created → merged | shape | closer |
|---|---|---|---|---|
| [#3378](https://github.com/software-mansion/TypeGPU/pull/3378) | mishablablabla → iwoplaza | 11-13 → 11-13 | 3 prose paragraphs | `Fixes #3353` first |
| [#3317](https://github.com/software-mansion/TypeGPU/pull/3317) | RaphaelFakhri → cieplypolar, iwoplaza | 11-03 → 11-04 | `## Changes`, `## Testing` | `Fixes #3316` last |
| [#3275](https://github.com/software-mansion/TypeGPU/pull/3275) | RaphaelFakhri → (bots + merge) | 10-25 → 10-26 | `## Changes`, `## Testing` | `Fixes #3274` last |
| [#3252](https://github.com/software-mansion/TypeGPU/pull/3252) | bercedev → cieplypolar, iwoplaza | 10-21 → 10-26 | prose, bullets, `Tests:`, AI line | `Closes #3250` first |
| [#3307](https://github.com/software-mansion/TypeGPU/pull/3307) | Aquel32 → iwoplaza, aleksanderkatan, reczkok | 11-02 → 11-16 | 3 bullets | `Closes #2708` first |
| [#3309](https://github.com/software-mansion/TypeGPU/pull/3309) | reczkok → maintainer | 11-03 → 11-05 | 1 paragraph | `Closes #3304` inline |
| [#3310](https://github.com/software-mansion/TypeGPU/pull/3310) | reczkok → maintainer | 11-03 → 11-06 | 1 paragraph | `Closes #3308` inline |
| [#3322](https://github.com/software-mansion/TypeGPU/pull/3322) | iwoplaza → self | 11-05 → 11-05 | `## Empirical check` table, `## Test` | none |
| [#3356](https://github.com/software-mansion/TypeGPU/pull/3356) | reczkok → self | 11-10 → 11-10 | 2 paragraphs | none |
| [#3297](https://github.com/software-mansion/TypeGPU/pull/3297) | iwoplaza → self | 10-30 → 11-05 | 1 sentence | none |

Community fixes get a human approval; the closest analogue to our PR is #3252
(same repo area, same author-outsider pattern, AI disclosure, red-first proof).

## What separates accepted from churn-prone

Accepted unchanged:

1. Root cause first, with the bad generated WGSL or the failing assertion named
   (#3317, #3252, #3323).
2. Red-first test plus exact pass counts and commands (#3317, #3252).
3. Every bot finding answered with a fix commit in-thread (#3323); circular-deps
   fixed before merge (#3302 `ab3466e`, #3323 `5835125`).
4. House title shape and an explicit human review request (#3252, #3317).
5. Size is not the gate: #3307 merged at +239/−9, #3323 reached "No new issues
   found" at +370/−119. Both closed #3251 attempts failed on the decision and
   on missing human review, not on line count. Explain a large move in a scope
   note instead of shrinking it (#3371 reports size deltas; #3322 has a side
   note).

Churn-prone / fatal:

1. Wrong decision: #3302 converted arrays; maintainer wanted a throw (#3251
   comment, #3302 close comment). This killed the first attempt regardless of
   its 8 tests and real-WebGPU verification.
2. Right decision but no human review: #3323 followed the stated decision and
   passed CI, yet closed itself after 8 days of bot-only review.
3. Title deviations (#3302 lowercase; #3323 appended `#3251`).
4. No red-first proof or no scope note — both present in the accepted #3252.

## Evidence from merged community PRs (mined 2026-11-17)

27 merged community PRs inspected (author ≠ org member/bot; `vende11s`
excluded as SM work per bio; raw report:
`docs/research/2026-11-17-typegpu-merged-prs-raw.md`). 417 PRs merged since
2026-05-21 — community volume is real but small.

- **Squash everywhere**, releases included (`v0.12.10` → 1-parent `(#3328)`).
- **26/27 had ≥1 human APPROVED** (17/27 ≥2 distinct approvers); iwoplaza was
  the merge actor on 24/27. #3265 (2026-10-23) merged with zero human reviews.
- **CHANGES_REQUESTED is not a hard block.** #3168: cieplypolar CR'd with
  inline `suggestion` blocks, author disagreed (zero-angle gradient), fixed
  everything else, aleksanderkatan and iwoplaza APPROVED, merged — cieplypolar
  never re-approved. #3307: held by a maintainer's own "Let's wait with this a
  bit, we accidentally introduced some weird behavior" + snapshot mismatches;
  resolved in 14 d.
- **Small single-purpose PRs merge in <1 d** when unblocked: #3142 `fix:
  support for-of over by-value array arguments` (0.2 d), #2558 (0.3 d), #3265
  (0.5 d), #2996 red-first body (0.8 d), #2746 `dev:` prefix (1.0 d).
- **Median open ≈ 3.0 d**; the long tail is maintainer latency, not size —
  #2691 +436/-0 open 119 d (merged by aleksanderkatan), #2933 80.6 d
  (conflicts), #2622 62.1 d, #2907 39.5 d, #2470 39.6 d, #2964 30.3 d.
  6/27 waited ≥14 d. Size is no blocker (#3168 +263/-1, #2470 +271/-150).
- **Merged-title distribution**: fix 16, feat 5, chore 2, docs 1, perf 1, dev 1
  (#2746), one no-prefix (#2470). Issue refs in titles happen (#3168 `(#3063)`).
- **Bots review within minutes** (Copilot +2–9 m, pullfrog +3–34 m), COMMENT
  forever, never gate. Answer with a fix SHA in-thread; bots then stop.
- **Maintainers pause community PRs during their own regressions** (#3307
  hold). Don't take a hold as rejection; wait or nudge once.
- **Maintainers amend/can-edit**: CONTRIBUTING asks for "Allow edits from
  maintainers"; keep it on.
- **Fastest accepted shape**: root-cause-first body + `Closes|Fixes #N` on the
  closer line + exact commands and pass counts + red-first proof (#2996,
  #3142, #3252) + AI line if AI was used (#3200 GPT-6.1 Sol merged).

## Checklist for OUR #3251 PR

Concrete body skeleton (adjust counts after running):

```md
fix: Throw on incompatible array types instead of emitting invalid WGSL

Fixes #3251

Same root cause as #2521: getAutoConversionRank treats any two array schemas as
the same type, so d.arrayOf(d.u32, 3)(arr) on an f32 array emits invalid WGSL
silently. Per iwoplaza's decision on #3251, a value of one array type used where
another is expected must throw, not convert.

## Changes

- getAutoConversionRank raises WgslTypeError for structurally different arrays
  (element type or element count) in single-source conversions.
- Unification of several values stays permissive so nested array literals work.
- Equal array schemas still resolve exactly as before.

## Tests

- Red first: <the #3251 snippet> fails on main with <assertion>.
- <command> — <pass count>.
- Cases: both #3251 snippets, #2521 struct-array case, alias/pointer path,
  fixed-target assignment, @location elements, nested literals, matching types.
```

Checklist:

1. Title: `fix: <Capitalized summary>`, no scope needed, no `(#3251)`.
2. First line: `Fixes #3251`; mention `#2521` as duplicate in the body only.
3. Behavior: throw, never convert — cite iwoplaza's 2026-11-05 comment on #3251
   and the #3302 close comment. Reuse the #3323 approach, not the #3302 one.
4. Tests: mirror #3323's four cases plus the three bot-found regressions it
   fixed (alias via implicit pointer, assignment with fixed target,
   `@location`-decorated elements); keep nested-array literals permissive.
5. Evidence: red-first on base commit; run and report `pnpm vitest run
   --project='!browser' packages/typegpu`, `pnpm --filter typegpu run test:types`,
   `pnpm test:style`, `pnpm test:circular-deps` — in that order, with counts.
6. Checks: `gh pr checks <n>` green, especially `build-and-test` (circular deps
   tripped both prior attempts) plus `treeshake-test`, `resolution-time`,
   `pullfrog`. No CLA gate.
7. Review: request iwoplaza explicitly at opening (cieplypolar/reczkok as
   alternates); bots do not approve. Answer each Copilot/pullfrog finding with a
   fix SHA in-thread. **Do not self-close** — wait for a human approval/merge;
   that is the exact failure mode that killed #3323.
8. Add the #3252-style AI line and enable "Allow edits from maintainers".
