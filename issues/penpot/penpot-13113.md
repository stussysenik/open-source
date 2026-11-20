# penpot #13113 — fix: readable addToken error

Upstream issue: https://github.com/penpot/penpot/issues/13113
Target repo: penpot/penpot · Area: plugin API, design tokens · Action: code fix + regression test
Status: PR opened 2026-11-20

## Links

- PR: https://github.com/penpot/penpot/pull/13208 — `:bug: Report token value on invalid addToken`, base `develop`, head `stussysenik:issue-13113` at `4c8da9deca84fb0d6f5f9dc2a160310453e7f5f7`
- Issue: #13113 — "Plugin API addToken error shows internal error data instead of a readable message", label `IOP plugins`, milestone `2.21.0`, OPEN, unassigned
- Fork branch: `issue-13113` off `upstream/develop` at `5c61273766`
- Commits: `5c80962d5f` (test), `4c8da9deca` (fix), both DCO signed-off as `stussysenik`

## What the fix does

`frontend/src/app/plugins/tokens.cljs:635` passed `(str errors)` to `u/not-valid` when a token did not resolve. `errors` is a vector of Style Dictionary error maps containing a function object, so plugin developers saw raw Clojure internals. The `:value` setter at line 379 already reports `(:value token)` for the same condition; `addToken` now matches it.

Before: `[PENPOT PLUGIN] Value not valid: [{:error/code :error.style-dictionary/missing-reference, :error/fn #object[Function], :error/value ["nope"]}]. Code: :addToken`
After: `[PENPOT PLUGIN] Value not valid: {nope}. Code: :addToken`

## Testing

- RED test `add-token-not-valid-reports-token-value` in `frontend/test/frontend_tests/plugins/tokens_test.cljs`, inserted before `token-set-proxy-duplicate-checks-permission`; asserts `[plugin-id :addToken "{nope}"]` in collected errors.
- RED run: `node target/tests/test.js --focus frontend-tests.plugins.tokens-test/add-token-not-valid-reports-token-value` exit 1, actual value was the raw map vector.
- GREEN run: same command exit 0, 1 test / 2 assertions, 0 failures, 0 errors.
- Compile: `clojure -M:dev:shadow-cljs compile test` under Java 26 (`JAVA_HOME="$(brew --prefix openjdk)/libexec/openjdk.jdk/Contents/Home"`) exit 0; only pre-existing `:infer-warning` warnings.

## Build notes (local only)

- Test bundle needs a gitignored stub at `frontend/src/app/render_wasm/api/shared.js` defining the 37 enum exports, because `emsdk` is absent so `render-wasm/build frontend` cannot generate the real file. Not part of the PR diff.
- `@penpot/ui` dist built with `pnpm run build` in `frontend/packages/ui` (exit 0) so the test bundle resolves `@penpot/ui/dist/menu.js`.
- Do not run `pnpm run build:test` in `frontend`: its postinstall recurses on the missing `../plugins/libs/plugins-runtime` path. Direct shadow-cljs compile is the verification path.

## Verification of publication

- `git ls-remote origin refs/heads/issue-13113` returned `4c8da9deca84fb0d6f5f9dc2a160310453e7f5f7`, matching the local tip.
- `gh pr view 13208 --repo penpot/penpot` returned OPEN, `isDraft: false`, `mergeable: MERGEABLE`, body read back intact.

## Activity

- 2026-11-20 — RED→GREEN, two DCO-signed commits, branch pushed and PR #13208 opened against `develop`. No review replies.
