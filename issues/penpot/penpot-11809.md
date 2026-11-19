# penpot #11809 — review: export selected objects with saved presets

Upstream: https://github.com/penpot/penpot/pull/11809
Target repo: penpot/penpot · Area: frontend export data (`assets.cljs`, new `selection.cljc`, shortcuts, File menu, tests, en/es .po) · Action: review only
Status: review posted 2026-11-19 (COMMENTED, no code changed)

## Links

- PR: https://github.com/penpot/penpot/pull/11809 — MERGEABLE/BLOCKED, base `develop@7ecf48c5`, head `minwookshin:issue-11682@de5064ca`, +432/−13 in 9 files, labels `community contribution`, `WG adoption`, AI-assisted (Codex)
- Spec: https://github.com/penpot/penpot/issues/11682 — open; asks for a remappable shortcut to export the currently selected object with its configured settings; "Ctrl + E or another appropriate configurable shortcut"
- Local diff: `/tmp/pr11809.diff` (616 lines)
- Posted review: `gh pr review 11809 --comment --body-file` as `stussysenik`, review id 5968156489, confirmed via `GET /pulls/11809/reviews`

## What the PR does

Adds an `Export selection` File-menu item and a new default shortcut (Cmd/Ctrl+Alt+Shift+E) that exports the current selection using each shape's saved export presets. New pure `plan-export` in `selection.cljc` returns `:empty-selection` / `:missing-settings` / `:busy` / `:ready`; `export-selected-shapes` in `assets.cljs` emits info notifications for the first three and runs the export for `:ready`. Single-server exports get name+suffix precomposed; WASM and batch paths append suffix in the exporter.

## Review verdict

Core shortcut delivered; COMMENTED review with two reconcile items and three judgement calls.

Standards:

- No hard violations. `:sparkles:` title imperative/capitalized/no-period/53 chars and `issue-11682` branch both meet `CONTRIBUTING.md:106-113,125-129`; nested `ds/alt`+`ds/meta-shift` and `workspace:menu`/`workspace:shortcuts` origins follow the shortcuts idiom.
- Verified `:enabled true` is NOT a saved-preset override: it is a transient modal checkbox flag toggled in `ui/exports/assets.cljs:38-71`, and `show-workspace-export-dialog` already assocs `:enabled true` (`assets.cljs:156-164`). Discarded the subagents' leading finding on this.
- Judgement: `plan-export` docstring says the transport owns name+suffix combination, but combination happens in `export-selected-shapes` (a data event) and differs per path; blank-name fallback duplicated between `selection.cljc:123-125` and `normalize-export` (`assets.cljs:96`); existing `.po` source refs `assets.cljs:388,:564` stale after the inserts.

Spec:

- Reconcile 1: body says default shortcut and mixed-selection policy "remain proposed for maintainer discussion", but the code ships a concrete default, label, remap test, and pins the policy in `mixed-selection-exports-only-configured-shapes`.
- Reconcile 2: `export-selection-downloads-single-preset-with-suffix-once` mocks `repo/cmd!`, so it checks only outgoing params (`:name "Icon@2x"`, retained `:suffix "@2x"`), not the downloaded filename. The "server expects the full name" comment is not backed by the exporter source: `exporter/src/app/handlers/export_shapes.cljs:137-159` (`assoc-file-name`) composes `filename = name + suffix + ext` for every export, single ones included. Asked to confirm the server contract and add a real-exporter test, or drop the precomposition.
- Verification note: screenshots "not re-recorded for this merge", reported test run on develop `e20a0d748` while base is now `7ecf48c5`; asked to re-capture for the UI-visible change.

## Verification limit

Diff-only review. Shortcut conventions, export pipeline, `:enabled` semantics and the backend suffix path verified from primary sources on develop and at the PR head via `gh api contents` and GitHub code search, including `exporter/src/app/handlers/export_shapes.cljs`. No Clojure toolchain or frontend `node_modules` locally, so the frontend export-selection suite was not run; CI must confirm the assertions.

## Activity

- 2026-11-19 — Read the full 616-line diff, verified shortcuts/exports pipeline and the exporter `assoc-file-name` suffix composition, discarded the invalid `:enabled`-override finding against `show-workspace-export-dialog`, and posted a COMMENTED review on PR #11809 leading with the body-vs-code default/policy mismatch and the mock-only single-server suffix verification. No code, no fork branch, no merge.
