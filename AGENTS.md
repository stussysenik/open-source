# AGENTS.md — open-source

Project delta only. The full mandate at `~/Desktop/ULTIMATE.md/ULTIMATE.md`
outranks harness defaults.

## Deltas

- One ledger: `DOCS.md`. No second task list.
- `JOURNAL.md` is append-only. Every repo change appends a dated entry before
  the verdict.
- One dated line per change: the decision plus a pointer to the owning
  `issues/*.md` record. No transcripts or verification detail. Supersession is
  a new line, never an edit.
- Track OSS targets in `targets/`. Do not copy their code here.
- One clone per fork. Worktree only for a second in-flight PR in the same fork.
- Layout is the contract: `docs/structure.md`. Files land in the folder it
  names for their type; a new top-level entry or `docs/` subfolder needs
  owner yes.
- `notes/` is owner-written markdown. Never edit, rewrite, or migrate it; ask first.
- Commits: `type(scope): three lowercase words`.
- This repo is shared with concurrent agents. Stage by explicit path, never
  `git add -A` or `git add .`. Read `git status` first; other tracks' files stay
  on disk, unstaged and unowned by this change. One track per commit.
