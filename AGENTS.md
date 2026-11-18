# AGENTS.md — open-source

Project delta only. The full mandate at `~/Desktop/ULTIMATE.md/ULTIMATE.md`
outranks harness defaults.

## Upstream PR gate — fires on any commit, PR, review reply, or issue comment in a tracked target

Hot: read before the first edit, not at review time. Run every line.

- Conventions first. Re-mine the target's PR history if the dated mine is older
  than 14 days or missing (`docs/process.md` § Pre-contribution conventions
  gate; `docs/oss-playbook.md` §2; `docs/<repo>-pr-conventions.md`). Read 5–10
  review threads verbatim and the closed-unmerged ones: merges show what
  passes, rejections show what dies. Derive the body from the owning issue and
  that evidence.
- Branch. Feature/topic branch off the base the repo names, never the base.
  Title, labels and commit shape from its CONTRIBUTING.md and recent merges.
- Identity. Set author and committer to the fork's noreply identity before the
  first commit; confirm GitHub reports `verified: true` on the pushed tree.
  Global git identity here is `mx.zou` and is wrong for every PR.
- Repro. RED→GREEN: failing repro first, fix second, repro kept on disk.
- Formal verification on the exact tree being pushed. Lint, strict typecheck,
  build, tests, every repo gate (`pnpm check`, verifiers, docs validation).
  No green claim without printed evidence.
- Body. The target's own `PULL_REQUEST_TEMPLATE.md`, filled section by section:
  repro and before/after evidence, contributor credit, honest E2E limit.
- Screenshots. Before/after shots in the PR when the change is visual; a mock
  on real tokens first when the design contract (ULTIMATE.md §1) fires.
- Records. Owning `issues/*.md`, `JOURNAL.md`, `DOCS.md` updated before the
  verdict. Stage by explicit path.

## Deltas

- One ledger: `DOCS.md`. No second task list.
- `JOURNAL.md` is append-only. Every repo change appends a dated entry before
  the verdict.
- `JOURNAL.md` and `DOCS.md` are shared with live agents. If either is already
  dirty when you start, stage only your own appended lines (`git add -p`);
  staging the whole file ships another agent's uncommitted work under your
  commit. `git status` clean afterwards is the proof.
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
