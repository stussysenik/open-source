# Problem / solution log

Per-issue context now lives in `issues/`, one file per ticket. The dated
campaign trail stays here.

Append-only and dated. This file holds context and reasoning: how a problem was
framed, what evidence changed the frame, and what was tried. It is not the task
ledger (`DOCS.md`) and not the decision journal (`JOURNAL.md`). A changed mind
is a new dated entry that marks the old one superseded, never an edit.

## Entry template

```
## YYYY-MM-DD — <problem id>

### Problem
One sentence, in the user's terms.

### Context
- YYYY-MM-DD — evidence and where it came from.

### Hypothesis
What we think is true and why.

### Progress
- YYYY-MM-DD — action, result, verdict.

### Solution
The smallest change that resolves the problem.

### Verification
Commands, exit codes, visual evidence.

### Outcome
Merged SHA, or the reason it stopped.

### Links
Detailed briefs, ADRs, PRs, issues.
```

## 2026-11-16 — campaign target and first change

### Problem

Get one PR merged with high odds, using the smallest possible diff, with a
reviewable trail a staff engineer would accept.

### Context

- 2026-11-16 — Scanned 1,032 starred repos and 24 external candidates; measured
  merge latency on 76 repos. Raw data is in `targets/merge-speed.csv`.
- 2026-11-16 — The matrix first ranked onlook: 0.3h median, 91% under 24h,
  43 community PRs. Issue #3142 was open and unclaimed.
- 2026-11-16 — Verification reversed that choice. onlook's last merged PR was
  2026-07-22, its last push 2026-10-21, and `docs.onlook.com/developers` calls
  the repo a retired editor. The 91% figure is history. Rationale:
  `docs/decisions/ADR-001.md`.
- 2026-11-16 — open-design #9377 already had PR #9458; opencode #64100 already
  had PR #64116. Both candidates were claimed.
- 2026-11-16 — Payload measured 85.8h median and 38% under 24h, with about 100
  open PRs and a design review gate. Rejected for pace.
- 2026-11-16 — Paradev pushed the same day and its `CONTRIBUTING.md` documents
  the fast path for small PRs. Scope narrowed to Paradev.
- 2026-11-16 — Scope narrowed again to one change: #9271. #9669 is deferred
  until the first PR lands. Smallest diff is a hard rule.

### Hypothesis

A two-line render guard in the sidebar is the whole defect. Pinned already has
its own collapse flag, so removing the dependency on the Projects flag should
restore independent collapse without a new abstraction.

### Progress

- 2026-11-16 — Forked to `stussysenik/paradev`, cloned a clean `main` at
  `db5c02dd6` into `~/Desktop/paradev`; `origin` = fork, `upstream` = original.
  PASS: `git status` clean on `main`.
- 2026-11-16 — Read issue #9271 and its triage comment. The issue includes
  file paths and line numbers for the suspected cause.
- 2026-11-16 — Found PR #9317, the same fix, closed unmerged on 2026-11-08 by
  its author with no maintainer review. Issue #9271 remains open with no
  closing PR reference. No competing open PR.
- 2026-11-16 — Verified the guard still exists at `DashboardSidebar.tsx:430`
  on current `main`. PASS: read the file in the fresh clone.
- 2026-11-16 — Compared against commit `961cb5a01` (#6871), which decoupled
  Sessions the same way. Pinned was left behind.
- 2026-11-16 — Wrote the review brief at
  `docs/reviews/2026-11-16-paradev-9271.md`. No code written. Awaiting owner
  approval of the three-file scope.

### Solution

Three files, one concern: remove the Pinned render guard in `DashboardSidebar.tsx`,
remove the `workspaces` toggle from the pinned branch of `revealWorkspace`, and
invert the shortcut fixture assertion so Projects stays collapsed.

### Verification

Not started. Planned order: flip the fixture assertion and confirm red, apply
the three-file fix and confirm green, run `bun run lint`, `bun run typecheck`,
`bun run test`, then capture before/after screenshots through the real app and
have the owner confirm them.

### Outcome

Open. No PR yet.

### Links

- Issue: https://github.com/ParadevAI/Paradev/issues/9271
- Prior attempt: https://github.com/ParadevAI/Paradev/pull/9317
- Detailed brief: `docs/reviews/2026-11-16-paradev-9271.md`
- Process and review gates: `docs/process.md`
- Target rationale: `docs/decisions/ADR-001.md`
