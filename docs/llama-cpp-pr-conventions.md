# llama.cpp PR conventions (2026-11-18)

Evidence: `docs/research/2026-11-18-llamacpp-merged-prs-raw.md` — 500 closed
PRs scanned, 30 most recent community merges tabled, 5-10 review threads read
verbatim; all commands in the raw report.

## Hard gates

- AI code is allowed with disclosure. `AGENTS.md` must be in context; missing
  it is a named rejection reason. No AI-written PR descriptions, commit
  messages or reviewer replies, and no automated push or PR submission.
- A bug fix needs a reproducible issue and a regression test that fails before
  and passes after. Fixes without a test may be closed without review.
- New contributors: one open PR at a time, no trivial fixes. Features start as
  an issue, not a PR. Duplicates are closed without discussion.
- ggml changes need `test-backend-ops` across two backends; new ops need test
  cases; CPU support first, other backends in follow-up PRs.
- Full CI locally; `llama-perplexity` and `llama-bench` numbers where output
  or performance can change.

## Shape

- Title: `<area>: <lowercase summary>` by convention, no enforced regex.
- Body: `## Overview`, optional `## Additional information`, mandatory
  `## Requirements` with the guidelines checkbox and
  `AI usage disclosure: YES/NO - how AI was used`.
- `Fixes #n` appeared in only 4 of 30 merged PRs; link the issue in Overview.
- Squash merge, subject `<PR title> (#N)`, confirmed from 30/30 commit
  subjects. The human-applied `merge ready` label allows fast-merge without
  two independent reviews.

## Reviewer reflexes

Scoped sign-off per backend ("lgtm from the cuda side"), explicit unblocking
approvals, cross-backend regression checks, perf tables with exact commands
and medians, test-quality grading against a full rebuild, removal of debug
flags and stale comments. Findings often live in `in_reply_to_id` replies, so
follow the chain instead of reading only the review body.

## Labels and closures

`merge ready` is human-applied (am17an, lhez); area labels come from
`github-actions[bot]`. Recent closures: superseded by a maintainer PR, wrong
fix, out of scope, macOS CI failure, change too large for fast review, and
author self-close after bot gates (#32108, #32462).

## Our lane

Issue #32401: two-line pointer fix in `ggml/src/ggml-quants.c` plus one
regression test in `tests/test-quantize-fns.cpp`. All Mac gates green; see
`issues/llama-cpp/llama-cpp-32401.md`.
