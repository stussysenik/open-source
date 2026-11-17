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

Any new field on a shared API contract ships with a route-level round-trip
test (PUT then GET through the real HTTP handler), red-run against the
unpatched route first. Layer-only tests (db helper, client store) cannot see a
field dropped at the HTTP seam — open-design PR #9490 lost
`designFilesTabHidden` there while every local gate was green.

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

Title, body, CLA, checks, screenshots, and merge rules are specified in
`docs/paradev-conventions.md`. That is the only home for upstream format.
Short and factual. No essay, no generated rationale, no claim without a
command behind it.

## After opening

- Check the PR the same day; answer review comments the same day.
- If CI fails, fix in the same branch and rerun all gates.
- If a maintainer closes the PR, log the stated reason in `JOURNAL.md`. Do not
  reopen the same change without new evidence.
- On merge, record the commit SHA and the review outcome in `JOURNAL.md`, then
  tick the task in `DOCS.md`.

## Definition of done

All four: CI green observed, PR merged, journal entry with SHA, ledger task
ticked. A green you did not watch print is not done.

## Failure handling

- Claim collision: stop that track, journal the conflict, do not compete.
- Red gate: repair and rerun; never suppress it.
- Scope creep: open a second issue instead of widening the PR.
- Changed mind: new dated journal entry marking the old decision superseded.

## Pre-contribution conventions gate

Before any commit, PR, review reply, or issue comment in a tracked target
(argent, paradev, open-design, storybook, typegpu), the contributor must pass
this gate — written after #2001 shipped a regression a reviewer found from a
repo whose conventions we hadn't studied:

1. Read the repo's conventions doc and per-clone skill
   (`docs/<repo>-conventions.md` or its `docs/research/` precedent; clone-side
   `.opencode/skills/<repo>-maintainer-conventions/SKILL.md`).
2. It must be current: re-derived from that repo's ~30 most recently merged
   community PRs (see `~/.agents/skills/oss-repo-conventions/SKILL.md` § Refresh
   protocol). If the mine is older than 14 days — or doesn't exist — run the
   mine first. Picking up a repo for the first time means the mine IS the
   first task.
3. Extract and check off, per repo: hard gates (CI checks that block),
   title/body shape, who reviews, what they flag, merge method (merge vs
   squash), maintainer-only labels, fork CI rules.
4. Check the live PR labels before any response plan: `agent-scan:automated`
   means a real person must answer in-thread within 3 days; the agent drafts,
   the owner posts. Never let an LLM speak for the author.
5. Only then branch. A PR opened without this gate is refused here.

The rule exists because reviews are learned, not inherited: `docs/research/`
holds the evidence; `tasks/lessons.md` carries the corrections; the skills
carry the index. None of it loads itself — the gate does.
