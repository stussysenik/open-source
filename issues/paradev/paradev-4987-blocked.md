# Paradev #4987 — local branch blocked by open PR #9489

- Issue: https://github.com/ParadevAI/Paradev/issues/4987
- Local branch `fix/wrapper-self-symlink-recursion` @ `c2e6a7a20`
  `fix(agents): stop wrapper self-recursion`, off pristine `db5c02dd6`.
  No push, no PR.

## Why it is blocked

Open PR #9489 by `colingreig`, "fix(agent-setup): stop agent wrappers from
resolving themselves as the real binary", already fixes #4987. It is a draft?
No — non-draft, open since 2026-11-07, two files (48 insertions in
`agent-wrappers-common.ts`, 334 lines of tests), and CLAAssistant, CodeRabbit
and cubic checks all success. It covers more entry points than the local fix:
aliased HOME bin dirs, relative/duplicate PATH entries, and two app homes on
PATH.

Do not publish the local branch. It is kept only as a reference implementation.
If #9489 is closed without merge and the issue is still open, reconsider.

## Process note

The earlier "no open PR" check used the issue timeline's `cross-referenced`
events and missed #9489. The reliable check is the body/title reference map
built from all open PRs via the API (`gh api repos/.../pulls?state=open`),
extracting `#<number>` from each title and body. Use that from now on.

## Checklist

- Lifecycle contract: `../CHECKLIST.md`. Current step: Step 1 — Environment (blocked by open upstream PR #9489; local branch c2e6a7a20 unpublished).
