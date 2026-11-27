# software-mansion/starknet.py — PR conventions (mined 2026-11-26)

Evidence: 30 most recently merged PRs; five threads read verbatim: #1755, #1749,
#1747, #1723, #1729.

- Default branch `development`; feature branches off it. Titles: short imperative
  or conventional prefix (`ci:`, `fix:`).
- Body from `.github/pull_request_template.md`: `Closes #N`, `## Introduced changes`
  (BEFORE / FIX / AFTER works well), `## Verification`, `## Breaking changes` checkbox.
- Merge: squash, by `snickerdoodle2`, `franciszekjob` or `Arcticae`; reviews are
  APPROVED with occasional technical pushback before merge (#1749, #1747).
- `.github/workflows/actions.lock` is enforced by `verify-lockfile.yml`: new `uses:`
  needs `gh actions-lock` then `gh actions-lock --no-fix` ("All N workflows valid").
- CI/config-only PRs have merged repeatedly: #1755 (ours), #1747, #1745, #1736.
- No CLA and no binding AI rule; a one-line AI disclosure in the body is customary.

Re-mine after 2026-11-10 or when a review contradicts this note.
