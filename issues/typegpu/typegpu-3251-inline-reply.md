# Inline reply drafts — PR #3389

Owner posts these; the agent never posts. One reply per thread, in any order.

## 1. `r4593322149` — runtime untyped literals emit invalid WGSL

Target: `packages/typegpu/src/tgsl/conversion.ts:88` (pullfrog). Fixed in `28033e1`.

---

Confirmed the exact repro: `return [I([1, 2, 3]), U([1, 2, 3])]` emitted
`array<array<i32, 3>, 2>(array<i32, 3>(1i, 2i, 3i), array<u32, 3>(1u, 2u, 3u))`,
which WGSL rejects.

The permissive branch is load-bearing: `comptime.test.ts` reads nested
same-length arrays of different element types as JS arrays, and an always-throw
version breaks it (tested). So the two consumers are now separated —
permissive `none` conversions keep the source snippet type instead of
relabelling it, and `ArrayExpression[$resolve]` checks each element against the
declared element type at the point WGSL is emitted, reusing `arraysHaveSameType`.

Two RED-first tests (direct + nested untyped literal) with inline snapshots in
`arrayTypeMismatch.test.ts`. Green: 17/17 targeted, 31/31 with comptime, 4089
source / 3590 built, types/style/circular-deps clean.

## 2. `r4593178374` — `arrayOf(struct:<unnamed>, n)` reads as a false positive

Target: `packages/typegpu/src/tgsl/conversion.ts`. Fixed in `37768ed`.

---

Correct, the message was unreadable. The error now renders both sides
structurally when a type has no name:

```
Cannot use a value of type 'arrayOf(struct { p: u32 }, 4)' where
'arrayOf(struct { p: f32 }, 4)' is expected.
```

`describeType` recurses through arrays and unnamed structs (`propTypes`) and
falls back to `String(type)` for named types, so `struct:Foo` and
`arrayOf(u32, 3)` are unchanged. The existing unnamed-struct test now pins the
distinguishable form, so a regression to two identical renderings fails the
snapshot.

I left the hint as prose rather than an `arrayOf(...)` snippet — the callable
form differs by context (`d.arrayOf` vs the TGSL global), so a pasted hint would
be wrong half the time.
