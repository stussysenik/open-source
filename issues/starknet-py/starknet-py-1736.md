# starknet.py #1736 → PR #1755

Issue: https://github.com/software-mansion/starknet.py/issues/1736
PR: https://github.com/software-mansion/starknet.py/pull/1755
State 2026-11-18: PR OPEN, not draft, MERGEABLE, `REVIEW_REQUIRED`,
maintainer edits on, head `19b1385697`, base `development`, issue cross-referenced.

## Problem

`.github/dependabot.yml` on `development` declared only the `pip` ecosystem, so
action pins in `.github/workflows/*.yml` never received update PRs. The issue
is empty-bodied but its title states the ask; the file had not changed since
2023-08-23.

## Fix

Four lines added: a `github-actions` ecosystem at `/` with the same monthly
schedule as the pip entry. One file, +4/−0.

## Verification on the exact commit `19b1385`

- Scratch Ruby/YAML assertion: exit 1 on base ("dependabot has no github-actions
  ecosystem (pip)"), exit 0 after with `pip, github-actions`.
- Ruby YAML parse of both entries and their `monthly` intervals.
- `gh actions-lock --verify` exit 0, all 6 workflows valid. The two warnings
  (workspace-local action, Docker base image) are pre-existing and untouched.
- No workflow or `actions.lock` change, so the repo's lock gate stays valid.

Commit is unsigned for the same unavailable SSH passphrase as the other PRs.

## Why this repo

Issue had 0 comments, no assignee and no PR at selection time (rechecked
directly). Base `development` is the branch CONTRIBUTING.md requires.
Recent outside PRs merge quickly, but most fast ones are Dependabot itself —
a genuine human-reviewed outsider lane is not yet proven here.

## Lifecycle checklist

Pointer: `issues/CHECKLIST.md`. Current step: PR open, awaiting maintainer review.
No reviewer reply or merge action without owner authorization.
