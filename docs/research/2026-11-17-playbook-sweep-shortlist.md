# Target sweep through the playbook gate (2026-11-17)

Gates applied: (§2) recent merged-PR activity + community merge lane open,
(§7) signature gates, (§10) budgets, DOC freshness, repo health. Primary
sources: live `gh pr list --state merged` pulls 2026-11-17; prior merge-speed
measurements (`targets/shortlist.md`).

| Repo | Last merges (2026-11-17) | Community lane | Verdict |
|---|---|---|---|
| onlook-dev/onlook | #3129 (2026-07-22, last non-maintainer PR-class merge) then only maintainer docs; #3147 today = docs | Dormant ~4 months | **REJECT, reaffirmed** — scan measured history, not present maintenance |
| fuma-nama/fumadocs | #3856/#3857 (pjborowiecki, 2026-11-14, fix(core)/fix(ui)) merged alongside fuma-nama's daily merges | Open, small fixes, same-day | **ADOPT** — strongest next candidate; needs its own conventions mine before first contribution |
| thesysdev/openui | #1652/#1653/#1660 (2026-11-16/17, ankit-thesys, abhithesys — org members?); "app/thesys-pr-creator" bot merges | Unclear if community lane real (authors may be org) | **HOLD** — verify author_association before any commitment |
| reduxjs/redux-devtools | #2149–#2151 (Methuselah96, maintainer, 2026-11-09/10) | Maintainer-only cadence; no external community | **REJECT** — merged ≠ community lane |
| nexu-io/open-design | active via bots (#9512/#9513 backports 2026-11-17); ours #9481 fix `fdc80b8` local; mine pending | Open — our pending review | **TRACKED, active** |
| penpot/penpot | #13102/#13106 (niwinz, elenatorro/cocotime, 2026-11-17) | Open — real multi-author merges this week | **WATCH** — strong lane; large repo; decide if we take it |
| anomalyco/opencode | #64370–#64410 (2026-11-17; arvsrn, MrMushrooooom, rekram1-node all merged same day) | Open, same-day, highest volume of any candidate | **WATCH** — verify CLA/CI/CONTRIBUTING before first contribution |
| storybookjs/storybook | #37487/#37488 in review (ours); BOARDED — mine running | Closed to new tracks for now | **TRACKED, active** |
| ParadevAI/Paradev | ours #9821 awaiting human review (CLA PASS) | Tracked | **TRACKED, active** |
| software-mansion/argent | ours #2001 reviewed; rebase pending owner yes | Tracked | **TRACKED, active** |
| software-mansion/TypeGPU | #3251 fix local; mine running | Tracked | **TRACKED, active** |

Prior listed rejects unchanged: shadcn-ui/ui, radix-ui/primitives, nuxt/nuxt,
mui/material-ui, immich-app/immich (LLM ban), PostHog (fork PRs can't merge),
mistralai/mistral-vibe (no community PRs).

Method note: `gh pr list --state merged` shows recent merges; author_association
must be read per PR before treating a lane as open (openui's last three authors
could be org members; unverified). Merged-today ≠ community-friendly — the gate
needs CONTRIBUTING.md + the last ~30 community PRs per repo before commitment.
