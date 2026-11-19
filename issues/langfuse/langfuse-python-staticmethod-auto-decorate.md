# langfuse/langfuse-python — `auto_decorate_methods_with` unwraps staticmethods

Status: PUBLISHED 2026-11-19. PR
https://github.com/langfuse/langfuse-python/pull/2141 (OPEN, not draft,
MERGEABLE, un-merged), base `main`, head
`stussysenik/langfuse-python:fix/staticmethod-auto-decorate`. GitHub reports
`verified: true` on the pushed commit. Fork `stussysenik/langfuse-python` was
created for this PR. No issue exists: the repo blocks issue creation for
non-collaborators, so the PR carries the repro inline. Owner gave the publish
yes 2026-11-19.
Commit `441ee95` (`fix(utils): preserve staticmethod wrappers`) on branch
`fix/staticmethod-auto-decorate` in clone `~/data-storage/langfuse-python`,
author and committer `stussysenik <35629779+stussysenik@users.noreply.github.com>`.
Target base branch `main`. Self-found code bug: every candidate issue lane was
already fixed, claimed, closed or upstream-blocked, so the owner's standing
instruction was to find a tight bug in the code and fix it RED→GREEN.

Note: this is the `langfuse/langfuse-python` SDK repo, distinct from the
`langfuse/langfuse` app that holds #20456 / PR #20456.

## Lane

Pure class-decorator helper in `langfuse/_utils/error_logging.py`, with an
existing `tests/unit/test_error_logging.py` seam. No DB, network, credentials
or visual surface. Two files, +10/-1 lines; one production line plus one
why-comment changed. `auto_decorate_methods_with()` promises in its docstring
to "apply a given decorator to all methods of a class", but on Python >=3.10
`staticmethod` objects are callable. The `callable(attr_value)` branch fires
first and replaces the `staticmethod` descriptor with a plain function, so
instance access binds `self` into a method that takes no `self`. The
`classmethod` branch below it is correct (classmethods are not callable);
only staticmethods are broken.

Caveat: `auto_decorate_methods_with` currently has no production call sites,
so the filing angle is the broken docstring promise, not a user-facing crash.

## Change

- `if callable(attr_value) and not isinstance(attr_value, staticmethod)` —
  staticmethods now fall through to the existing `isinstance(..., staticmethod)`
  branch, which re-wraps `__func__` and restores the descriptor.
- One why-comment: `staticmethod is callable on Python >=3.10; keep its
  descriptor type.`
- RED test `test_auto_decorate_staticmethod_on_instance_access` asserts the
  decorated attribute is still a `staticmethod` and instance access logs the
  expected error rather than a `TypeError` about argument count.

## Evidence

- RED repro (`/private/var/folders/.../repro_langfuse.py`) on unpatched tree:
  `Target.__dict__['static_method'] type: function`,
  `Target().static_method(7) -> None` with logged
  `TypeError: Target.static_method() takes 1 positional argument but 2 were
  given`; class-level and classmethod access worked.
- RED test before fix: failed —
  `AssertionError: assert False` for
  `isinstance(TestClass.__dict__['static_method'], staticmethod)`.
- GREEN after fix: `3 passed in 0.01s`.
- `uv run --frozen ruff check .`: All checks passed.
  `uv run --frozen ruff format --check .`: 609 files already formatted.
  `uv run --frozen mypy langfuse --no-error-summary`: exit 0.
- Full unit suite with fix: `1012 passed, 2 skipped, 41 warnings, 26 errors`
  (errors all in `tests/unit/test_prompt.py`). Clean-`main` baseline with the
  change stashed: `8 passed, 26 errors` in that same file — identical 26
  `AttributeError` errors, a pre-existing environment issue, not a regression.

## Review

`1 PASS — decorated staticmethods keep their descriptor and work on instance
access — RED 1 / GREEN 3; the guard is one line and reuses the existing
staticmethod branch; classmethod and normal-method paths unchanged; full-suite
errors reproduce identically on clean main.`

## Issue body draft

Title: `auto_decorate_methods_with turns staticmethods into plain functions`

```markdown
### Description

`auto_decorate_methods_with()` in `langfuse/_utils/error_logging.py` is
documented to "apply a given decorator to all methods of a class". On Python
3.10+ `staticmethod` objects are callable, so the `if callable(attr_value)`
branch matches them before the dedicated `isinstance(attr_value,
staticmethod)` branch. The descriptor is replaced by a plain function, and
calling the method on an instance binds `self` into a function that does not
accept it.

Repro:

```python
from langfuse._utils.error_logging import (
    auto_decorate_methods_with, catch_and_log_errors,
)

@auto_decorate_methods_with(catch_and_log_errors)
class Target:
    @staticmethod
    def static_method(x):
        return x

print(type(Target.__dict__['static_method']).__name__)  # function, not staticmethod
print(Target().static_method(7))                        # None (TypeError logged)
```

Expected: the decorated attribute stays a `staticmethod`, so
`Target().static_method(7)` returns `7`. Fix: exclude `staticmethod` from the
`callable` branch so it reaches the dedicated staticmethod handling.
Classmethods and normal methods are unaffected.
```

## PR body draft

Title: `fix(utils): preserve staticmethod wrappers`

```markdown
## What does this PR do?

`auto_decorate_methods_with()` replaced `@staticmethod` descriptors with plain
functions because `staticmethod` is callable on Python 3.10+. Instance access
then bound `self` into a zero-`self` method and the decorator swallowed the
resulting `TypeError`. The `callable` guard now excludes `staticmethod` so the
existing staticmethod branch re-wraps `__func__` and keeps the descriptor.

No issue: `langfuse/langfuse-python` restricts issue creation to
collaborators (GraphQL `CreateIssue` permission error, REST POST 404). The bug
and a runnable repro are reproduced in this PR body.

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
uv run --frozen pytest tests/unit/test_error_logging.py -q
```

Targeted: 3 passed. Ruff: pass. Mypy: exit 0. Full unit suite: 1012 passed /
26 errors, the same 26 `test_prompt.py` errors present on clean `main`.

## Checklist

- [x] I self-reviewed the diff using `code_review.md`.
- [x] I added or updated tests for behavior changes.
- [ ] I updated docs, examples, or `.env.template` if needed.
- [x] I did not hand-edit generated files; if generated files changed, I used the upstream regeneration path.
- [x] I did not commit secrets or credentials.
```

## Publishing notes

- Body follows the target's own `PULL_REQUEST_TEMPLATE.md`: Conventional
  Commits title, `Fixes #`, Bug fix box, self-review box, affirmative
  checklist, exact gate commands. No changeset (repo has none), no screenshots
  (no visual change).
- Issue filing attempted 2026-11-19 and blocked by the repo's collaborator-only
  issue setting; PR carries the repro inline instead of a false `Fixes #`.
- No fork exists; created only after owner yes. Commit is unsigned (no signing
  key on this machine), same as langfuse #20456.
