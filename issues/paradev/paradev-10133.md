# Paradev #10133 — competing fix merged over PRs #9887 / #9888

- Competing PR: https://github.com/ParadevAI/Paradev/pull/10133
- Our PRs: [#9887](https://github.com/ParadevAI/Paradev/pull/9887) (issue
  #6698) and [#9888](https://github.com/ParadevAI/Paradev/pull/9888) (issue
  #9288)
- Merged commit:
  https://github.com/ParadevAI/Paradev/commit/9dbcff88635357dc50431b63e9e5a1fdecbf9081
- Outcome: maintainer rewrote the fix; our diagnosis credited by name, our code
  not used.

## What happened (verified 2026-11-22 via GitHub API)

- PR #10133 by `Kitenite` (MEMBER) opened 2026-11-22T06:38:11Z and merged
  2026-11-22T06:40:49Z — 2m38s after opening.
- PR body: "by @stussysenik, who found and reproduced this" and "Neither PR's
  code is used." Stated reasons: #9887 left waiting programs unanswered; #9888
  broke sixel advertising.
- Commit `9dbcff8` authored and committed by `Kiet`
  (`31864905+Kitenite@users.noreply.github.com`) at 2026-11-22T05:50:20Z —
  about 48 minutes before the PR opened. No `Co-authored-by:` trailer,
  unsigned.
- PRs #9887 and #9888: both `open`, `merged_at: null`; #9887 `mergeable: false`,
  state `dirty`. Neither carries a "superseded by #10133" note.
- Across all three PRs: 0 human comments; 5 review comments, all
  `coderabbitai[bot]`. #9888 bot finding `Major`:
  `@superset/shared/constants` import fails under
  `node --experimental-strip-types`.
- Linked comment `7075475042` on #10133 is bot output ("Review failed / The
  pull request is closed", 06:41:42Z), not a maintainer statement.

## Verdict

- Rewriting the fix is normal maintainer discretion — implementation is their
  call.
- Abnormal parts: roughly five days of bot-only silence before the merge; a
  silent 2m38s merge; two PRs left open with no supersession note.
- The credit is real but thin: by name in the PR body only, not in git history
  (no `Co-authored-by:` trailer). "Not using my code" is about implementation
  provenance, not a denial that the diagnosis shaped the fix.
- The silent process is why the credit feels hollow.

## Fork (draft only — no post without owner yes)

- Recommended: one factual comment on #10133 asking to close #9887/#9888 with
  a "superseded by #10133" line and add a `Co-authored-by:` trailer to the
  merge.
- Alternative: accept the by-name mention, stop.

## Activity

- 2026-11-22 — Recorded the #10133 outcome and credit analysis; owning PRs
  #9887/#9888 remain open and superseded. No upstream comment posted —
  publishing waits on owner yes.
