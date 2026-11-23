# Paradev #6698 — replayed terminal queries type junk into the shell

- Issue: https://github.com/ParadevAI/Paradev/issues/6698
- State: open, `bug`, unassigned; no open PR references it (re-verified 2026-11-17 against all 739 open PRs).
- Signal: detailed bot triage with exact code path and a reproduction; no
  maintainer comment. Severe user-visible bug in the core terminal path.
- Why this target: highest merge odds among unclaimed issues. #9753 is fixed by
  merged #9776; #9178, #6822, #9608, #9417 and #4987 all have live open PRs;
  #8814 is intentional, locked-in behaviour; #9200 is fixed on main by the V2
  TUI plugin.

## Root cause

The host stores unmodified PTY output in the catch-up ring. A reattaching
renderer replays those bytes and its xterm answers any terminal queries they
contain (DSR `ESC[6n`, DA `ESC[c`, XTVERSION `ESC[>0q`, DECRQM `ESC[?1$p`, OSC
colour queries). The replies travel through `onData` as terminal input and land
at a shell prompt whose program is gone. Agent CLIs query on every repaint, so
a 2 MiB tail replay can inject hundreds of replies at once.

A live query must still be answered, so the fix applies only to replay bytes.

## Change

- Commit `5dc64843e` `fix(terminal): silence replayed queries` on local branch
  `fix/replay-query-sanitize`, from pristine `db5c02dd6`. No push, no PR.
- New pure helper `sanitizeReplayedQueries` in
  `packages/host-service/src/terminal/replay-query-sanitizer.ts`. It replaces
  query sequences with NUL bytes, which xterm ignores. Replacement is
  length-preserving, so `outputSeq` and client anchors stay valid.
- `terminal.ts` applies it at the two catch-up call sites (exact and tail).
  Transcript extraction still receives raw bytes.
- Three files, 117 insertions, 2 deletions.

## Verification

- Red/green in `replay-query-sanitizer.test.ts`: raw `\x1b[6n`, DA, XTVERSION
  and DECRQM produce real replies in headless xterm; sanitized bytes produce
  none. Six tests pass, including length preservation and untouched
  non-query control sequences.
- `bun test packages/host-service` — 2925 pass, 0 fail.
- `bun run lint` exit 0. `bun run typecheck` 42/42.
- `bun run test:e2e` — 26 pass, 1 fail in
  `terminal.seq-catchup.node-test.ts`. The same test fails identically on the
  pristine base (verified by stashing all three files), so it is pre-existing
  flake, not a regression from this change.

## Limitations named for the PR

- The multi-client case is not fixed: two attached clients both answer a live
  query. That needs the host to answer from its own mirror always, and is a
  separate change.
- Query patterns cover the common CPR/DA/DECRQM/DECRQSS/XTVERSION/OSC/kitty
  forms. A novel query sequence would still be replayed.
- No live desktop repro was performed; evidence is headless xterm plus unit
  tests. This is a code-only, unsubmitted PR.

## PR body — as published in PR #9887 (2026-11-17)

(The live PR body also carries cubic and CodeRabbit auto-summaries appended
below ours; not reproduced here.)

```
## What & why

A reattaching terminal replays raw PTY bytes from the host's catch-up ring.
Those bytes still contain the queries programs sent earlier (cursor position,
device attributes, colours). The renderer's xterm answers them, and the
answers are written to the PTY as input — at a prompt whose program is gone.
Agent CLIs query on every repaint, so returning to a stale pane can inject a
burst of junk that looks like typing and cannot be interrupted (#6698).

Only replayed bytes are sanitized. Live queries are still answered normally.
Each query byte is replaced with NUL, which xterm ignores; the payload keeps
its length so the seq anchors stay valid.

## How I tested it

- Headless xterm: raw `\x1b[6n`, DA, XTVERSION and DECRQM produce replies;
  the sanitized bytes produce none.
- `bun test packages/host-service` — 2925 pass, 0 fail.
- `bun run lint` and `bun run typecheck` pass.

## Checklist

- [x] PR title follows conventional commits (`type(scope): subject`)
- [x] `bun run lint` and `bun run typecheck` pass (CI fails on lint warnings too)
- [x] "Allow edits from maintainers" is checked on fork PRs
- [x] I have signed the CLA
```

## Activity

- 2026-11-17 — Re-verified against all 739 open PRs (title/body map):
  still no open PR references #6698. Highest impact × mergeability of the
  finished paradev work: severe user-visible bug, length-preserving sanitizer,
  6/6 new tests, host-service 2925 pass.

## Lifecycle checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 4 — Publish complete 2026-11-17: PR #9887 (`5dc64843e`).

## Published

- 2026-11-17 — Verified against current upstream `main` (`0f39bae78`, post-#9875):

  branch cherry-picks clean; `bun run lint` 0; `bun run typecheck` 42/42;
  `bun test packages/host-service` 2925 pass / 0 fail. Fork branch already
  carried the commit (`5dc64843e`); no upstream PR cross-references the issue.
  Approved by owner; published as PR #9887, maintainer edits on, CLA pass.
  Step 4 complete.

## Live status 2026-11-18

- 2026-11-18 — `gh pr view 9887`: OPEN, not draft, head
  `5dc64843e57eb31a40d33998e3081fdf8b5102c6`, `BLOCKED`, `REVIEW_REQUIRED`;
  no human review, only CodeRabbit comments at 2026-11-17T14:53Z.
  Maintainer edits on, CLA pass. Awaiting human maintainer review.
- 2026-11-22 — Superseded by maintainer PR #10133 (merged 2026-11-22, commit
  `9dbcff8`): diagnosis credited by name, this PR's code not used. PR #9887
  still OPEN/unmerged with no supersession note. Full analysis and fork:
  [paradev-10133.md](paradev-10133.md).
