# penpot #13193 — review: center disabled invite button and fix light-theme label contrast

Upstream: https://github.com/penpot/penpot/pull/13193
Target repo: penpot/penpot · Area: dashboard empty state + DS primary button (`team.*`, `buttons/_buttons.scss`) · Action: review only
Status: COMMENT review posted 2026-11-20 after owner yes; verified on `GET /pulls/13193/reviews`

## Links

- PR: https://github.com/penpot/penpot/pull/13193 — open, base `staging`, head
  `eva-fix-disabled-invite-button@a5d2d9484f`, +12/−0 in 3 files
- Closes: https://github.com/penpot/penpot/issues/13171 (light-theme disabled label contrast) and
  https://github.com/penpot/penpot/issues/13173 (disabled invite button off-center)
- Local diff: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/pr13193.diff` (45 lines)
- Reviews at time of read: none (3 commits, 0 review comments, 1 coverage-bot issue comment)
- PR body states AI-assisted with `AI-assisted-by: claude-opus-5-5`

## What the PR does

Two independent visual fixes for the empty invitations state when the profile cannot invite:

1. `team.cljs:876-880` adds `:class (stl/css :empty-invitations-tooltip)` to the `tooltip*`
   wrapping the disabled invite button. `team.scss:420-422` defines that class as
   `margin-inline: auto` to center the trigger inside `.empty-invitations`.
2. `buttons/_buttons.scss:73-76` overrides `--button-disabled-fg-color` under `:global(.light) &`
   in `%base-button-primary`, so a disabled primary button's label uses
   `--color-accent-tertiary` in the light theme only.

## Findings

No blocking finding. Both fixes are wired correctly in source; the diff matches the PR body.

- `tooltip*` accepts `:class` (`tooltip.cljs:188`, schema `schema:tooltip`) and applies it to the
  trigger div alongside `(stl/css :tooltip-trigger)` (`tooltip.cljs:313`). The trigger is
  `display: grid; inline-size: fit-content` (`tooltip.scss:166-171`), which the parent's
  `text-align: center` (`team.scss:406`) cannot center; `margin-inline: auto` does. The class
  resolves against `team.scss`, same basename as the ns `app.main.ui.dashboard.team`, where the
  existing `:empty-invitations` / `:btn-empty-invitations` classes already come from.
- Before the color fix, light-theme disabled label `--color-background-secondary` = gray-200
  `#e8eaee` (`colors.scss:52,88`) sat on disabled bg `--color-accent-primary-muted` =
  purple-200 `#e1d2f5` (`colors.scss:64`), about 1.2:1 contrast. The override uses
  `--color-accent-tertiary` = purple-600 `#8c33eb` (`colors.scss:66`), about 4.6:1. Dark theme is
  untouched because the override is `.light`-scoped.
- `:global(.light) &` is an established pattern here: `colors.scss:62`, `subscription.scss:214`,
  `organization_team_switch.scss:190`, `nitrate_form.scss:107`. `.light .button-primary` has
  higher specificity than `.button-primary`, so the override wins over the placeholder's base
  declaration (`_buttons.scss:67`).

FYI, not a defect: the color change is global in the light theme, not scoped to the invite button —
`.button-primary` and `.icon-button-primary` both `@extend %base-button-primary`
(`button.scss:20-22`, `icon_button.scss:22-24`). The PR body already states this and attributes it
to design ("as design asked"). Both changes are visual; the compare image in the PR body is the
only proof, so the color contrast and centering were not re-verified in a browser here.

## Verdict

`1 PASS — tooltip* forwards :class to a fit-content grid trigger — tooltip.cljs:188, :313; tooltip.scss:166-171; team.scss:406, :420-422`

`2 PASS — light-theme disabled label moves from ~1.2:1 to ~4.6:1 — colors.scss:52,64,66,88; _buttons.scss:66-67,73-76`

`3 PASS — override is .light-scoped and outranks the base declaration — colors.scss:62; subscription.scss:214; organization_team_switch.scss:190; nitrate_form.scss:107`
