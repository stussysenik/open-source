# pydantic/logfire — AutoTrace add parameters and result (#801)

Status: RESEARCHED / HELD 2026-11-19. Issue
https://github.com/pydantic/logfire/issues/801 — OPEN, no PR, no code, no
branch, no commit, no push. Owner directive named this as one of three core
lanes to PR; #2769 and #674 were published, this lane is held on a public-API
decision (see Block).

## Lane

Feature request: `install_auto_tracing` spans do not record function arguments
or return values. Reporter's Flask todo app shows auto-trace spans with no
parameters/result. Single maintainer constraint, from `Kludex` 2025-01-20:
"We need to work on this feature. It would be opt-in, since it's a lot of
data." No other design guidance. Issue is stale (last updated 2025-01-20);
appetite unconfirmed after ~22 months.

Claim audit immediately before this decision: issue OPEN; zero
`cross-referenced` PRs on the timeline; no open PR implementing auto-trace
argument/result capture. Lane is unclaimed.

## Seams researched

- `Logfire.install_auto_tracing` (`_internal/main.py:968`) →
  `install_auto_tracing` (`_internal/auto_trace/__init__.py:16`) →
  `LogfireFinder`/`LogfireLoader` (`import_hook.py`) →
  `compile_source` / `rewrite_ast` / `AutoTraceTransformer`
  (`auto_trace/rewrite_ast.py`).
- `BaseTransformer.rewrite_function` and `logfire_method_arg_values`
  (`_internal/ast_utils.py`) build the `with` wrapper and static attributes.
- Today's factory is `partial(logfire._fast_span, name, attributes)` with no
  runtime args; attributes are computed at rewrite time. `_fast_span` cannot
  serialize arbitrary values; `_instrument_span_with_args`
  (`_internal/main.py:304`) is the existing JSON-schema/serialization path.
- `min_duration > 0` starts each factory as `MeasureTime`, promoting to the
  real span only at `__exit__` when the threshold is crossed. Argument/result
  capture must therefore be captured at entry/return but only applied if the
  span is actually emitted. Generators are already skipped by `has_yield`.

## Block — public API decision

Any implementation must choose a public API shape for `install_auto_tracing`.
The maintainer said "we need to work on this feature", signalling they intend
to own that design, and gave only the opt-in constraint. Choosing a shape is a
one-way door (public API, hard to change after release) with no agreed target;
a large speculative implementation has low acceptance odds and high code
liability. Held pending the owner's pick rather than inventing an API.

## Recommended shape (the pick)

- Add opt-in `capture_args: bool = False` and `capture_return: bool = False`
  keyword args to `Logfire.install_auto_tracing` and the auto-trace stub;
  default behaviour unchanged (no extra data).
- Plumb both flags through `install_auto_tracing` → `LogfireFinder` →
  `compile_source` → `rewrite_ast` → `AutoTraceTransformer`.
- `capture_args`: pass a dict built from the function's arguments into the
  `with` context expression; serialize with `_instrument_span_with_args`
  (JSON schema + dotted keys) instead of `_fast_span`.
- `capture_return`: rewrite `return` statements and implicit fall-through to
  store the result on the span.
- Gate both so nothing is recorded unless the span passes `min_duration`; reuse
  `MeasureTime`'s decision. RED→GREEN tests in `tests/test_auto_trace.py` first.

Fork/clone `~/data-storage/logfire` is clean on its current branch for this
lane; no branch created. Records: `docs/research/2026-11-19-logfire-core-lanes.md`.
