# Open Design fix-PR conventions

What `nexu-io/open-design` expects for a small fix PR. Distilled from the
2026-11-17 merged-community-PR mine (raw report:
`docs/research/2026-11-17-open-design-merged-prs-raw.md`; precedent study:
`docs/research/2026-11-16-open-design-maintainer-precedent.md`). Read before
opening or replying to any PR here.

Caveat up front: the community set is a heuristic — org membership is not
public. Bots account for 64% of merges (579/908 in 120 d); ~159 community
PRs identified, list incomplete. Every claim below is scoped to that sample.

## Merge mechanics

- **Squash on merge, never during review** — "Push fixups; we'll squash on
  merge" (CONTRIBUTING.md). Confirmed 9/9 sampled merges (single-parent,
  `<subject> (#N)`).
- **Merge queue** runs merges; `github-actions[merge-queue-ci-failure]`
  ejections happen (#7974, #8024) and land after re-queue/manual merge.
  Conflicts eject too (#7906) — approvals do not survive conflicts.
- **Release bot cherry-picks** merged community fixes onto release branches
  (#7619→v0.26.1, #8141→v0.23.0).
- Only four GitHub accounts click merge: `ivy-ting`/`ivy-tinggg`, `nettee`,
  `AmyShang-alt`. Community contributors never self-merge.
- First community merge triggers the `open-design-bot` "Giotto" contributor
  card comment.

## Review flow (order observed on nearly every PR)

1. **lefarcen triage** — minutes to hours: thanks + "Queued for QA validation —
   nothing needed from you right now"; flags empty template sections concretely;
   posts "Heads-up: #N also open against the same area" for competing fixes.
2. **Pool review** — minutes later: `nettee`, `PerishCode`, `mrcfps`, usually
   with Looper agent stamps (`<!-- looper:review … outcome=clean|blocking -->`;
   human-driven agent runners vs pure bots **unverified**). Content is deep
   verification: file/line walks, re-runs of claimed tests, premise checks
   with local repro (chaitanya-y20 rebuilt `COMMENT_IDENTITY_HELPERS` with
   esbuild to confirm #9241).
3. **QA gate** — any user-visible path gets `needs-validation`; `ivy-ting`/
   `AmyShang-alt` run manual macOS/Windows QA, post a structured "QA passed on
   `<sha>`" comment, add `validated`, merge in the next batch.
   Docs/test/i18n/comment-only PRs skip QA (`skip-validation`).
4. No merge before `validated` + green CI + no conflicts. Merges land in
   **merge parties** — whole QA-green batches merged within minutes.

## The bottleneck is QA, not review

Median created→merged ≈ **429.7h (~18d)**. Reviewer first pass is minutes;
the queue is weeks (#8397: approved 2026-09-23 → merged 2026-11-16; #7619:
approved 08-30 → merged 10-21 after 7 weeks). Size does not predict speed
(r = −0.08). What actually predicts it:

- `skip-validation`-eligible diffs (docs/test/i18n/comment-only): #9063 37.7h,
  #8253/#8255 ~112h, #8622 91h.
- Merge parties: when a QA batch closes, everything QA-green merges within
  minutes regardless of size (2026-11-16: #9106 size/M merged in 12 min).
- Chase CI, never merge time — polite chases go unanswered by design;
  re-run requests and precise failure triage are rewarded.

## What reviewers flag (verbatim moves)

- nettee, CHANGES_REQUESTED on #8006: "malformed Bearer authentication can
  now fall through to the browser project-authority lane" — fail-closed
  guarantee violated.
- PerishCode, CHANGES_REQUESTED on #7777: "Please add the regression
  invariant … so this catalog cannot silently regain duplicate IDs."
- nettee, CHANGES_REQUESTED on #7586: "blocking filesystem I/O to the normal
  async lifecycle … up to 5,000 synchronous filesystem reads" — cap after
  classification, keep probing async.
- mrcfps, DISMISSED on #8141: "empty `artifactPaths` now freeze
  `run-evidence.json` … can stamp the visible Task reply onto a Run that
  produced no files."
- Four blocking rounds in 30 PRs, all fixed same hour/next day, all merged.
  Expect roughly **one blocking edge per PR**; answer with a repro + the fix
  SHA in-thread, not prose.
- Empty template sections earn "please fill in" before pool review.
- Competing fixes are flagged within minutes — cross-check open PRs against
  your area before opening; consolidate or stand down.

## Body / template (repo HEAD, verified)

All sections mandatory: `Fixes #` link block, `## Why`, `## What users will see`,
`## Surface area` (checkbox set), `## Screenshots` (if UI), `## Bug fix
verification` (**red on main → green on branch** — "explain if no cheap red
spec exists"), `## Validation` (minimum `pnpm guard` + `pnpm typecheck` +
package-scoped tests, with counts). CONTRIBUTING.md: one concern per PR; Plane
gate is internal-only (external contributors exempt); no CLA; no squash during
review; ≥20 merged PRs path to maintainer.

## Author moves that merge

- Immediate ack + fix fast (#8006: fix in ~12 min, "confirmed and fixed in
  `02a49c09f`. I reproduced it before changing anything").
- Red→green evidence in-thread (#7777, #8178 "Falsification, one half at a
  time").
- Self-flag competing work and prove no conflict (#9106; #7619 re-derived
  `git merge-tree` for 7 weeks).
- Pre-write the QA script when possible ("here is the short version of what to
  exercise") — goodwill the QA lane uses.
- Keep "Allow edits from maintainers" on; push fixups, never squash.

## Checklist for OUR #9481 / #9487 PRs

1. Fork branch off `main`, one concern, conventional title.
2. Every template section filled — Verification with red on main, Validation
   with exact commands + counts.
3. Cite the Looper pool outputs if any (#9490's reviews) in the reply, not
   as a claim of their correctness.
4. Expect the VA/queue; merge parties decide timing. Don't chase.
5. If nettee blocks: repro first, fix SHA in-thread, <1h if possible.
6. Keep PR #9490 ready for re-push after this evidence pass; rebase onto
   current main before any new push.
7. L4 plants: the issue #9487 local fix (`fdc80b8`) needs its own mine-check
   against this doc before any push — fresh head, fresh review.

## Not established / unverified

- Community enumeration incomplete (search pagination; ~100 of 908 unseen).
- nettee/PerishCode Looper accounts: human-operated agents vs bots — unknown.
- Repo merge settings null to this viewer; squash inferred from parents.
- #8794 validated with no visible QA comment; #8539/#9063/#8622/#8255 merged
  without `validated` label (all docs/XS fast lanes).
