# open-source

Campaign repo for open-source contribution work: target selection, issue triage,
PR log, and evidence.

The global mandate lives in `~/Desktop/ULTIMATE.md/ULTIMATE.md`. This repo
carries deltas only.

## Layout

- `DOCS.md` — Active board and Tasks ledger
- `JOURNAL.md` — why decisions were made, append-only
- `LEARNING.md` — the learning log, append-only
- `AGENTS.md` — rules for this repo
- `docs/process.md` — how work is verified and reviewed
- `docs/paradev-conventions.md` — upstream Paradev issue/PR/CLA/check format
- `docs/storybook-pr-conventions.md` — upstream Storybook PR body/template/check format
- `docs/storybook-playbook.md` — one-page runbook from issue pick to maintainer reply
- `docs/typegpu-pr-conventions.md` — upstream TypeGPU title/body/check/review standard
- `docs/ant-design-pr-conventions.md` — upstream ant-design base/changelog/forbidden-path/CI rules
- `docs/decisions/` — numbered ADRs, one decision per file
- `docs/reviews/` — dated, reviewable problem briefs before code
- `docs/mocks/` — one full treatment per open issue; `docs/mocks/README.md` indexes all 13
- `docs/problem-solution.md` — dated campaign context and progress
- `docs/structure.md` — current layout and the multi-project shape
- `issues/` — one record per issue, sorted into a per-repo folder (`paradev/`,
  `storybook/`, `typegpu/`, `open-design/`, `argent/`), with `README.md`
  as the link-only rundown per repo
- `notes/` — owner-written markdown, hands-off
- `targets/shortlist.md` — selected and rejected repos
- `targets/issues.md` — concrete first issues
- `targets/merge-speed.csv` — 76 measured repos, raw data
- `targets/matrix.md` — blank scoring matrix to fill in
- `targets/research-log.md` — method and policy findings
- `tasks/lessons.md` — corrections, read at session start

## Work model

One clone per target fork. A worktree is only for a second in-flight PR in the
same fork.
