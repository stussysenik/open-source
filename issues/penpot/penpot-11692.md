# penpot #11692 — review: preserve effective center alignment on imported SVG strokes

Upstream: https://github.com/penpot/penpot/pull/11692
Target repo: penpot/penpot · Area: frontend stroke colors (`colors.cljs`, `basic_shapes_test.cljs`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/11692 — open, base `develop@0caabfdd`, head `makesomethingshit:agent/worker-opencode/de12299bbde5@66b26252`, +64/−4 in 2 files, labels `community contribution`, AI assisted
- Spec: https://github.com/penpot/penpot/issues/11581 — open, `Closes #11581`; "The internal value of penpot is inconsistent with the displayed value" (Lucide icons, stroke alignment flips on change)
- Local diff: `/tmp/pr11692.diff` (101 lines)
- Posted review: `gh pr review 11692 --comment --body-file` as `stussysenik`, review id 5968089633, confirmed via `GET /pulls/11692/reviews`

## What the PR does

`build-stroke-style-attrs` now distinguishes an existing stroke from a missing one: a non-nil stroke lacking
`:stroke-alignment` gets `:center` (its effective rendered value), while nil keeps the `:inner` new-stroke default.
Flips the stale regression assertion from `:inner` to `:center`, removes a commented-out `println`, and adds two
tests (existing missing-alignment vs genuinely new stroke).

## Review verdict

Sound fix; COMMENTED review affirming it with two questions.

Standards:

- No hard violations. `:bug:` title compliant, `CHANGES.md` untouched, docstring style matches the file,
  `t/async` + `ths/run-store` is the file's own idiom, commented-out `println` removal is a cleanup.
- Judgement: docstring says "Genuinely new strokes (nil)" though the helper is also called on a completed map
  (`colors.cljs:379`); title says "imported SVG strokes" while the code changes every existing stroke lacking the key.

Spec:

- Invariant verified: `common/geom/shapes/bounds.cljc:135` uses `(get % :stroke-alignment :center)`; develop
  `basic_shapes_test.cljs:50` carries the Taiga #7673 comment with its assertion flipped to `:inner`; `:center`
  is an explicit value in six source files; new-stroke default `:inner` matches `common/types/stroke.cljc:20-25`.
- Call-site coverage complete: `update-shape-stroke-color` (nil→`:inner`, existing→`:center`, second call at
  `colors.cljs:379` sees a completed map so no double-assoc) and `change-stroke-attrs:424-426` (caller `attrs` wins).
  Other `:inner` literals are new-stroke defaults (`plugins/library.cljs:217`, sample data at `variants.cljs:438`).
- First assertion flip is a valid RED repro — fails on develop.
- Question 1: the fix materializes `:stroke-alignment :center` into saved files, sidebar, undo history and exports;
  confirm writing the explicit value is intended rather than keeping the key absent and correcting only the result.
- Question 2: no test pins an explicit `:inner` stroke through the color-change path (attrs path is covered).

## Verification limit

Diff-only review. Invariant, call sites and line numbers verified from primary sources on develop and at the PR head
via `gh api contents` and GitHub code search. No Clojure toolchain or frontend `node_modules` locally, so
`frontend-tests.basic-shapes-test` was not run; CI must confirm the three assertions and the existing suite.

## Activity

- 2026-11-19 — Read the full 101-line diff, verified the center-default invariant in `bounds.cljc` and the stale
  test assertion on develop, traced all three `build-stroke-style-attrs` call sites, and posted a COMMENTED review
  on PR #11692. No code, no fork branch, no merge.
