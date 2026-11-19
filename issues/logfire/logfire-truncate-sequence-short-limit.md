# pydantic/logfire — `truncate_sequence` returns the whole sequence for short limits

Status: LOCAL ONLY 2026-11-19. No issue filed, no fork branch pushed, no PR
opened. Publishing is owner-gated: this turn produces the local fix, repro and
body drafts only. Commit `e856aa0` (`fix(utils): cap short truncation`) on branch
`fix/truncate-sequence-short-limit` in clone `~/data-storage/logfire`, author and
committer `stussysenik <35629779+stussysenik@users.noreply.github.com>`. Base
`main` at `9aa221b`. Self-found code bug: all candidate issue lanes were already
fixed, claimed, closed or upstream-blocked, so the standing instruction was to
find a tight bug in the code and fix it RED→GREEN.

## Lane

Pure sequence/string helper in `logfire-sdk/logfire/_internal/utils.py`, with an
existing `tests/test_utils.py` seam. No DB, network, credentials or visual
surface. Two files, +15/-1 lines; two production lines are the guard, the rest
is the RED tests. `truncate_sequence(seq, max_length, middle)` computes
`half = (max_length - len(middle)) // 2`. For small `max_length` (`half <= 0`)
the tail slice `seq[-half:]` becomes `seq[-0:]`, which is the **whole** sequence,
so the result is far longer than `max_length`. `truncate_string()` delegates
here with `middle='...'`, so `truncate_string('abcdefghij', max_length=3)`
returns a 13-character string.

## Change

- `if remaining_length <= 1: return seq[:max_length]` — when there is no room
  for a non-empty middle plus at least one char on each side, return a plain
  prefix capped at `max_length`.
- RED test `test_truncate_string_respects_max_length_for_short_limits`
  parametrized over `max_length` 1–4 asserts `len(result) <= max_length`.
- RED test `test_truncate_sequence_respects_max_length_for_short_limits` does the
  same with a 3-element middle to cover the generic sequence path.

## Evidence

- RED before fix: `8 failed` — e.g. `AssertionError: (3, '...abcdefghij')`,
  `assert 13 <= 3`; for sequences `AssertionError: (4, ['X', 'Y', 'Z', 'a', ...])`,
  `assert 13 <= 4`.
- GREEN after fix: `8 passed` (focused), `41 passed` across
  `tests/test_utils.py tests/test_db_statement_summary.py`.
- `uv run ruff check`: All checks passed. `uv run ruff format --check`: 299 files
  already formatted. `PATH=/opt/homebrew/bin:$PATH uv run pyright`: 0 errors,
  0 warnings, 2 informations (pyright's bundled `node` shim is broken on this
  machine; homebrew node is put first on PATH).
- Full suite with fix: `7 failed, 3564 passed, 25 skipped, 2 xfailed,
  8 errors`. Clean-`main` control: `7 failed, 3556 passed, 25 skipped,
  2 xfailed, 8 errors`. Delta is exactly the 8 new passing tests; failures and
  errors are identical and pre-existing (instrumentation, runner, responses).

## Review

`1 PASS — truncated strings/sequences never exceed max_length for small limits —
RED 8 / GREEN 8; the guard is two lines and leaves the normal (roomy) path
untouched; full-suite failures reproduce identically on clean main.`

## Issue body draft

Title: `truncate_string returns the whole string when max_length is small`

```markdown
### Description

`truncate_sequence()` in `logfire/_internal/utils.py` builds a truncated result
as `seq[:half] + middle + seq[-half:]`, where
`half = (max_length - len(middle)) // 2`. When `max_length` is small enough that
`half` is zero or negative, `seq[-half:]` is `seq[-0:]`, i.e. the entire
sequence. The result is then much longer than the requested `max_length`.
`truncate_string()` delegates to this helper with `middle='...'`, so short
limits are affected too.

Repro (against current `main`):

```python
from logfire._internal.utils import truncate_string, truncate_sequence
print(len(truncate_string('abcdefghij', max_length=3)))          # 13, expected <= 3
print(len(truncate_sequence(list('abcdefghij'), max_length=3, middle=['X','Y','Z'])))  # 13
```

Expected: the result is never longer than `max_length`. Fix: when
`max_length - len(middle) <= 1`, return `seq[:max_length]`.

### Python, Logfire & OS Versions

Python 3.13, current `main` checkout, macOS. The version banner command is not
required to reproduce this pure-string bug.
```

## PR body draft

Title: `fix(utils): cap short truncation`

```markdown
## Description

`truncate_sequence()` used `seq[-half:]` for the tail slice. For small
`max_length` where `half <= 0`, that became `seq[-0:]` — the whole sequence — so
`truncate_string('abcdefghij', max_length=3)` returned 13 characters instead of
at most 3. Added a guard that returns a plain capped prefix when there is no
room for the middle, plus regression tests for string and sequence inputs over
limits 1–4.

## Verification

```bash
uv run ruff check
uv run ruff format --check
PATH=/opt/homebrew/bin:$PATH uv run pyright
uv run --no-sync pytest tests/test_utils.py tests/test_db_statement_summary.py -q
uv run --no-sync pytest -n logical --dist=loadgroup
```

Focused: 8 passed; affected files 41 passed. Ruff: pass. Pyright: 0 errors.
Full suite: 7 failed / 3564 passed vs clean-main 7 failed / 3556 passed — the
only delta is the 8 new tests; remaining failures are pre-existing.

I used an AI assistant while working on this; I reproduced the issue, reviewed
the change and ran the tests myself.
```

## Publishing notes

- logfire has no `PULL_REQUEST_TEMPLATE.md`; body above follows the repo's
  simpler `Description` + `Verification` style with the required AI-use line.
- No issue filed yet (owner-gated). If an issue is filed, add `Fixes #N` to the
  PR body and the link here.
- No fork push or PR until owner yes. The fork `stussysenik/logfire` already
  exists (parent `pydantic/logfire`); only this new branch would be pushed.
- No visual change → no screenshots needed. Commit is unsigned (no signing key
  on this machine), same as the earlier published logfire PRs.
