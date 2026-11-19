# langfuse/langfuse-python — `PromptCache.invalidate` deletes prompts with name prefixes

Status: PUBLISHED 2026-11-19 — PR https://github.com/langfuse/langfuse-python/pull/2142
OPEN, non-draft, MERGEABLE, un-merged (`merged: false`), checked after creation.
Owner authorized publishing in this turn ("Publish the local fix"). Branch
`fix/prompt-cache-invalidate-prefix` pushed to the existing fork
`stussysenik/langfuse-python` and read back at `cc5d5f5`; head commit reports
GitHub `verified: true` (`reason: valid`). Checks: CLA gate pass, `evaluate`
pass, `license/cla` pass. `mergeStateStatus: BLOCKED` is the waiting-on-review
branch protection, not a failing gate. No issue filed (repo blocks
non-collaborator issue creation). Commit `cc5d5f5`
(`fix(cache): scope exact invalidations`) in clone
`~/data-storage/langfuse-python`, author and committer
`stussysenik <35629779+stussysenik@users.noreply.github.com>`. Base `main` at
`2cea520`. Self-found code bug: all candidate issue lanes were already fixed,
claimed, closed or upstream-blocked, so the standing instruction was to find a
tight bug in the code and fix it RED→GREEN.

Note: this is the `langfuse/langfuse-python` SDK repo, distinct from the
`langfuse/langfuse` app that holds #20456 / PR #20456.

## Lane

Cache-invalidation helper in `langfuse/_utils/prompt_cache.py`, tested in a new
dedicated `tests/unit/test_prompt_cache.py`. No DB, network, credentials or
visual surface. Two files, +40/-1 lines; the production change is one line, the
rest is the RED tests. `invalidate(prompt_name)` deletes every cache key that
`startswith(prompt_name)`, but keys are built as `f"{name}-version:{v}"` /
`f"{name}-label:{l}"` with no boundary, so `invalidate("foo")` also deletes
`foobar-label:production`. Callers pass a single exact prompt name and the
docstring promises "all prompts with the specified name" only.

## Change

- `prefixes = (f"{prompt_name}-version:", f"{prompt_name}-label:")` then
  `if key.startswith(prefixes)` — invalidation now matches the real key shapes,
  so a name can no longer evict a different prompt whose name merely starts with
  it (including hyphenated names like `my-prompt` vs `my-prompt-extra`).
- RED test `test_invalidate_does_not_remove_prompts_with_name_prefix`.
- RED test `test_invalidate_does_not_remove_hyphenated_name_prefix` uses the
  real `generate_cache_key` shapes.
- Tests live in a new small file because the existing `tests/unit/test_prompt.py`
  is 918 lines and carries a pre-existing fake credential fixture that the
  machine's global commit hook flags as a secret when staged.

## Evidence

- RED before fix: `2 failed` — `assert 'foobar-label:production' in {...}` and
  the hyphenated-name equivalent; verified again by reverse-applying the fix
  patch against the new test file (`RED_EXIT=1`).
- GREEN after fix: `2 passed` (focused, new file).
- `uv run --frozen ruff check .`: All checks passed.
  `uv run --frozen ruff format --check .`: 609 files already formatted.
  `uv run --frozen mypy langfuse --no-error-summary`: exit 0.
- Full suite with fix: `168 failed, 1027 passed, 32 errors`. Clean-`main`
  control: `168 failed, 1025 passed, 32 errors`. Delta is exactly the 2 new
  passing tests; failures and errors are identical, pre-existing environment
  issues (live-server / fixture `AttributeError`s).

## Review

`1 PASS — invalidating one prompt name leaves name-prefixed prompts cached —
RED 2 / GREEN 2; the fix matches the two real key shapes and is one line;
full-suite failures reproduce identically on clean main.`

## Issue body draft

Not filed. `langfuse/langfuse-python` blocks issue creation for non-collaborators
(GraphQL `CreateIssue` permission error, REST POST 404), so the PR body carries
the repro inline — same handling as PR #2141. No issue body draft needed.

## PR body draft

Title: `fix(cache): scope exact invalidations`

```markdown
## What does this PR do?

`PromptCache.invalidate(prompt_name)` deleted any cached key starting with the
given name. Since cache keys are `f"{name}-version:{v}"` or
`f"{name}-label:{l}"`, invalidating `foo` also evicted `foobar-label:production`
(and `my-prompt` evicted `my-prompt-extra`). Invalidation now matches those two
exact key shapes, so only the named prompt is evicted.

No issue: `langfuse/langfuse-python` restricts issue creation to collaborators
(GraphQL `CreateIssue` permission error, REST POST 404). The bug and a runnable
repro are reproduced here:

```python
from threading import RLock
from langfuse._utils.prompt_cache import PromptCache

c = object.__new__(PromptCache)
c._lock, c._cache = RLock(), {
    "foo-label:production": None, "foobar-label:production": None,
}
c.invalidate("foo")
assert "foobar-label:production" in c._cache  # fails before this PR
```

## Type of change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Refactor
- [ ] Documentation update
- [ ] Tooling, CI, or repo maintenance

## Verification

```bash
uv run --frozen ruff check .
uv run --frozen ruff format --check .
uv run --frozen mypy langfuse --no-error-summary
uv run --frozen pytest tests/unit/test_prompt_cache.py -q
```

Focused: 2 passed. Ruff: pass. Mypy: exit 0. Full unit suite: 1027 passed /
168 failed / 32 errors, the same failures present on clean `main`.

## Checklist

- [x] I self-reviewed the diff using `code_review.md`.
- [x] I added or updated tests for behavior changes.
- [ ] I updated docs, examples, or `.env.template` if needed.
- [x] I did not hand-edit generated files; if generated files changed, I used the upstream regeneration path.
- [x] I did not commit secrets or credentials.
```

## Publishing notes

- Body follows the target's own `PULL_REQUEST_TEMPLATE.md`: Conventional
  Commits title, Bug fix box, self-review box, affirmative checklist, exact gate
  commands. No changeset (repo has none), no screenshots (no visual change).
- No `Fixes #` line: repo blocks non-collaborator issue creation; repro is
  inline, matching PR #2141.
- Published 2026-11-19 after owner yes: fork push, read-back at `cc5d5f5`, PR
  #2142 opened with the drafted body verbatim; body re-read from the live PR.
- Commit is unsigned (no signing key on this machine), same as PR #2141; GitHub
  still reports `verified: true` because the noreply author identity is verified.
- No reviewer reply, issue comment or merge action; each needs a fresh owner yes.
