# Repo structure

The layout is the contract. Read `README.md` and `AGENTS.md` before writing.

## Today — one campaign

```
open-source/
  AGENTS.md              rules, deltas only
  README.md              what, and the layout
  DOCS.md                the one ledger: Active + Tasks
  JOURNAL.md             why, append-only
  docs/
    process.md           how work is verified and reviewed
    problem-solution.md  dated campaign context and progress
    structure.md         this file
    decisions/           ADR-001, one decision per file
    reviews/             dated problem briefs before code
  issues/                one record per issue, Linear-style
    README.md            index and status legend
    paradev-9271.md      active ticket
  targets/               research data, never copied target code
  tasks/lessons.md       corrections, read at session start
  notes/                 owner-written markdown, hands-off
    README.md            signpost only
```

## Why files sit where they do

- Root files are the six roles: what, board, why, rules, learning.
- `issues/` is the per-ticket record. Each file carries links, context, a dated
  activity log, and the outcome. It is the file to reopen later.
- `docs/` holds long-lived process and reasoning, not task progress.
- `targets/` holds measured research data. Never copy a target's code here.
- `notes/` belongs to the owner. The agent never edits it without asking.

## If a second project appears

Do not duplicate the root files silently. Propose the layout and get an owner
yes first; `AGENTS.md` is updated in the same change.

The likely shape is one folder per project with its own ledger:

```
open-source/
  README.md              index of projects
  AGENTS.md              shared deltas
  JOURNAL.md             shared decisions
  projects/
    paradev/
      DOCS.md            this project's one ledger
      issues/
      targets/
      docs/
    next-project/
      DOCS.md            a second ledger, for a second project
      issues/
      targets/
      docs/
  notes/                 still owner-written, hands-off
```

One ledger per project, never two for the same project. A new top-level folder
needs owner yes. `notes/` stays at the root so owner markdown never moves.
