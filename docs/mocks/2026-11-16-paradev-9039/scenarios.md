# Scenarios — Paradev issue #9039

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Top-bar Changes button (baseline)

**Setup:** User clicks the top-bar Changes button. `changesOpenTarget = "tab"`.

**Steps**

1. `openChangesPane` reads `changesOpenTarget`.
2. It opens a new tab (or reuses an existing Changes pane) per the setting.
3. This is the only read site for the setting in the unfixed build.

**Before:** The setting is honored. The top-bar path works.

**After:** Unchanged. The new helper is not needed on this path. This scenario
is the baseline that shows the asymmetry with the per-file path.

**Evidence:** `useWorkspacePaneOpeners.ts` — `openChangesPane` read site; no
regression in the fixed build.

## S2 — Per-file click with no existing diff pane

**Setup:** User ordinarily clicks a changed file in the Changes sidebar. No
diff pane is open. `changesOpenTarget = "tab"`; the click policy returns
`openInNewTab = false`.

**Steps**

1. `openDiffPane` is called from the per-file path.
2. The click policy returns `openInNewTab = false`.
3. No existing diff pane is found to reuse.
4. With false, the path falls through to `state.openPane(...)`.
5. `state.openPane(...)` splits the active tab.

**Before:** The active tab is split. The "tab" setting is ignored.

**After:** The path calls `shouldOpenDiffInNewTab`. With `changesOpenTarget =
"tab"`, the helper returns true and a new tab opens. The setting wins over the
click policy's default false.

**Evidence:** Red test in `shouldOpenDiffInNewTab.test.ts` — failed before the
helper existed, passes after. Commit `eca8284c0`, three files +40/−1.

## S3 — Explicit new-tab click

**Setup:** User cmd/middle-clicks a changed file. `changesOpenTarget = "pane"`
(the default), so the setting alone would not request a tab.

**Steps**

1. The click carries an explicit new-tab intent.
2. `shouldOpenDiffInNewTab` receives the explicit flag.
3. The helper returns true regardless of the setting.
4. A new tab opens.

**Before:** The click policy's `openInNewTab = true` opens a new tab.

**After:** The helper's explicit-click branch returns true; a new tab opens.
The behavior is unchanged, but it now flows through the same helper.

**Evidence:** `shouldOpenDiffInNewTab.test.ts` — 3 pass, 0 fail. Constraint
that holds in both builds.

## S4 — Existing diff pane open

**Setup:** A diff pane for another file is already open. User ordinarily
clicks a changed file.

**Steps**

1. `openDiffPane` is called from the per-file path.
2. An existing diff pane is found.
3. The pane is reused for the new file.
4. No tab split occurs.

**Before:** Existing pane reused; no split.

**After:** Unchanged. The helper governs the new-tab decision; the reuse path
still takes priority when a diff pane exists. No new split is introduced.

**Evidence:** Helper reuse boundary; constraint holds in both builds. Guards
against the fix causing an extra tab on every click.

## Boundaries

- Fix covers the per-file open path and the top-bar path through one helper.
- All cross-referenced PRs were closed at check time; no maintainer merge.
  Bot triage identified the exact code path; no maintainer comment.
- Gates: helper test 3 pass / 0 fail, lint exit 0, typecheck 42/42.
- No other behavioral gaps were recorded in the source facts.
