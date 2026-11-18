# TypeGPU #3251 → PR #3389 — Array to array conversion silently emits invalid WGSL

Status: PR open as #3389. 2026-11-17.
PR: https://github.com/software-mansion/TypeGPU/pull/3389
Issue: https://github.com/software-mansion/TypeGPU/issues/3251
Related: https://github.com/software-mansion/TypeGPU/issues/2521 (`fix: Array casts`, still open)
Repo: `software-mansion/TypeGPU`. Base branch: `main` `4faaec9`. Clone
`~/Desktop/typegpu`, branch `fix/array-type-mismatch`, commits `2a6d0e4` + `f878d81`.
Fork `stussysenik/TypeGPU`, branch pushed, PR #3389 open. No reviewer requested,
by owner decision. "Allow edits from maintainers" enabled. No issue comment.
Body: `issues/typegpu/typegpu-3251-pr-body.md`. Packet: `issues/typegpu/typegpu-3251-pr.md`.

## Why this issue is still open

Two prior attempts. Neither failed on the fix; both failed on process.

| PR | Author | Approach | State | Why it died |
|---|---|---|---|---|
| [#3302](https://github.com/software-mansion/TypeGPU/pull/3302) | DevShoaib78 | convert array elements element-wise | closed 2026-11-05T11:06:50Z, unmerged | Wrong approach. Maintainer iwoplaza closed it and stated the decision: throw instead of convert. |
| [#3323](https://github.com/software-mansion/TypeGPU/pull/3323) | Emreceyhnn | throw on incompatible array types — exactly what the maintainer asked for | closed 2026-11-13T00:53:59Z by its **own author**, unmerged | No human maintainer ever reviewed or commented. Eight days of bot-only review; author closed it with no closing comment. It was `MERGEABLE` at close. |

The decision is unambiguous. iwoplaza on #3302: "the issue wasn't complete, we
didn't decide what to do in the case brought up in the example. We decided we'd
like to throw an error when encountering a case where converting an array into
another array type would be necessary." One minute earlier, on #3251: "We want
to throw in this case" (2026-11-05T11:05:40Z).

So the reason people couldn't close it: the correct PR (#3323, `Fixes #3251`,
5 files +370/−119) was abandoned, not rejected. Its review thread is entirely
`pullfrog[bot]` and `copilot-pull-request-reviewer[bot]`, converging on "No new
issues found" after the author addressed every finding. No maintainer engaged.

A third PR, [#3307](https://github.com/software-mansion/TypeGPU/pull/3307)
"fix: Better handling of abstract numeric casts", merged 2026-11-16 and touched
`packages/typegpu/src/tgsl/conversion.ts` (+20/−7) — the same file — but closes
#2708, not #3251. Current `main` still has no array strictness in that file, and
#3251 is still open. The bug is treated as unfixed here until a local repro
proves otherwise.

## Why nobody could close it — the full chain

The short answer above is "the right PR was abandoned". The full answer has six
links, and each one made the next more likely:

1. **The decision arrived late.** #3251 was filed 2026-10-21 with two repros
   but no stated outcome. #3302 opened 2026-10-31 and spent five days
   implementing "convert" while the behavior was still undecided. iwoplaza only
   settled it on 2026-11-05 — after closing #3302. A `good first issue` label
   hid a product decision that had not been made.
2. **The review loop was expensive.** Both PRs got Copilot and pullfrog reviews
   with real findings: a module cycle, implicit-pointer aliases, fixed-target
   assignments, `@location` elements, and a stale snapshot. #3323 needed at
   least five fix rounds (`4f0a1c7`, `e2274bd`, `36d7714`, `227b8455`,
   `5835125`). Each round made a new commit and re-ran the full suite.
3. **A hidden architectural trap.** `conversion.ts` is loaded early. Importing
   `schemasEqualNominally` closes a cycle through `comptime.ts`, leaving
   `ComptimePrototype` in TDZ; importing `texture.ts` closes another through
   `numeric.ts → createCallableSchema → conversion.ts`. The fix needs a new
   comptime-free leaf with inlined texture guards. Nothing in the issue hints
   at this, and `test:circular-deps` is the only way to find it.
4. **Bots cannot merge.** On #3323 the entire review thread is
   `pullfrog[bot]` and `copilot-pull-request-reviewer[bot]`, ending in "No new
   issues found". iwoplaza was auto-mentioned but never submitted a review.
   Green CI plus clean bot reviews still cannot produce an approval.
5. **The author self-closed.** 2026-11-13, eight days after opening, with no
   closing comment and state `MERGEABLE`. This is the exact failure mode to
   avoid: do not self-close, request a named human reviewer at opening.
6. **Two confounders.** #2521 (same root cause, filed 2026-05) and #3251 were
   never consolidated, so attention split. Then #3307 merged 2026-11-16 — three
   days after #3323 closed — touching the same `conversion.ts` but closing
   #2708. A glance at the file looks like the area was just fixed.

Underlying rule: a contributor cannot close an issue. Only a merged PR whose
body says `Fixes #3251` does that. Every broken link above left the issue open.

## The bug

`getAutoConversionRank` treats any two array schemas as rank 0 ("no conversion
needed") because both have `type: 'array'`. Element type and element count are
not compared, so mismatches pass silently into WGSL codegen.

Two repros from the issue (both silently generate invalid WGSL):

```ts
const arr = [1.5, 2.5, 3.5];
const b = d.arrayOf(d.u32, 3)(arr);
// emits `let b = arr;` where arr is array<f32, 3>
```

```ts
const helper = tgpu.fn([d.arrayOf(d.i32, 5)])(() => {});
const arr = [1, 2, 3];
return helper(arr);
// emits `return helper(arr);` with array<i32, 3> vs array<i32, 5>
```

Expected per maintainer: a `WgslTypeError` naming the source and target array
types, plus guidance to construct the value with the expected schema. #2521 is
the same root cause with array-of-struct element type mismatch; keep both issues
linked in any PR so neither is orphaned.

## What a good fix must cover

Lessons from the bot reviews on #3302 and #3323 — each was a real finding, and
each is a gate for our version:

1. Implicit pointer aliases: `const alias = arr; d.arrayOf(d.u32, 3)(alias)`
   must throw, not emit `(*alias)` with a mismatched type. Thread strictness
   through `getImplicitConversionRank`.
2. Fixed-target assignments: `let arr = [1, 2, 3]; arr = [4, 5];` must be
   reported. Enable strict checking when there is one target as well as one
   source; keep array-literal unification permissive so nested comptime array
   literals still work (`tests/tgsl/comptime.test.ts`).
3. Decorations: compare array element count and undecorated element type, so
   `d.arrayOf(d.location(0, d.u32), 3)` is accepted where `d.arrayOf(d.u32, 3)`
   is expected.
4. Separate-but-equal element schemas: base case must use
   `schemasEqualNominally` on undecorated element types so two independently
   created `d.atomic(d.u32)` schemas match, while struct elements stay nominal.
5. No dependency cycle: `conversion.ts → schemasEqualCore.ts → texture.ts →
   numeric.ts → createCallableSchema → conversion.ts` fails
   `test:circular-deps`. Inline texture guards in the core module.
6. Reproduce and gate on current `main`, after #3307 landed.

## Plan

1. Clone `software-mansion/TypeGPU` to `~/Desktop/typegpu`, clean `main`.
2. Write the two issue snippets as failing tests first; capture red.
3. Smallest fix in `conversion.ts` (+ a leaf helper only if needed to avoid a
   cycle), with the six cases above covered by tests.
4. Gates: targeted tests, full `@typegpu` suite, `test:types`, `oxlint`,
   `oxfmt --check`, `test:circular-deps`. All binary, captured.
5. Draft the PR to `docs/typegpu-pr-conventions.md` — first line `Fixes #3251`,
   title `fix: ...`, and a body that states the throw decision and link #2521.
6. Publishing (issue comment, fork, push, PR) only after an explicit owner yes;
   the owner writes the PR message.

## Activity

- 2026-11-16 — Opened this record. Mapped the two failed attempts and the
  maintainer's throw-not-convert decision from primary GitHub data. Standard
  source: `docs/typegpu-pr-conventions.md`. No remote state changed.
- 2026-11-16 — Cloned `main` at `4faaec9`, installed deps, added twelve tests.
  Red on pristine source: 7 mismatch cases fail, 5 controls pass. Adapted the
  #3323 approach to current main so #3307's `abstract-cast` stays intact.
  Green: 12/12 targeted, 211 files / 3154 tests, types/style/circular-deps exit 0.
  Commit `5286e6a` on `fix/array-type-mismatch`. Body and packet drafted.
  No fork, push, PR or issue comment.
- 2026-11-16 — Deepened the failure analysis into the six-link chain: undecided
  behavior at filing, five-round bot review churn, the hidden module-cycle trap,
  bots that cannot approve, the author's self-close, and the #2521/#3307
  confounders. Full verification guide lives in `issues/typegpu/typegpu-3251-pr.md`.
- 2026-11-16 — Closed the last test hole: added direct `getBestConversion`
  checks for separately created atomic element schemas and for length mismatch.
  Also corrected the red-proof command to use `git show main:` so it works after
  the fix commit exists; `git checkout --` restores HEAD, not main.
- 2026-11-17 — Independent correctness audit found two real gaps. Fixed the
  false throw: a mismatched array candidate now rules out only that candidate,
  so a multi-candidate search with one valid match no longer throws (test 12).
  The nested-literal gap (`[[1,2],[3,4,5]]` emits invalid WGSL) could not be
  closed without breaking a comptime test that unifies same-length arrays of
  different element types through the same path. Always-throw was tried and
  reverted: it failed `comptime.test.ts:135`. Named as a gap in the PR body.
  Diagnostics are now pinned with inline snapshots, matching iwoplaza's test
  style. Final gates: 12/12, 3154 tests, types/style/circular-deps exit 0.
- 2026-11-17 — Owner approved publishing without a reviewer request. Created fork
  `stussysenik/TypeGPU`, pushed `fix/array-type-mismatch`, opened PR #3389 with a
  short body, enabled maintainer edits, requested zero reviewers. Verified title,
  head/base, first line and body on GitHub. No issue comment; watch CI and bots.
- 2026-11-17 — Owner corrected the body shape: added `## Problem`, `## Fix`,
  `## Changes`, `## Tests`, `## Still open` headings. Edited the live PR and
  verified them on GitHub; body stays short and keeps the AI line.
- 2026-11-17 — Ran the built-package suite locally after the owner asked whether
  skipping it was safe. It caught a real test bug: the two direct conversion
  tests mixed built `d` with source `getBestConversion`, and `$internal` is a
  per-module symbol, so `isWgslArray` returned false. Fixed by importing `d`
  from `src/index.js` for those tests, matching
  `tests/internal/getBestConversion.test.ts`. Built suite now 170 files / 2655
  passed; source suite 211 / 3154. Commit amended to `2a6d0e4`, force-pushed,
  PR body updated to say only the browser project was not run.
- 2026-11-17 — Review round, commits `2a6d0e4`+`f878d81`. Copilot's implicit-
  pointer finding fixed by holding the array mismatch in `getBestConversion`
  until the implicit pass runs; `unifyStrict` uses `findBestType(..., false)`
  directly and is untouched. The nested literal `[[1,2],[3,4,5]]` now throws —
  lengths can never be unified, same-length element-type differences stay
  permissive, so `comptime.test.ts:135` still passes. Texture guards extracted
  to `texturePredicates.ts` via a type-only edge (`dpdm` clean). Error hint no
  longer suggests invalid TypeScript. Tests 13–15 added. Red 9 fail / 6 pass
  on main; green 15/15; source 211 / 3157; built 170 / 2658; style/types/
  circular-deps exit 0. Body no longer lists a gap.
- 2026-11-18 — Pullfrog's corrected inline finding on #3389
  (`r4593322149`, `in_reply_to_id` 4593319539): the permissive
  same-length/different-element-type array branch also catches runtime untyped
  literals. Reproduced the exact case — `return [I([1,2,3]), U([1,2,3])]` emitted
  `array<array<i32, 3>, 2>(array<i32, 3>(1i, 2i, 3i), array<u32, 3>(1u, 2u, 3u))`,
  which WGSL rejects. Root cause: `applyActionToSnippet` relabels a mismatched
  array snippet as the common type while its emitted WGSL keeps its own type.
  Always-throw was tested and rejected: it breaks `comptime.test.ts:135`, which
  needs the permissive read path. Fix keeps the real snippet type on permissive
  array `none` actions and validates at `ArrayExpression[$resolve]` — the point
  where WGSL is emitted, not where values are read at comptime. Reuses
  `arraysHaveSameType` (now exported) and widens `ArrayConversionError` to
  `BaseData`. Two RED tests added (direct + nested) with inline snapshots; both
  failed before the fix. Green: 17/17 targeted, 31/31 with comptime, source 4088
  pass, built 3590 pass, types/style/circular-deps exit 0. Two `spawnSync deno
  ETIMEDOUT` failures in `unplugin-typegpu` are pre-existing: reproduced
  identically after stashing all three changed files. Commit `28033e1` pushed to
  `fix/array-type-mismatch`; PR head now `28033e1`, MERGEABLE, pullfrog re-review
  pending. Inline reply drafted for owner; no comment posted.
- 2026-11-18 (second pass) — Pullfrog's review of `28033e1`
  (`pullrequestreview-5958228522`) reports **no new issues in the delta** and
  restates one open thread: `r4593178374`, the unnamed-struct diagnostic
  rendering `arrayOf(struct:<unnamed>, 4)` on both sides. Correct finding: two
  distinct element types rendered identically, so the message read as a false
  positive. Fix `37768ed`: `describeType` recurses through arrays and unnamed
  structs (`propTypes`) and falls back to `String(type)` for named types. Message
  is now `'arrayOf(struct { p: u32 }, 4)'` vs `'arrayOf(struct { p: f32 }, 4)'`.
  The existing snapshot was updated, so a regression to two identical renderings
  fails. Deliberately did **not** emit an `arrayOf(...)` paste-in hint: the
  callable form differs between `d.arrayOf` and the TGSL global. 18 lines across
  two files. Green: 17/17 targeted, 31/31 with comptime, 4089 source pass (one
  more than before), 3590 built pass, types/style/circular-deps exit 0, same two
  pre-existing deno timeouts. PR head `37768ed`.

Thread audit 2026-11-18: five inline threads, four closed by pullfrog itself
("Addressed in <sha>"), one still bare — Copilot `r4593129445` (early array throw
blocking the pointer fallback) was fixed in `f878d81` with a regression test at
`arrayTypeMismatch.test.ts:245` but never answered in-thread. That is the only
reply a maintainer needs to see; replying to pullfrog's confirmed threads would
add noise. Draft: `issues/typegpu/typegpu-3251-inline-reply.md`.

### CI reality — 2026-11-18

Every workflow on every commit of this branch (`5286e6a`, `2a6d0e4`, `f878d81`,
`28033e1`, `37768ed`) is `completed/action_required`, i.e. **never executed**:
`Test unit on source`, `Test unit on built packages`, `Test style, types and
circular deps`, `Test docs`, `Tree-shake test`, `Resolution time benchmark`,
`Publish PR package`. GitHub blocks `pull_request` workflows from outside
collaborators until a maintainer approves them, and nothing has been approved.

`gh pr checks 3389` shows one line — `pullfrog pass` — because the bot review app
is the only check that reports without approval. That line is not CI.

Control: the merged sibling #3307 shows the expected sequence on its head branch
— `action_required` first, then `completed/success` on all five jobs after a
maintainer approved. So the merge path here is: approve workflows → CI runs →
review → merge. Neither step is reachable from the fork.

Local evidence stands in for CI meanwhile, run against the exact tree at
`37768ed` (see the gate list above); the PR body should say "CI not run on the
fork, full gate list reproduced locally" rather than implying remote green.

The "enforcement is not at the WGSL-emission boundary" debt in the row below is
closed by `28033e1`, and the diagnostic debt by `37768ed`. The 8/10 score is
dated 2026-11-17 and superseded on both axes; the permissive carve-out stays, but
only for comptime reads.

## Score — 8 / 10, self-assessment (2026-11-17)

| Axis | Score | Evidence |
|---|---|---|
| Correctness & regression coverage | 9 | Red 9/6 on main; 15/15 targeted; built-package run caught a shipped-bug; all gates re-run on every edit |
| Fitting the repo's design | 8 | Maintainer decision honored (throw, not convert); two new modules were forced by the circular dep; iwoplaza's snapshot/naming/type-only patterns matched |
| Evidence & verification discipline | 9 | Red/green on `main`, source + built suites, `dpdm`, built-dist staleness caught and fixed |
| Outcome certainty | 3 | No human approval yet; CI pending; duplicate risk with #2521 |
| Debt left behind | 7 | Same-length element-type unification stays permissive (a comptime test pins it); enforcement is not at the WGSL-emission boundary |

Strongest contrary case: a reviewer could call this "a leaky invariant."
Answer: lengths are strict; element-type strictness lives behind an existing
passing comptime test and would be a separate PR against the same issue.
Rejecting that PR was not on the table and neither was shipping nothing.

Revisit when:

1. `build-and-test` reports on f878d81 — write the numbers down; any red there
   is a new defect to fix, not a note.
2. A human reviews — outcome axis goes 3 → 10 on merge/approval and the
   overall lands at ~9. Record the real wording of any requested changes.
3. The `#2521` duplicate question gets triaged — if #3251 is closed as a
   duplicate, the fix still ships; score the process, not the merge.
4. If anyone pushes back on the permissive same-length carve-out, scope the
   emission-level enforcement as a second PR against the same issue before
   defending the current line.
5. Browser/`test:gpu` remains unverified — if a WebGPU runtime becomes
   available, run `pnpm test:browser` once and close that axis, not just
   trust the reasoning.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 5 — Review (PR #3389 open; waiting on iwoplaza; never self-close on bot-only silence).
