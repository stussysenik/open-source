# TypeGPU #3251 — PR packet (published)

State: PR #3389 OPEN, 2026-11-17. Owner approved publishing without a reviewer
request. Body: `issues/typegpu/typegpu-3251-pr-body.md`. Standard:
`docs/typegpu-pr-conventions.md`.
PR: https://github.com/software-mansion/TypeGPU/pull/3389

Clone: `~/Desktop/typegpu`. Branch: `fix/array-type-mismatch` off clean `main`
`4faaec9`. Commits: `2a6d0e4 fix: throw on incompatible array types`, then
`f878d81 fix: address review findings`. Six files total. Fork
`stussysenik/TypeGPU` created, branch pushed, PR #3389 opened, maintainer edits
enabled, zero reviewers requested. Verified on GitHub after each push: title,
head/base, first line `Fixes #3251`, body. No issue comment.

Title: `fix: Throw on incompatible array types`

## Verified on this exact tree

| Gate | Result |
|---|---|
| new tests on pristine main | 9 fail / 6 pass (exit 1) |
| new tests with fix | 15/15 pass (exit 0) |
| full typegpu unit suite | 211 files, 3157 passed |
| full suite against built packages (`TEST_BUILT=1`) | 170 files, 2658 passed |
| `pnpm --filter typegpu run test:types` | exit 0 |
| `pnpm test:style` | exit 0 |
| `pnpm test:circular-deps` | exit 0 |

Abstract-cast handling from #3307 is intact. The #2521 struct-array case is
covered by a test. Only the browser project was not run.

## How to verify this fix — full guide

### Setup

```bash
cd ~/Desktop/typegpu
pnpm install --frozen-lockfile     # already done; deps are installed
git switch fix/array-type-mismatch # commit 2a6d0e4, off main 4faaec9
```

### Reproduce the bug on pristine source (red proof)

Keep the new test file; revert only the three source files. This proves the
tests fail because of the bug, not because the tests are wrong.

```bash
cp packages/typegpu/src/tgsl/conversion.ts /tmp/fix-conversion.ts
cp packages/typegpu/src/data/schemasEqual.ts /tmp/fix-schemasEqual.ts
cp packages/typegpu/src/data/schemasEqualCore.ts /tmp/fix-schemasEqualCore.ts
git show main:packages/typegpu/src/tgsl/conversion.ts \
  > packages/typegpu/src/tgsl/conversion.ts
git show main:packages/typegpu/src/data/schemasEqual.ts \
  > packages/typegpu/src/data/schemasEqual.ts
rm packages/typegpu/src/data/schemasEqualCore.ts
pnpm vitest run --project='!browser' packages/typegpu/tests/arrayTypeMismatch.test.ts
# expected: exit 1 — "Failed Tests 7", "7 failed | 5 passed (12)"
cp /tmp/fix-conversion.ts packages/typegpu/src/tgsl/conversion.ts
cp /tmp/fix-schemasEqual.ts packages/typegpu/src/data/schemasEqual.ts
cp /tmp/fix-schemasEqualCore.ts packages/typegpu/src/data/schemasEqualCore.ts
```

Use `git show main:`, not `git checkout --`: HEAD is the fix commit, so checkout
restores the fixed file and the suite cannot even load. The seven failures are
the mismatch cases; the four passes are controls that must pass on both sides.

### The fifteen-case matrix

| Case | Input | Expected | Guards |
|---|---|---|---|
| 1 | `d.arrayOf(d.u32, 3)([1.5, 2.5, 3.5])` | throw `arrayOf(f32, 3)` → `arrayOf(u32, 3)` | issue snippet 1 |
| 2 | helper takes `arrayOf(i32, 5)`, gets `[1,2,3]` | throw `arrayOf(i32, 3)` → `arrayOf(i32, 5)` | issue snippet 2 |
| 3 | helper takes `arrayOf(u32, 3)`, gets `[1,2,3]` | throw `arrayOf(i32, 3)` → `arrayOf(u32, 3)` | element type |
| 4 | #2521: helper takes array of struct `{p:f32}`, gets array of `{p:u32}` | throw | duplicate issue, nominal struct elements |
| 5 | helper takes `arrayOf(i32, 3)`, gets `[1,2,3]` | WGSL contains `array<i32, 3>` | no false positive on equal types |
| 6 | aliased f32 array passed to `d.arrayOf(d.u32, 3)` | throw | implicit-pointer path found by Copilot on #3323 |
| 7 | `let arr=[1,2,3]; arr=[4,5]` | throw `arrayOf(i32, 2)` → `arrayOf(i32, 3)` | fixed-target assignment found by Copilot |
| 8 | `d.arrayOf(d.location(0, d.u32), 3)` where `d.arrayOf(d.u32, 3)` expected | accepted | decoration-insensitive comparison |
| 9 | nested array literals with matching element schemas | accepted | comptime unification stays permissive |
| 10 | direct `getBestConversion` on two separate `arrayOf(atomic(u32), 4)` | no throw, target is dest | separately created equal element schemas compare equal — final bot finding on #3323 |
| 11 | direct `getBestConversion` from `arrayOf(u32, 3)` to `arrayOf(u32, 5)` | throw | conversion layer, independent of shader resolution |
| 12 | `getBestConversion([match], [match, mismatch])` in both orders | no throw | one bad candidate must not abort a search with a valid match |
| 13 | `[[1, 2], [3, 4, 5]]` untyped nested literal | throw | lengths can never be unified; closes the gap the first PR body named |
| 14 | attribute `[B, ptrFn(A)]` with A mismatched | pointer (`ref`) wins | implicit pass must still run after the explicit array mismatch (Copilot) |
| 15 | `getBestConversion([arrayOf(i32,3), arrayOf(u32,3)])` | first type wins | permissive branch for same-length element-type differences stays documented (pullfrog) |

