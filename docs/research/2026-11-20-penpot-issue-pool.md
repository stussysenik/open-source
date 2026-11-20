# Penpot community-PR pool screen — 2026-11-20

Question: can more clean penpot PRs be opened to build the review window for the
Kaleidos "Software Engineer - Penpot" case?

## Verdict

No clean, granted, unowned penpot bug is available to PR right now. Opening a
draft anyway is negative value: it cannot merge until a maintainer assigns a
milestone.

## Evidence (REST, no search endpoint)

- All 20 `community contribution` open issues screened; all 30 `IOP MCP` open
  issues screened; `good first issue` open set is 3.
- #12992 (pages panel min height) — taken by open PR #12999 (olivia-cruz,
  2026-11-12). Root cause verified in source before this was found:
  `use-resize-hook :sitemap 200 38` in `sidebar.cljs`; title bar 32px +
  margins 12px + one row 32px = 76px minimum. No duplicate PR filed.
- #12493 (LibraryTypography.lineHeight → font-height) — maintainer comment
  2026-10-21: already fixed in develop via #11587. Two sub-bugs named, both
  need a new issue filed by the reporter.
- #12498 (boolean-group text offset) — passed to the rendering team
  2026-10-21 (claragvinola). Internal, no community grant.
- #10528 (`contribution welcome`, MCP pages list empty) — no reliable repro,
  root cause unconfirmed (maintainer analysis names a `:pages` /
  `:pages-index` desync but only guesses the trigger); undefined fix direction.
- Remaining `community contribution` issues carry `WG adoption` or
  `needs definition` — not a contribution grant per `docs/penpot-conventions.md`.
- Several unowned `IOP MCP` bugs exist (#12885, #12406, #12402, #12891) with no
  milestone and no maintainer grant.

## Merge gate

- `.github/workflows/require-milestone.yml` fails any non-draft PR without a
  milestone (confirmed from source on `develop`).
- Both recent external merges had maintainer-assigned milestones: #13068
  (`2.21.0`), #12969 (`2.20.0`).
- Therefore a fresh community PR is a draft until a maintainer milestones it;
  the review window cannot be entered by volume alone.

## Portfolio implication

26 merged PRs overall, 0 in penpot. For a Penpot role, relevance beats volume:
software-mansion work is generic OSS signal and has low marginal value for this
case. The single live penpot draft (#13159) is already written work; the
bottleneck is a maintainer milestone on #13134, not more PRs.
