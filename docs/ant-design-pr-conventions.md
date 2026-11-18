# ant-design PR conventions

What `ant-design/ant-design` expects for a small community PR. Derived from
primary sources in the clone at `~/Desktop/ant-design` plus 30 merged community
PRs and seven review threads mined 2026-11-18. Read this before a clone, code
change, or PR in `ant-design`. Our own rules live in `docs/process.md`.

## Hard gates (enforced by the repo)

1. **Base branch is `master`** for a bug fix. The PR template says to send
   feature/bugfix branches from `master`. A maintainer can ask for `feature`
   instead (as on our #59906); retarget when asked, do not guess.
2. **One collaborator approval merges.** PR template: "Your pull requests will
   be merged after one of the collaborators approves." No formal DCO/CLA gate
   found in the template.
3. **Changelog table required on the PR body.** `pr-open-check.yml` runs
   `pr-check-fill` and needs the `🇺🇸 English` and `🇨🇳 Chinese` rows of the
   template's changelog table filled. It skips titles starting `docs, chore,
   test, ci`. Describe developer impact, not the fix approach.
4. **Forbidden paths auto-close community PRs.** `verify-files-modify.yml`
   closes a PR from any author with fewer than 10 contributions that touches
   `.github/`, `scripts/`, `CHANGELOG.zh-CN.md`, `CHANGELOG.en-US.md`, `LICENSE`,
   or `README.md`. A separate job closes non-English README additions. Never
   include these files.
5. **Issues labelled `🎱 Collaborate PR only` are refused** by
   `pr-open-check.yml` unless the author has write authority. Confirm the issue
   is not one of these before work starts.
6. **Fork CI is expected and partly noisy.** Fork PRs run `test.yml`,
   `size-limit.yml`, `preview-build.yml`; the visual-regression job ends in a
   `Visual Regression Diff Wait Approve` pending check that needs a maintainer.
   `CodeRabbit` is skipped and reviews are disabled when the base is `feature`.

## PR body

Use the repo's own `.github/PULL_REQUEST_TEMPLATE.md` verbatim — do not
substitute a house checklist. Fill:

- `### 🤔 This is a ...` — tick one box.
- `### 🔗 Related Issues` — `close #NNNN` from the owning issue.
- `### 💡 Background and Solution` — the problem, final API/usage, screenshots
  or GIFs for UI changes.
- `### 📝 Change Log` — both language rows, developer impact.

Our BEFORE/FIX/AFTER evidence block (owner directive 2026-11-18) goes inside
Background and Solution, not as a replacement section.

## Verification before push

`pnpm jest --config .jest.ts --no-cache` for the full suite; `tsc` and `eslint`
clean. For a snapshot-affecting default change, regenerate the affected
snapshots and confirm the rest of the 332-snapshot suite is unchanged. Red
repro first, smallest fix second, same repro green — cheap gates before browser.

## Merge facts

Squash merge. Recent community PRs mostly base `master`; a few land on
`feature` at maintainer request. Merged PRs from `li-jia-nan` close the tracker
fast, so re-check open PRs immediately before targeting any recent bug.

## Claim discipline (learned 2026-11-18)

The small-bug queue turns over in hours. Before claiming, check linked PRs on
the issue *and* the all-open-PR title/body map; an issue can be fixed by a
maintainer PR that never appears in its timeline. Several shortlisted issues
(#59768, #59635, #59683, #54677) were already fixed or folded into a feature
issue (#59722). `nikzanda` files fix PRs on most fresh small bugs.
