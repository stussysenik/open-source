# bluesky-social/social-app — PR conventions

Dated mine: 2026-11-24. Source: 30 most recent merged community PRs
(`author_association=CONTRIBUTOR`, bots excluded), 10 review threads read
verbatim, README + `.github/` standards read, from `gh` authed as `stussysenik`.
Verbatim evidence: `docs/research/2026-11-24-bluesky-social-app-merged-prs.md`.
Supersede when >14 days stale.

## Repository verdict

Actively maintained but merge-hostile to drive-bys. Last merge #12432 at
`2026-11-23T23:16:27Z`, 2431 open issues. README asks contributors to open an
issue and give time for discussion before a PR, and says a PR/issue may be
closed without feedback. It explicitly warns against refactors and new features
without prior discussion. Target only a small, issue-linked bug fix with a
diagnosis-first body. First upstream action is a gated issue comment, not a PR.

## Hard gates

- Base branch `main`; feature/topic branch off `main`; squash merge
  (merge commits have exactly one parent)
- No CLA, no DCO, no PR template, no title regex, no required labels; commit
  messages are not linted by CI
- CI check-run names on a recent merge commit: `Run linters` matrix
  (`lint`, `intl:lint`, `prettier`, `lexicons:verify`, `typecheck:ios`,
  `typecheck:android`, `typecheck:web`); `Run tests` shards 1-4;
  `build-and-test`; `Verify Node versions`; `Check asset licensing notices`;
  `CodeQL`; `No manual pnpm-lock.yaml edits`; `zizmor`
- `pnpm-lock.yaml` is regenerated from base and any diff fails CI — never hand-edit
- Fork PRs skip three same-repo-only jobs: web bundle size / browser support,
  native fingerprint, and PR OTA preview. No `pull_request_target` workflow found
- Standards docs absent (no CONTRIBUTING, CoC, SECURITY); security is README-only
  (`security@bsky.app`). MIT license with `ASSETS.md` / `NOTICE.md` carve-outs
- Branch-protection endpoint returned 404 — required-check status unconfirmed;
  treat the check-run list as observed, not proven blocking

## Title / body shape

- Titles: plain descriptive imperatives, no conventional-commit prefix in the
  community sample (`Fix...`, `Add...`, `Show...`, `Remove...`)
- Bodies: diagnosis first, then mechanism, then scope limits and validation.
  Name the root cause, exact file/symbol, affected platform, and what was
  deliberately *not* done. UI fixes carry before/after images
- Issue linkage lives in the body, not the title: `Fixes #11743`, `For #6918`,
  `Fixes the Android half of #12146`
- Validation closing line is the norm ("focused Jest tests, web typecheck,
  lint, and Roast review")

## Reviewer reflexes (from merged + closed-unmerged)

- Median turnaround: 32.9h all community (n=30), 87.4h fork-sourced only (n=9);
  sub-hour merges are same-repo insiders, not an external expectation
- Tests must assert rendered / user-visible outcomes, not spied call arguments
  or implementation structure (#12472 roast finding)
- Trace iOS / Android / Web variants with concrete repro steps; route params are
  untrusted strings — type as `string`, validate at use (#12230)
- Comments carry a durable "why" and describe final state (#11684 praise,
  #12472 stale-duplicate finding)
- Canonical/SEO and logged-out behavior are in scope for web; moderation, mutes,
  labels and hidden content are high-impact paths
- `.github/claude-review-prompt.md`: new UI uses ALF (`#/alf`, `#/components`),
  not legacy `#/view/com` / `StyleSheet.create`; user strings use Lingui; React
  Compiler is on (no `useMemo`/`useCallback` requests without a hot path);
  TanStack Query changes trace keys/cache/invalidation/rollback
- Reviewers: `mozzius`, `estrattonbailey` (maintainers), `ds-boyce`, `foysalit`
  (write-access insiders). AI "roast" review is institutionalized via
  `github-actions[bot]` inline findings, all sampled ones prefixed
  "non-blocking:". Human approvals are terse ("Nice! lgtm", ":shipit:")

## Rejection risks

- Internal duplicate lands first (#11684 died this way after a positive review)
- Feature PRs sit for years then close as superseded (#9060, #9841)
- Silent self-close with zero feedback is common (#12409, #12194, #12244)
- 21/30 sampled "community" merges were same-repo insiders; only 9/30 were
  fork-sourced — the merge-friendly signal is inflated

## Labels

- No `good first issue`, `help wanted`, or `good-first-issue` label (404)
- `x:*` workflow states, `blocked`, `hold-for-next-release`, `bot: fingerprint
  changed`, and dependency labels are maintainer/automation-only; community
  merges carry empty label arrays
