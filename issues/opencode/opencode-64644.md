# opencode #64644 — Home replaces a selected clone directory

Status: PUBLISHED 2026-11-18 as PR #64672, open, against `anomalyco/opencode:dev`.
Local branch `keep-clone-directory` in `~/Desktop/opencode`, commit `c56baf7`.
Fork `stussysenik/opencode` branch `keep-clone-directory`. Issue:
https://github.com/anomalyco/opencode/issues/64644
PR: https://github.com/anomalyco/opencode/pull/64672

## Selection evidence

- Issue open, `reproduced`, last updated 2026-11-17. Bot reproduced on 2.2.7 and
  `dev` `79bd2c6`: adding a sibling clone selected the canonical checkout, and
  new sessions opened in that folder.
- No open PR referenced the issue when work started; no verbal claim in the
  issue comments. Checked with
  `gh pr list --repo anomalyco/opencode --state open --search 64644`.
- Nearby candidates were rejected as claimed: #64405 (verbal claim), #64420
  (focused patch in comments), #63250 and #63359 (author patches), #63613
  (already green on current `dev`).
- `docs/opencode-conventions.md` is dated 2026-11-18, so no re-mine was due.
  Recent review threads and closed-unmerged PRs were read before the edit.

## Fix

Three RED→GREEN vertical slices, each with a test written first:

1. `home/machine.test.ts`: a stored sibling clone directory stays selected when
   the server lists only the canonical worktree. RED: directory dropped.
   GREEN: ready state carries the chosen directory; an empty used-project list
   still clears it.
2. `home/projects/add.test.ts` (new): adding a clone returns the server's
   project id with the chosen directory, and `touch` uses that directory.
3. `home/projects/start.test.ts` (new): new-session resolution keeps the
   chosen directory with the canonical project's identity. `home/model.ts`
   reuses the same resolver for Home's new-session action.

Fixes: `machine.ts`, `model.ts`, `projects/add.ts`, `projects/start.ts` plus
three test files. No visual or layout change; only the selected directory value
changes, so the PR body says so instead of attaching screenshots.

## Gates

- Focused tests: 15 pass, 0 fail.
- `packages/app` unit suite: 2774 pass, 0 fail.
- `bun run check` 35/35; package typecheck clean; oxlint clean on changed files
  except one accepted anti-slop warning for the necessary mocked-context
  assertion chain in `add.test.ts`.

## Records

- CLA none; no signing gate in this repo. Local git identity set to
  `stussysenik <35629779+stussysenik@users.noreply.github.com>` before the
  commit.
- No claim comment posted; no reviewer reply yet. Re-check PR checks and bot
  review before any merge claim.
