# Paradev #9039 — Changes sidebar file click ignores open target

- Issue: https://github.com/ParadevAI/Paradev/issues/9039
- State: open, unassigned, all cross-referenced PRs closed at check time.
- Signal: bot triage identifies the exact code path and the setting ignored.

## Root cause

`useWorkspacePaneOpeners.ts` reads `changesOpenTarget` only in
`openChangesPane` (the top-bar button). The per-file path `openDiffPane` uses
the click policy's `openInNewTab = false` on an ordinary click, so with no
existing diff pane it falls through to `state.openPane(...)` and splits the
active tab.

## Change

- Commit `eca8284c0` `fix(desktop): honour changes open target` on local branch
  `fix/changes-open-target`, from pristine `db5c02dd6`. No push, no PR.
- New pure helper `shouldOpenDiffInNewTab`: an explicit new-tab click or a
  `"tab"` Changes open target opens a new tab. The setting wins over the click
  policy's default `false`.
- Three files, 40 insertions, 1 deletion.

## Verification

- Red first: the helper test failed before the helper existed.
- `shouldOpenDiffInNewTab.test.ts` — 3 pass, 0 fail.
- `bun run lint` exit 0; `bun run typecheck` 42/42.
