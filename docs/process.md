# Contribution process

Objective: two merged Paradev PRs, each small enough for a maintainer to read in
one sitting. Decision rationale: `docs/decisions/ADR-001.md`.

This file is the how. `DOCS.md` is the ledger. `JOURNAL.md` is the why and the
review record.

## Roles

- Implementer — writes code, runs checks, produces evidence.
- Reviewer — a separate pass with fresh context; never the same pass that wrote
  the code.
- Owner — decides one-way doors, grades user-visible evidence, and is the only
  one who authorizes pushes, PR creation, and reviewer replies. The owner
  writes the PR message. Visual correctness is never self-graded.

## Definition of ready

Before any branch exists, all six must hold:

- Issue is open and unassigned.
- `gh search prs --repo ParadevAI/Paradev --state open -- "<keywords>"` returns
  no matching open PR. Keyword search is evidence, not proof; recheck at PR time.
- The fix fits one conventional commit and one concern.
- The diff is the smallest that proves the fix. Touch the fewest files; no new
  file, abstraction, or drive-by edit unless no seam exists. Count the files
  before coding and hold that number.
- A reproduction path exists: a screenshot, a failing test, or exact clicks.
- No design, schema, or architecture decision. Those need maintainer agreement
  in the issue first.
- The change does not touch generated plugin manifests or DB migrations.

## Branch model

- Clone: `~/Desktop/paradev`, upstream `ParadevAI/Paradev`, branch from `main`.
- PR 1: `fix/sidebar-pinned` (issue #9271).
- PR 2: worktree at `~/Desktop/paradev-link`, branch `fix/wrapped-link`
  (issue #9669).
- One branch per PR. Never stack one PR on another.

## Work loop per PR

1. Reproduce first. Save the before screenshot or the failing command output.
2. Find the existing seam before writing a new file. Fit before build.
3. Smallest change that makes the repro pass. No drive-by refactors.
4. Run every gate in the table below. Record exit codes.
5. Capture after evidence through the real UI, not injected DOM state.
6. Self-review the full diff.
7. Adversarial review pass.
8. Ask the owner to confirm the screenshots.
9. Only after explicit owner authorization, open the PR with the owner's
   message. Monitor CI the same day. Drafts are for review, never posted.

## Verification gates

All commands run in the affected worktree. A gate is green only with captured
output; no claim without it.

| Gate | Command | Pass condition |
|---|---|---|
| Lint | `bun run lint` | exit 0, zero warnings |
| Types | `bun run typecheck` | exit 0 |
| Tests | `bun run test` | exit 0 |
| i18n | `bun run check:i18n` | exit 0 only if strings changed; commit regenerated catalogs |
| Visual | CDP screenshot of the real app | owner confirms before/after |

If a gate is red: read stderr, backtrack, repair, rerun. A red gate is never
handed off. Never bypass the compiler or silence it with `any`.

## Review protocol

R1 — self-review. Read the whole diff as if it came from someone else. Check:
one concern, no unrelated edits, no new flag bolted onto an existing function,
no comment that restates code, no generated file hand-edited.

R2 — adversarial. Fresh context. Try to break the change: wrong assumption,
edge case, regression in the adjacent path, missing state. End with a numbered
verdict:

`1 PASS/FAIL — claim — evidence`

A would-be PASS must name the strongest contrary case and answer it. Severity
labels: Nit / Optional / FYI / Blocking. A Blocking finding stops the PR.

R3 — owner. Confirm the visual evidence and the PR description before opening.
This is the only self-grading ban that matters here.

Record each review in `JOURNAL.md` with the date, the verdict, and the evidence.

## PR package

Title: `fix(desktop): <concrete result>` or `fix(mobile): <concrete result>`.

Body, in this order:

```
Fixes #<issue>

<one or two sentences: what changed>

Before: <screenshot>
After: <screenshot>

Verified: bun run lint, bun run typecheck, bun run test
Exit codes: 0 / 0 / 0

Risk: none | <named risk and why it is acceptable>

[x] one concern
[x] allow edits from maintainers
[x] CLA signed
```

Short and factual. No essay, no generated rationale, no claim without a
command behind it.

## After opening

- Check the PR the same day; answer review comments the same day.
- If CI fails, fix in the same branch and rerun all gates.
- If a maintainer closes the PR, log the stated reason in `JOURNAL.md`. Do not
  reopen the same change without new evidence.
- On merge, record the commit SHA and the review outcome in `JOURNAL.md`, then
  tick the task in `DOCS.md`.

## Merge authority

- Auto-merge is a maintainer-only setting. A fork contributor cannot enable it,
  and when enabled it only queues the merge until required checks and approvals
  pass — it bypasses nothing.
- #9821 could not merge: CLA Assistant failed (CLA unsigned), CodeRabbit failed,
  no maintainer approval, and the PR was closed at the owner's request.
- The contributor never merges their own PR here. A maintainer squash-merges it
  using the PR title as the commit subject.
- The fix commit now lives on local branch `fix/sidebar-pinned`; fork `main`
  still holds it too, which is a deviation from the one-branch-per-PR model.

## Definition of done

All four: CI green observed, PR merged, journal entry with SHA, ledger task
ticked. A green you did not watch print is not done.

## Failure handling

- Claim collision: stop that track, journal the conflict, do not compete.
- Red gate: repair and rerun; never suppress it.
- Scope creep: open a second issue instead of widening the PR.
- Changed mind: new dated journal entry marking the old decision superseded.
