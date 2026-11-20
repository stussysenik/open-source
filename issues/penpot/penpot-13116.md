# penpot #13116 — fix: clear error for root export

Upstream issue: https://github.com/penpot/penpot/issues/13116
Target repo: penpot/penpot · Area: plugin API, shape export · Action: code fix + regression test
Status: PR opened 2026-11-20

## Links

- PR: https://github.com/penpot/penpot/pull/13209 — `fix(plugins): reject page root export with clear error`, base `develop`, head `stussysenik:issue-13116` at `d7810aa2bb6517c4b108b64696243b0d79464edf`
- Issue: #13116 — "Plugin API exports an empty image when exporting the page root", label `IOP plugins`, milestone `2.21.0`, OPEN, unassigned
- Fork branch: `issue-13116` off `upstream/develop` at `5c61273766`
- Commits: `bd2d99bdb1` (test), `d7810aa2bb` (fix), both DCO signed-off as `stussysenik`

## Root cause

`penpot.root` is `shape-proxy plugin-id file-id page-id uuid/zero` (`frontend/src/app/plugins/page.cljs:136`). Its width/height read `(:selrect shape)` (`shape.cljs:916-920`) and the WASM export path uses `:object-id id` = `uuid/zero` (`shape.cljs:1668`). The root selrect is 0.01 × 0.01, so `render-shape-pixels` produces a 1 × 1 image while board exports work.

The issue explicitly accepts "the API rejects the call with a clear error instead of returning an empty image" as valid expected behavior, so the fix is a guard rather than a page-bounds renderer change.

## What the fix does

`frontend/src/app/plugins/shape.cljs`: in the `:export` cond, a new branch `(= id uuid/zero)` calls `(u/not-valid plugin-id :export "Cannot export the page root; export a specific shape instead")` before the permission check and the render path.

## Testing

- RED test `export-root-reports-clear-error` in `frontend/test/frontend_tests/plugins/shape_bugfixes_test.cljs`, inserted before `apply-token-checks-permission`; asserts `[plugin-id :export "Cannot export the page root; export a specific shape instead"]` in collected errors.
- RED run: focused test exit 1, actual message was the permission error.
- GREEN run: focused test exit 0, 1 test / 1 assertion, 0 failures.
- Namespace run: `frontend-tests.plugins.shape-bugfixes-test` exit 0, 28 tests / 64 assertions, 0 failures.
- Compile: `clojure -M:dev:shadow-cljs compile test` under Java 26 (`JAVA_HOME="$(brew --prefix openjdk)/libexec/openjdk.jdk/Contents/Home"`) exit 0; only pre-existing `:infer-warning` warnings.

## Verification of publication

- `git ls-remote origin refs/heads/issue-13116` returned `d7810aa2bb6517c4b108b64696243b0d79464edf`, matching the local tip.
- `gh pr view 13209 --repo penpot/penpot` returned OPEN, `isDraft: false`, `mergeable: MERGEABLE`, body read back intact, `closingIssuesReferences` = `[13116]`. `mergeStateStatus: BLOCKED` is the maintainer-only `require-milestone.yml` gate (same as #13208).

## Activity

- 2026-11-20 — RED→GREEN, two DCO-signed commits, branch pushed and PR #13209 opened against `develop`. No review replies.
