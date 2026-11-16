# Lessons

Read at session start. Owner corrections land here, one dated line each.

- 2026-11-16 — Scope approval is not PR approval. Never push, open a PR, or
  post to reviewers until the owner says so explicitly; the owner writes the
  PR message. Paradev `AGENTS.md:266` requires user authorization for exactly
  these actions.
- 2026-11-16 — Do not present our house rules as upstream convention. I put
  "one concern, three files" into a checklist I called the upstream template;
  the real upstream checklist has four fixed items from
  `.github/pull_request_template.md`, and upstream only says "one change per PR".
  Corrected in `docs/paradev-conventions.md`.
- 2026-11-16 — Two repos reuse #9481. The owner linked Paradev PR #9481 and I
  read it as the open-design issue. Always qualify the repo and the kind
  (issue or PR) before acting on a bare number.
- 2026-11-16 — `git add -A` in the shared open-source repo swept another agent's
  TypeGPU files into my commit. Stage explicit paths only; if a shared file like
  `JOURNAL.md` also holds their lines, stage a HEAD-plus-my-line version by path
  and restore the live file afterward. I split the mixed commit.
