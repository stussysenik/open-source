Fixes #3251

`getAutoConversionRank` treats any two array schemas as the same type because
both have `type: 'array'`. Element type and count are never compared, so both
snippets in the issue silently emit invalid WGSL instead of reporting an error.
This is the same root cause as #2521, which is still open.

Per @iwoplaza's decision on the issue ("We want to throw in this case"), a value
of one array type used where another is expected now throws. It is not converted
element by element.

## Changes

- `getAutoConversionRank` compares array element count and undecorated element
  type, and raises `WgslTypeError` when a single value is converted to a
  different array type. The error names both types and suggests constructing
  the value with the target schema.
- Strictness is enabled only for single-source or single-target conversions.
  Unifying several values stays permissive so nested array literals keep
  working. Strict and permissive ranks use separate caches.
- A mismatch rules out one target candidate, not the whole search: another
  candidate may still accept every value, and the diagnostic is reported only
  when none does.
- The comparison lives in a comptime-free `schemasEqualCore.ts` leaf; texture
  guards are inlined there to keep `test:circular-deps` green.
- Follows the approach in #3323, adapted to current `main` so #3307's
  `abstract-cast` behavior is preserved.

## Scope

The behavior change is confined to `conversion.ts`. `schemasEqualCore.ts` is a
verbatim extraction of the existing comparison with the two texture guards
copied from `texture.ts`; `schemasEqual.ts` now re-exports it. WGSL output for
valid inputs is unchanged. The leaf is required: importing
`schemasEqualNominally` from `conversion.ts` closes a module cycle through
`comptime.ts` and `texture.ts` that fails `test:circular-deps`. Both earlier
attempts at this issue hit that cycle.

## Tests

- Red first: on unmodified `main` with only the new tests, the 7 mismatch cases
  fail with "expected [Function] to throw an error"; the 5 control cases pass.
- `pnpm vitest run --project='!browser' packages/typegpu/tests/arrayTypeMismatch.test.ts`
  — 12 passed, with inline snapshots pinning every diagnostic.
- `pnpm vitest run --project='!browser' packages/typegpu` — 211 files, 3154
  passed.
- `pnpm --filter typegpu run test:types` — exit 0.
- `pnpm test:style` — exit 0 (oxlint, Prettier, oxfmt).
- `pnpm test:circular-deps` — exit 0.
- Cases covered: both #3251 snippets, #2521 struct-array mismatch, element type
  and length mismatch, aliased array through an implicit pointer, fixed-target
  assignment, `@location`-decorated elements, nested literals, matching types,
  separately created atomic element schemas, different lengths, and a
  multi-candidate search where one candidate matches.

Not run: browser and built-package test projects.

Still open, not in this PR: an untyped nested literal with mismatched inner
array lengths (`[[1, 2], [3, 4, 5]]`) still emits invalid WGSL. Permissive
unification is required there for comptime array consumers, which resolve
through the same path, so closing it needs a separate generator-level change.

Note: I used an AI coding assistant (OpenCode) while working on this.
