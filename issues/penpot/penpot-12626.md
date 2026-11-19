# penpot #12626 — review: fix exporter zip flush race

Upstream: https://github.com/penpot/penpot/pull/12626
Target repo: penpot/penpot · Area: exporter (`exporter/src/app/handlers/`, `exporter/test/`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/12626 — open, base `develop`, head `rofoto:fix/exporter-zip-flush-race`, +101/−10 in 4 files, label `community contribution`
- Spec: none (no linked issue); the PR body is the spec
- Local diff: `/tmp/pr12626.diff` (171 lines: `export_shapes.cljs`, `resources.cljs`, new `resources_test.cljs`, `runner.cljs`)
- Posted review: `gh pr review 12626 --comment --body-file` as `stussysenik`, review id 5967960922, confirmed via `GET /pulls/12626/reviews`

## What the PR does

`create-zip` now returns `[zip out]`, exposing the destination write stream. `close-zip` takes both and
resolves only after two signals: `zipped` (archiver `end`/`close` + `finalize()` promise) and `flushed`
(`out` `finish`/`close`). `run-multiple` passes `out` through. Adds `exporter-tests.resources-test` with
two `t/async` tests (complete archive, destination error) and registers it in `runner.cljs`.

## Review verdict

Balanced COMMENTED review: two hard standards violations and four spec findings, with the core two-phase
sync affirmed as sound.

Standards:

1. HARD — PR title lacks the required `:emoji:` prefix (`CONTRIBUTING.md:125-129`).
2. HARD — both tests use `(-> (rsc/close-zip ...) (p/fmap ...) (p/catch ...))`. Promesa `fmap` is `[f p]`
   (`funcool/promesa` `core.cljc:188-191`), `catch` is `[p f]` (line 313), so `->` calls the promise as a
   function; `p/catch` then swallows it and the rejection test passes vacuously. Use `p/let` (penpot's
   `jobs_test.cljs:30-36` idiom) or `->>`.
3. Judgement calls: `[zip out]` leaks the raw stream; three atoms + triple `note-z`; no docstrings;
   `source-file` temp files never deleted and no test timeout; stray apostrophe in body.

Spec:

1. Core two-phase sync is sound — `flushed` cannot be set by archiver completion alone.
2. "Physically flushed to disk" overstates: `finish` = handed to OS, `close` = fd closed, no `fsync`.
3. Error path can hang: `create-zip` records archiver errors into `@failure` (`resources.cljs:48`), but
   `close-zip` rejects only on `out` error (line 89) / `finalize()` rejection (line 91); no `zip`
   error→`settle`, and `run-multiple` reads `@failure` only before `close-zip` (`export_shapes.cljs:99-101`).
4. No valid RED repro: base `create-zip`/`close-zip` signatures make the test fail on the API change, not
   the race; 3×4000-byte fixture may drain before `readFileSync` (timing-dependent).
5. Missing-signal deadlock: an `out` that never emits `finish`/`close` blocks resolution permanently.

Verified good: no changelog edit (CONTRIBUTING rule satisfied); `runner.cljs` registers the namespace in
both require list and suite vector; single caller updated.

## Verification limit

Diff-only review. Verified title rule from CONTRIBUTING.md, promesa `fmap`/`catch` signatures from primary
source, and exact line numbers against the files at the PR head via `gh api contents`. No Clojure/Rust
toolchain or exporter `node_modules` locally, so tests were not run; CI must confirm compile-level claims.

## Activity

- 2026-11-19 — Read the full 171-line diff, ran two parallel Standards/Spec agents, verified the
  promesa `fmap` argument order and the PR-head line numbers against primary sources, and posted a
  COMMENTED review on PR #12626. No code, no fork branch, no merge.
