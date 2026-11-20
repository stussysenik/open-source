# penpot #12166 — review: shortcut to export the selected object

Upstream: https://github.com/penpot/penpot/pull/12166
Target repo: penpot/penpot · Area: export data layer + workspace shortcuts · Action: review only
Status: analysis on disk 2026-11-20; posting held on owner yes

## Links

- PR: https://github.com/penpot/penpot/pull/12166 — open, base `develop`, head
  `makesomethingshit/penpot:issue-11682@9dc4604`, +605/−105 in 5 files, AI-assisted per body
- Closes: https://github.com/penpot/penpot/issues/11682
- Local diff: `/tmp/pr12166.diff` (960 lines)
- CI: no checks reported on the head branch; no build/test run
- Reviews at time of read: 1 — EvaMarco `CHANGES_REQUESTED`: "`Ctrl+E` clashes with the browser in
  Chromium, so we need a different shortcut for this action before going further with the review."

## What the PR does

Adds `export-selected-shape` (`data/exports/assets.cljs:703`), a WatchEvent that exports the saved
presets of exactly one selected shape, plus a `:export-selected-shape` shortcut bound to
`ds/c-mod "e"` (`data/workspace/shortcuts.cljs:607`). Refactors export state around a per-request
`:id` (UUID) so stale progress/failure messages from an older export cannot overwrite a newer
one. Adds ~430 lines of tests in `exports_assets_test.cljs` and `workspace_shortcuts_test.cljs`.

## Findings

1. **Blocking — already raised by the maintainer — the shortcut collides with the browser**
   (`shortcuts.cljs:607`, `:command (ds/c-mod "e")`). `c-mod` is Ctrl off macOS, and Ctrl+E is
   Chromium's address-bar search binding; the PR body explicitly promises "Cmd/Ctrl+E". The
   action needs a non-colliding binding before this can merge. Concur with EvaMarco.
2. **FYI — possible filename regression for single-preset local (WASM) exports**
   (`assets.cljs:716-720`). The new code appends `:suffix` to `:name` only when
   `(not= :client (export-target state (first presets)))`. But the local worker contract is the
   opposite: `app/worker/exports.cljs:131-137` says "A single export's `:name` already carries
   the suffix (added by the UI)" and its `:single` branch uses `(dissoc entry :suffix)`, so it
   will not add the suffix itself. The established UI path does exactly that at
   `ui/.../menus/exports.cljs:97-99` (always append). On the `:client` path the new event therefore
   passes `:name "Asset"` with `:suffix "-png"`, and `local-export-filename :single` yields
   `Asset.png` instead of `Asset-png.png`. The added tests mock `request-simple-export` /
   `request-multiple-export` and assert on the exports map only (`exports_assets_test.cljs:117+`),
   so they never exercise the worker filename path. Needs a maintainer check with render-wasm on.
3. **FYI — `export-target` is called on the raw preset, not the normalized export**
   (`assets.cljs:719`). `export-target` (`assets.cljs:326`) reads `:object-id` for the raster
   `:too-large` check, but the preset has no `:object-id` — that is added later through
   `defaults` at `:722-724`. `request-simple-export` calls `export-target` on the normalized
   export that does carry `:object-id` (`assets.cljs:352-359`), so the suffix decision in (2) can
   disagree with the target actually used for routing.

## Verified good

- Selection and context guards are complete: no selection, multiple selection, missing
  file/page, no shape, empty presets, and an in-flight export all return `rx/empty`
  (`assets.cljs:709-714`); `dsh/get-selected-ids` and `dsh/lookup-shape` signatures match
  (`data/helpers.cljs:126`, `:140`).
- `request-export {:exports exports}` matches `[{:keys [exports] :as params}]` and routes one
  preset to `request-simple-export`, many to `request-multiple-export` (`assets.cljs:618-621`).
- `export-shapes-event` takes `[exports origin]` (`assets.cljs:633`); analytics origin
  `"workspace:shortcuts"` is asserted in the tests.
- The request-id refactor is consistent: `initialize-export-status` only writes when
  `(= request-id (get-in state [:export :id]))` (`assets.cljs:231`), `clear-export-state` ignores
  a non-matching id (`:130-137`), and `ongoing-tasks` is keyed by `[:export request-id]`. This
  fixes a real stale-response race without changing the widget's public behavior.
- Tests cover the guards, preset passthrough, route selection, and analytics, and register the
  new shortcut test.

## Verdict

`1 FAIL — shortcut collides with Chromium Ctrl+E — shortcuts.cljs:607 + EvaMarco CHANGES_REQUESTED`

`2 FYI — single local export may drop its suffix — assets.cljs:716-720 vs worker/exports.cljs:131-137`

`3 PASS — request-id refactor and selection guards are sound — assets.cljs:231/618/709-714`

## Verification limit

Diff-only review. Source reads came from raw `develop` and PR-head files via `curl` plus the 960-line
diff via `gh`; no ClojureScript toolchain, render-wasm runtime or browser locally. Finding 2 is a
source-contract inference, not a reproduced run; it is marked FYI for that reason.

## Activity

- 2026-11-20 — Read the full diff, verified `export-target`, `request-export`,
  `export-shapes-event`, `get-selected-ids`/`lookup-shape`, and the worker filename contract against
  raw source; read the existing maintainer review; wrote this record. No code, no fork branch, no
  review posted.
