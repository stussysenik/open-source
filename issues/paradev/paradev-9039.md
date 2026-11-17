# Paradev #9039 — Changes sidebar file click ignores open target

- Issue: https://github.com/ParadevAI/Paradev/issues/9039
- State: open; superseded 2026-11-17 — open PR #9130 fixes it (see activity log).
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

## Activity

- 2026-11-17 — Re-checked all 739 open PRs (title/body map). Open PR
  #9130 by ganeshmshetty (2026-10-30, "Fixes #9039", with tests) covers this
  issue; open PR #9052 (saddlepaddle) removes the `changesOpenTarget` setting
  entirely. Issue timeline also cross-references #7940 (open), #9199 and #9204
  (closed) — body scan exonerates all of them except #9130. The local
  `fix/changes-open-target` branch duplicates #9130; do not publish. The earlier
  "all cross-referenced PRs closed" check missed #9130 — timeline checks miss
  body-only and reopened links; use the open-PR body/title map only.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Closed, not taken (superseded — upstream #9130 fixes it; our local attempt eca8284c0 marked duplicate).
