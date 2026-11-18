# Inline reply draft — PR #3389, comment r4593322149

Owner posts this in-thread. The agent does not post it.

Target: `packages/typegpu/src/tgsl/conversion.ts:88` (pullfrog's corrected note).

---

Fixed in `28033e1`. Confirmed the exact repro: `return [I([1, 2, 3]), U([1, 2, 3])]`
emitted `array<array<i32, 3>, 2>(array<i32, 3>(1i, 2i, 3i), array<u32, 3>(1u, 2u, 3u))`,
which WGSL rejects.

Always-throw breaks `comptime.test.ts:135`: that path reads nested same-length arrays
of different element types as JS arrays. The fix separates the two consumers —
permissive `none` conversions now keep the source snippet type instead of relabelling
it, and `ArrayExpression[$resolve]` checks each element against the declared element
type at the point WGSL is emitted, reusing `arraysHaveSameType`.

Two RED-first tests (direct + nested untyped literals) with inline snapshots in
`arrayTypeMismatch.test.ts`. Green: 17/17 targeted, 31/31 with comptime, 4088 source /
3590 built tests, types/style/circular-deps clean.

Re-check: `pnpm vitest run --project='!browser' packages/typegpu/tests/arrayTypeMismatch.test.ts`
