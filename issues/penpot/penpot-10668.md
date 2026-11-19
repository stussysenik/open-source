# penpot #10668 — review: fix applyToken with omitted properties

Upstream: https://github.com/penpot/penpot/pull/10668
Target repo: penpot/penpot · Area: frontend plugin API tokens (`application.cljs`, `shape.cljs`, `tokens.cljs`, `tokens_test.cljs`) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/10668 — open, base `develop@a006a12a`, head `AKnassa:fix/9290-plugin-api-apply-token-properties@03d94f19`, +372/−17 in 4 files, labels `IOP tokens`, `community contribution`, `AI assisted`
- Spec: https://github.com/penpot/penpot/issues/9290 — open; body ends with `Fixes #9290`
- Local diff: `/tmp/pr10668.diff` (449 lines)
- Posted review: `gh pr review 10668 --comment --body-file` as `stussysenik`, review id 5968060460, confirmed via `GET /pulls/10668/reviews`

## What the PR does

Switches three plugin proxies (`applyToken`, `applyToShapes`, `applyToSelected`) from `dwta/toggle-token` to
`dwta/apply-token-from-input`, so omitting the optional `properties` argument applies a spacing token's
default margins/gaps instead of no-oping, and repeated application stays idempotent. Adds `(with-meta (meta it))`
to two emitted events and ten new async tests.

## Review verdict

Balanced COMMENTED review; the stale base is the leading blocker.

Standards:

1. HARD — `mergeable=CONFLICTING`, `state=DIRTY`, base `develop@a006a12a`. The `application.cljs` hunk removes
   an inline `(-> (apply-token {:attributes (if (empty? attrs) attributes attrs) ...)` that no longer exists;
   develop refactored it into `apply-action` / `action->event` / `toggle-action` (`application.cljs:843-912`).
   The hunk cannot apply; needs rebase + re-expression.
2. HARD — 20 of the diff's test definitions already exist on develop (e.g.
   `token-attr-plugin->token-attr-passes-canonical-form-through` at `tokens_test.cljs:468`,
   `token-attr?-rejects-unknown-input` at line 736). Rebase yields duplicate `t/deftest` names; only 10 tests
   are genuinely new.
3. Good: `:bug:` title prefix, `CHANGES.md` untouched, `(with-meta (meta it))` is an established in-file idiom
   (lines 795, 801, 903) preserving plugin meta from `se/add-event` (`system_events.cljs:31-40`).
4. Judgement: ~15 lines of setup duplicated across 10 tests; nested `js/setTimeout 0` in 5 tests (PR-head
   lines 371-374, 401-404, 434-437, 465-468, 495-498) can race; `set! st/state`/`st/stream` never restored
   (pre-existing precedent); stray blank line at EOF.

Spec:

1. `Fixes #9290` auto-closes the issue while the body says "flagging it rather than claiming to have fixed the
   whole issue as written." Issue reports a validation error (`Field message is invalid: .`) across four call
   forms and asks for better errors, a docs matrix and an async-race check — none delivered. Use `Refs #9290`
   or agree to narrow the issue.
2. `#js []` → defaults is invented behavior. Docs say only "If omitted, the default properties will be applied"
   (`plugins/libs/plugin-types/index.d.ts:4489-4491`, 4995, 5002); nothing promises empty array means defaults.
   Either document it or drop the behavior + its test.
3. Scope wider than stated: switching proxies also stops explicit-attribute calls from toggling (develop
   `apply-token-from-input` routes through `apply-action:905-912`, always applies, vs `toggle-token`). Idempotency
   claim holds, but loss of toggle needs confirmation.
4. "439 tests, 0 failures" counted on the stale base with duplicate names; some new tests pass on base
   (color-token omission applies via `apply-action:848-853`). CI must confirm the RED repro and green.

## Verification limit

Diff-only review. Title rule from CONTRIBUTING.md, docs contract from `index.d.ts`, mergeable state via `gh pr view`,
and test-name overlap / line numbers against both the PR head and develop via `gh api contents`. No Clojure toolchain
or frontend `node_modules` locally, so the suite was not run; CI must confirm compile-level and test claims.

## Activity

- 2026-11-19 — Read the full 449-line diff, ran two parallel Standards/Spec agents, independently verified the
  stale-base conflict, the 20 duplicate test names, the docs "if omitted" wording, and the PR-head line numbers
  against primary sources, then posted a COMMENTED review on PR #10668. No code, no fork branch, no merge.