### Every gate and what it proves

```bash
pnpm vitest run --project='!browser' packages/typegpu/tests/arrayTypeMismatch.test.ts
pnpm vitest run --project='!browser' packages/typegpu
pnpm --filter typegpu run test:types
pnpm test:style
pnpm test:circular-deps
```

| Gate | Expected | Proves |
|---|---|---|
| targeted | 12 passed | all twelve cases, diagnostics pinned by inline snapshots |
| full typegpu unit | 211 files, 3154 passed | no regression in `abstractCast`, `comptime`, `getBestConversion` or other resolution paths |
| `test:types` | exit 0 | public TypeScript surface unchanged |
| `test:style` | exit 0 | oxlint `--max-warnings=0`, Prettier, oxfmt |
| `test:circular-deps` | exit 0 | the module-cycle trap that both prior attempts hit; this check is inside CI's `build-and-test` |

Run them in that order. Stop and repair on any non-zero exit; do not report a
green verdict from an older run.

### After publishing — CI checks to watch

`build-and-test` is the must-pass job; `test:circular-deps` runs inside it.
`treeshake-test`, `resolution-time` and `pullfrog` are also expected.
Copilot and pullfrog only COMMENT — they cannot approve. Watch for a review
from iwoplaza, cieplypolar or reczkok. There is no CLA check in this repo.

### Deliberately not run

- Browser project: needs a WebGPU runtime, which is not available here.
  Resolution-time evidence only.
- Live WebGPU shader execution: not needed to prove a type error is raised.
- The built-package suite was run locally; `test-built-unit.yml` repeats it in CI.

### If a maintainer asks for a change

Diagnostic wording lives only in `ArrayConversionError` in
`packages/typegpu/src/tgsl/conversion.ts`. Behavior changes go through
`arraysHaveSameType` and the `strictArrays` flag. After any source edit, redo
the red proof, the targeted run and `test:circular-deps` before replying.

## Owner publishing commands

```bash
cd ~/Desktop/typegpu
# fork to stussysenik/TypeGPU, add remote, then:
git push fork fix/array-type-mismatch
gh pr create --repo software-mansion/TypeGPU \
  --base main --head stussysenik:fix/array-type-mismatch \
  --title "fix: Throw on incompatible array types" \
  --body-file ../open-source/issues/typegpu/typegpu-3251-pr-body.md
```

Enable "Allow edits from maintainers" at creation. Verify the first line is
`Fixes #3251` and the cross-reference appears on the issue. No reviewer is
requested at opening, by owner decision; bots do not approve.

## Follow-up loop

1. No reviewer requested at opening, by owner decision. Bots do not approve;
   #3323 died from eight days of bot-only review and a self-close. Ask the owner
   before requesting iwoplaza, cieplypolar or reczkok later.
2. Answer every Copilot and pullfrog finding in-thread with the fixing SHA.
3. Keep `build-and-test` green; `test:circular-deps` is inside it and killed
   both prior attempts.
4. Do not self-close. Wait for a human approval and merge.
5. No reviewer reply or issue comment without a fresh owner yes.

## Gaps

- No live WebGPU/runtime verification — resolution-time evidence only.
- #2521 stays open unless the owner decides to close it in the same PR; the
  draft body links it for triage and does not claim to close it.
- If a maintainer prefers a different diagnostic wording, change only
  `ArrayConversionError` in `packages/typegpu/src/tgsl/conversion.ts`.

## Activity

- 2026-11-16 — Fix committed locally, gates green, body and packet drafted.
  No remote action.
- 2026-11-16 — Added the full verification guide: red-proof commands, nine-case
  matrix, five gates with what each proves, CI checks, named gaps, and the change
  path for reviewer feedback.
- 2026-11-16 — Closed the last hole: two direct conversion tests, counts updated
  to 11 targeted / 3153 full, and red-proof switched to `git show main:` so it
  stays valid after the fix commit. Commit amended to `9875810`.
- 2026-11-17 — Correctness audit found a false throw in multi-candidate search;
  fixed by ruling out only the bad candidate. Always-throw was tried for the
  nested-literal gap and reverted because it broke comptime; the gap is named.
  Diagnostics pinned with inline snapshots, scope note reframed to effects,
  reviewer request moved to the GitHub reviewer field. Final: 12/12, 3154,
  types/style/circular-deps exit 0, commit `2a6d0e4`, 4 files +433/−119.
- 2026-11-17 — Review fixes (`f878d81`): Copilot's implicit-pointer finding
  fixed by holding the array mismatch in `getBestConversion` until the implicit
  pass runs (`unifyStrict` uses `findBestType(..., false)` directly and is
  untouched). The nested literal `[[1,2],[3,4,5]]` now throws — lengths can never
  be unified; same-length element-type differences stay permissive. Texture
  guards extracted to `texturePredicates.ts` (type-only edge, `dpdm` clean).
  Error hint no longer suggests invalid TypeScript. New tests 13–15. Red 9
  fail / 6 pass on main; green 15/15; built suite rebuilt and green at
  170 files / 2658 tests.
