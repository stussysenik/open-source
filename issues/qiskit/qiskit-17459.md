# Qiskit #17459 — prepared, not published

Issue: https://github.com/Qiskit/qiskit/issues/17459
State 2026-11-26: PATCHED LOCALLY, NO PR. Qiskit policy forbids an agent from
posting code, PRs, issues or comments; the owner must submit and drive it.
Record: `issues/qiskit/qiskit-17459.patch`,
`issues/qiskit/qiskit-17459-reno.yaml`,
`issues/qiskit/verify-qiskit-17459.py`.

## Problem

`CouplingMap.make_symmetric()` calls `rustworkx.PyDiGraph.make_symmetric()`,
which appends the reverse edges in a hash-dependent order. A fixed-seed
`GenericBackendV2` therefore gets different `Target` durations/errors across
runs. Maintainer `gadial` confirmed the consumer must sort. Open 2026-11-09,
unassigned, no claimant, no open PR references #17459.

## Fix

One method in `qiskit/transpiler/coupling.py:244` — rebuild the graph from
`sorted(weighted_edge_list(), key=edge[:2])` after symmetrising, preserving
node payloads/order and edge payloads; invalidate both caches as before. Plus one
regression assertion in `test/python/transpiler/test_coupling.py` (after
`test_make_symmetric`) and a `fixes:` reno note.

## Verification 2026-11-26

- `verify-qiskit-17459.py` loads the real rustworkx 0.18.1 and the checked-out
  module, with only `qiskit.transpiler.exceptions` stubbed.
- Base: exit 1 — `[(0, 1), (1, 2), (1, 0), (2, 1)]` vs sorted expectation.
- Patched: exit 0 — 50/50 runs produced
  `[(0, 1), (1, 0), (1, 2), (2, 1)]`.
- Across `PYTHONHASHSEED=0..24`: base gave 2 distinct orders (17/8 split),
  patched gave 1 order (25/25).
- `python3 -m py_compile` on the patched module exit 0.

## Gates not run

No Qiskit checkout: disk fell from 3.4 GiB to 886 MiB during preflight, so
`pip install -e .` (maturin/Rust build) and `tox -e lint` / `tox -e py` were
not attempted. `reno -q lint` not run. The PR body must say this explicitly.

## Owner gates before publication

- Sign the CLA at https://qisk.it/cla with the account on the commits; commits
  authored as `stussysenik` per `AGENTS.md`.
- Human review of the patch and the exact test assertion, then the owner opens
  the PR and drives all communication.
- PR template `### AI/LLM disclosure`: check "Some submitted code was generated
  by" and name the model. Body uses `Fixes #17459`. Request `Changelog: Fixed`.
