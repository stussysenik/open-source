# Implementation Plan: two-track AI/ML contribution push (langfuse + logfire)

Source spec: owner directive 2026-11-19 — "continue working on langfuse ... work on
logfire and langfuse". Research: `docs/research/2026-11-19-llm-observability-repos.md`.
Conventions: `docs/langfuse-pr-conventions.md`.

Task list target: `DOCS.md` `## Tasks` — AGENTS.md §14 names one ledger per project,
so this file holds the plan and the ledger holds the checkable items. No second task
file.

> **SUPERSEDED 2026-11-19 — lane triage closed this plan.** No unclaimed, locally
> reproducible, in-scope bug lane remains in langfuse-python or logfire. #20340 is
> fixed on main (PR #1974), #1799 is disproved by repro, #2706 is hosted-server-only,
> #1516 is blocked in Pydantic, and #2549 → PR #2585 / #1737 → PR #2086 are claimed.
> The lane picks and Phase 2/3 tasks below are historical only — do not execute them.
> Verdict and fork: `docs/research/2026-11-19-two-track-lane-triage.md`.

## Context

Two AI/ML observability tracks run in parallel. langfuse PR #20456 is open, green,
CLA-signed and blocked only on a maintainer click; the agent cannot merge, ping or
publish without owner approval. Logfire's headline starter bugs all have open PRs,
so its lane must come from the unclaimed recent queue. Neither repo has a local
clone.

```mermaid
flowchart TD
    A[Owner approves lanes] --> B[langfuse: #20340]
    A --> C[logfire: #2706]
    A --> E[#20456 maintainer ping - owner posts]
    B --> B1[Clone langfuse-python, mine conventions]
    C --> C1[Clone logfire, mine conventions]
    B1 --> B2[RED repro]
    C1 --> C2[RED repro]
    B2 --> B3[Smallest fix + full gates]
    C2 --> C3[Smallest fix + full gates]
    B3 --> D[Owner-gated PR]
    C3 --> D
```

## Architecture Decisions

- **langfuse second PR = #20340** (`get_prompt(max_retries=0)` still retries).
  Live timeline audit 2026-11-19: unclaimed. Its only cross-reference is unrelated
  PR #1974 (container queries, merged) — a body-mention false positive. The code
  lives in `langfuse/langfuse-python`, not the monorepo, so this is a separate clone
  with its own conventions.
- **logfire first PR = #2706** (OAuth EU-region switch leaves the resource pointing
  at the US host). Live audit: unclaimed, concrete bug, likely a small config fix.
  Rejected: #2789 (two open PRs), #2549 / #2544 / #2237 / #2234 (all claimed),
  #2810 / #2769 / #2705 (features, need design), #2779 (Windows-only CI, unverifiable
  on macOS).
- **No PR is closed.** The 2026-11-19 audit stands: all campaign PRs open, none
  duplicated, 13/13 owning issues open.
- **Owner-gated actions:** PR creation, merges, replies and maintainer pings. Local
  clone, RED/GREEN work and full gates are agent-doable.
- **Verification gates before any PR:** langfuse-python (`pytest` focused + full,
  lint/typecheck per its CONTRIBUTING.md); logfire (`make test`, `make
  test-update-examples`). No green claim without printed evidence.

## Task List

Ordered index; checklists live in `DOCS.md` `## Tasks` under the 2026-11-19 entries.

### Phase 1 — Record the decision
- **T1** Focus expansion + close-none confirmed into `DOCS.md` and `JOURNAL.md`. [x]
- **T2** This plan written; lane claim audit printed. [x]

### Checkpoint: plan approved by owner
- [ ] Owner approves the lane pair above, or names a swap.

### Phase 2 — langfuse track
- **T3** Clone `langfuse/langfuse-python`; mine merged-PR conventions into
  `docs/langfuse-python-pr-conventions.md`. [ ]
- **T4** Open `issues/langfuse/langfuse-20340.md`; write a RED test proving the HTTP
  client still retries at `max_retries=0`. [ ]
- **T5** Smallest fix that passes the default retry count through `request_options`;
  GREEN, full gates, live claim recheck. [ ]
- **T6** Commit, draft owner-gated PR body from mined conventions. [ ]

### Phase 3 — logfire track
- **T7** Clone `pydantic/logfire`; mine conventions into
  `docs/logfire-pr-conventions.md`; confirm #2706 still unclaimed. [ ]
- **T8** Open `issues/logfire/logfire-2706.md`; RED test for the EU-region resource
  host. [ ]
- **T9** Smallest fix, GREEN, `make test` + `make test-update-examples`, claim
  recheck. [ ]
- **T10** Commit, draft owner-gated PR body from the target's template. [ ]

### Checkpoint: both tracks RED→GREEN
- [ ] Focused + full gates green on each exact tree; no PR opened without owner yes.

### Phase 4 — Unblock the existing PR
- **T11** Draft the #20456 maintainer ping for the owner to post; no self-ping. [ ]

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Lane claimed between audit and push | High | Re-check linked open PRs immediately before opening each PR |
| `langfuse-python` has different gates than the monorepo | Med | Mine its CONTRIBUTING.md and merged PRs before writing code (T3) |
| #2706 root cause is server-side, not client config | Med | RED repro first; if it cannot be reproduced locally, park and pick #2769 |
| Fork CI needs maintainer approval (`action_required`) | Med | Report; cannot self-approve |
| No signing key on this machine | Low | Commits unsigned; logfire has no DCO gate found, penpot-style DCO repos do |

## Open Questions

- Approve the pair (langfuse-python #20340 + logfire #2706), or swap one lane?
