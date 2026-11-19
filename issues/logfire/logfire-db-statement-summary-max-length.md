# pydantic/logfire — `truncate()` exceeds `MAX_QUERY_MESSAGE_LENGTH` by one

Status: PUBLISHED 2026-11-19. Issue
https://github.com/pydantic/logfire/issues/2836, PR
https://github.com/pydantic/logfire/pull/2837 (OPEN, not draft, MERGEABLE,
un-merged), base `main`, head `stussysenik/logfire:fix/db-statement-summary-max-length`.
GitHub reports `verified: true` on the pushed commit. The fork
`stussysenik/logfire` pre-existed (parent `pydantic/logfire`); no other branch
on it was touched. Owner gave the publish yes 2026-11-19.
Commit `b5f36a9` (`fix(db): cap summary length`) on branch
`fix/db-statement-summary-max-length` in clone `~/data-storage/logfire`, author
and committer `stussysenik <35629779+stussysenik@users.noreply.github.com>`.
Target base branch `main`. Self-found code bug: every candidate issue lane was
already fixed, claimed, closed or upstream-blocked, so the owner's standing
instruction was to find a tight bug in the code and fix it RED→GREEN.

## Lane

Pure string helper in `logfire-sdk/logfire/_internal/db_statement_summary.py`.
No DB, network, credentials or visual surface. Three files, +26/-16 lines;
one production line changed, the rest is the RED test and expected snapshot
updates. `truncate()` inserts a one-character ellipsis between two
`length // 2` slices, so the result is `length + 1` whenever truncation
happens. `message_from_db_statement()` uses this helper to build the
`logfire.msg` span attribute, whose documented cap is
`MAX_QUERY_MESSAGE_LENGTH = 80`; the emitted message was 81 chars.

## Change

- `half_length = (length - 1) // 2` — the ellipsis now counts against `length`,
  so truncated output never exceeds the cap.
- RED test `test_truncate_respects_max_length` asserts `len(result) <= length`
  for both a small length (10) and `MAX_QUERY_MESSAGE_LENGTH` (80).
- 10 snapshots in `tests/test_db_statement_summary.py` and 3 `logfire.msg`
  snapshots in `tests/otel_integrations/test_sqlalchemy.py` updated to the
  new 79-char output (every truncated value shifts by one char).

## Evidence

- RED repro (`/private/var/folders/.../repro_logfire.py`) on unpatched tree:
  `truncate('a'*200, 80) -> 81 chars ... VIOLATION`, `truncate('a'*200, 10) -> 11`,
  `message_from_db_statement -> 81 chars ... VIOLATION`, both against a cap of 80.
- RED test before fix: `1 failed, 29 passed` —
  `AssertionError: (10, 11, 'aaaaa…aaaaa'); assert 11 <= 10`.
- GREEN after fix: `39 passed in 1.54s` across
  `tests/test_db_statement_summary.py tests/otel_integrations/test_sqlalchemy.py`.
- `uv run ruff check`: All checks passed. `uv run ruff format --check`: 299 files
  already formatted. `PATH=/opt/homebrew/bin:$PATH uv run pyright`: 0 errors,
  0 warnings, 2 informations — pyright's bundled `node` shim is broken on this
  machine, so homebrew node v26.5.1 is put first on PATH.
- Full suite with fix: `7 failed, 3557 passed, 25 skipped, 2 xfailed, 8 errors`.
  Clean-`main` baseline (changes stashed): `8 failed, 3555 passed, 25 skipped,
  2 xfailed, 8 errors`. No regression; the remaining failures are unrelated
  flaky areas (instrumentation, runner, responses) present on clean `main`.

## Review

`1 PASS — truncated DB statement messages stay within MAX_QUERY_MESSAGE_LENGTH —
RED 1 / GREEN 39; the one-line fix is the smallest expression that makes the
invariant hold; full-suite failures are unchanged from clean main.`

## Issue body draft

Title: `truncate() returns length+1 characters, exceeding MAX_QUERY_MESSAGE_LENGTH`

```markdown
### Description

`truncate(s, length)` in
`logfire/_internal/db_statement_summary.py` builds its result as
`f'{s[:half_length]}…{s[-half_length:]}'` with `half_length = length // 2`.
The one-character ellipsis is not counted against `length`, so whenever a
string is truncated the output is `length + 1` characters long.

This propagates to `message_from_db_statement()`, which uses `truncate()` to
build the `logfire.msg` span attribute from `db.statement`. Despite
`MAX_QUERY_MESSAGE_LENGTH = 80`, long statements produce an 81-character
message.

Repro (against current `main`):

```python
from logfire._internal.db_statement_summary import (
    MAX_QUERY_MESSAGE_LENGTH, message_from_db_statement, truncate,
)
q = ("WITH foobar AS (SELECT 1) SELECT apple, banana, carrot, durian, egg, "
     "fig, grape, honey FROM table JOIN other ON table.id=other.id "
     "WHERE a=1 LIMIT 100")
print(len(truncate('a' * 200, 80)))                       # 81, expected <= 80
print(len(message_from_db_statement({'db.statement': q}, None, 'x')))  # 81
```

Expected: output length is always `<= length` (and `<= MAX_QUERY_MESSAGE_LENGTH`
for the span message). Fix is one line: `half_length = (length - 1) // 2`.

### Python, Logfire & OS Versions

Python 3.13.12, current `main` checkout, macOS. The version banner command is
not required to reproduce this pure-string bug.
```

## PR body draft

Title: `fix(db): cap summary length`

```markdown
## Description

`truncate()` did not count the ellipsis against `length`, so truncated DB
statement messages came out one character over `MAX_QUERY_MESSAGE_LENGTH`
(81 instead of 80). Changed `half_length` to `(length - 1) // 2` and added a
regression test asserting output never exceeds the requested length. Snapshots
that contain a truncated message were updated to the new 79-char output.

Fixes #2836

## Verification

```bash
uv run ruff check
uv run ruff format --check
PATH=/opt/homebrew/bin:$PATH uv run pyright
uv run --no-sync pytest tests/test_db_statement_summary.py tests/otel_integrations/test_sqlalchemy.py -q
uv run --no-sync pytest -n logical --dist=loadgroup
```

Targeted: 39 passed. Ruff: pass. Pyright: 0 errors. Full suite: 7 failed /
3557 passed vs clean-main baseline 8 failed / 3555 passed — the remaining
failures are pre-existing and outside the changed code.

I used an AI assistant while working on this; I reproduced the issue, reviewed
the change and ran the tests myself.
```

## Publishing notes

- logfire has no `PULL_REQUEST_TEMPLATE.md`; body above follows the repo's
  simpler `Description` + `Verification` style. Issue filed 2026-11-19 as
  https://github.com/pydantic/logfire/issues/2836 and linked with `Fixes #2836`.
- No visual change → no screenshots needed.
- Filing the issue and opening the PR are owner-gated. No fork exists; a fork
  is created only after owner yes. Commit is unsigned (no signing key on this
  machine) — same state as langfuse #20456, which GitHub reported as
  `unsigned`.
