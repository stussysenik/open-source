# pydantic/logfire — per-span suppression of pending records (#2769)

Status: PUBLISHED 2026-11-19. Issue
https://github.com/pydantic/logfire/issues/2769, PR
https://github.com/pydantic/logfire/pull/2835 (OPEN, not draft, MERGEABLE,
un-merged), base `main`, head `stussysenik:fix/skip-pending-span-2769`.
Remote tip `db8e16957a8f008ca8399a42667e5024c45557c5` read back from
`git ls-remote origin`. Author and committer
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. Owner directive:
open three PRs for unclaimed core lanes #674, #801, #2769, one branch per PR.

## Lane

Issue #2769 asks for a way to suppress a single span's pending-record log
without disabling pending records globally. Claim audited immediately before
the PR: issue OPEN, no competing open PR.

Core SDK change in `logfire-sdk/logfire/`. Decision: per-span suppression via a
`DISABLE_PENDING_SPAN_KEY` context key exposed as
`logfire.disable_pending_span()`, with an early return in
`PendingSpanProcessor.on_start`. Rejected the alternative of dropping in
`RemovePendingSpansExporter` because a span that is never exported still needs
its pending record suppressed, so the decision must be at `on_start`.

## Change

- New `DISABLE_PENDING_SPAN_KEY` context key and public
  `logfire.disable_pending_span()` context manager.
- `PendingSpanProcessor.on_start` checks the key and returns early so no
  pending record is emitted for that span.
- RED repro test first, then GREEN; exported through the runtime and stub
  surfaces as needed.

## Evidence

- RED repro: failing before fix (exit 1), passing after (exit 0).
- Targeted tests: `2 passed`.
- `make lint`: pass. `uv run pyright`: 0 errors.
- `make test`: 3557 passed; baseline `upstream/main` 7 failed / 8 errors /
  3556 passed. No regression attributable to the change.

## Review

`1 PASS — a span marked with logfire.disable_pending_span emits no pending
record — RED→GREEN; suppression placed at on_start so never-exported spans are
also covered; targeted, lint, pyright and full suite verified.`
