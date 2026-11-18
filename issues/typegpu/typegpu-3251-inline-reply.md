# Reply drafts — PR #3389

Owner posts; the agent never posts.

## Status: one thread needs a reply, four do not

`gh api repos/software-mansion/TypeGPU/pulls/3389/comments` grouped by thread:

| Thread | Last message | Action |
|---|---|---|
| `r4593129445` Copilot — early array throw blocks pointer fallback | Copilot's original only, 2026-11-16 | **reply** (fixed in `f878d81`, never answered) |
| `r4593178333` pullfrog — duplicate texture predicates | pullfrog: "Addressed in f878d81" | none |
| `r4593178374` pullfrog — unnamed-struct diagnostic | pullfrog: "Addressed in 37768edd" | none |
| `r4593178378` pullfrog — array unification permissiveness | pullfrog: "Addressed in f878d81" | none |
| `r4593319539` pullfrog — runtime literals emit invalid WGSL | pullfrog: "Addressed in 28033e1" | none |

pullfrog re-reviews every push and confirms its own threads, so replies to its
threads add noise. The Copilot thread is the only one a maintainer would read as
unaddressed.

## The one reply — `r4593129445`

---

Fixed in `f878d81`. `getBestConversion` now holds an `ArrayConversionError`
from the explicit pass and runs the implicit pass before deciding, so with
`A = d.arrayOf(d.i32, 3)` / `B = d.arrayOf(d.i32, 5)` the pointer candidate still
wins via `ref`:

```ts
const value = srcD.arrayOf(srcD.i32, 3);
const pointer = srcD.ptrFn(value);
getBestConversion([value], [srcD.arrayOf(srcD.i32, 5), pointer]);
// → { targetType: pointer, actions: [{ sourceIndex: 0, action: 'ref' }] }
```

`unifyStrict` is unchanged. Regression test:
`arrayTypeMismatch.test.ts:245` — "falls back to an implicit pointer conversion
when an array candidate mismatches". When neither pass finds a candidate the
held error is rethrown, so the diagnostic still names both array types.

## If a maintainer asks for a split

Four commits, three concerns. The fix itself is `2a6d0e4` + `28033e1` +
`37768ed`; `f878d81` is pure review follow-up. Two review-driven modules
(`data/schemasEqualCore.ts`, `data/texturePredicates.ts`) exist only to break
import cycles that `pnpm test:circular-deps` enforces, not to restructure for
its own sake.
