# 2026-11-26 — FreeCAD + Qiskit preflight

First contact with both targets. Conventions mines run read-only on 2026-11-26;
no clone, fork, commit, PR, issue comment or reviewer reply has been made.
Gate verdict: both repos permit disclosed AI assistance but require a human to
present and drive the contribution. Qiskit adds a signed CLA. Local disk is the
binding constraint: `df -h /` showed 3.4 GiB free at start, 935 MiB at preflight.

## FreeCAD/FreeCAD gate (source: PR mine + AI_POLICY.md, 2026-11-26)

- Sample: 242 merged PRs scanned, 30 community PRs from 2026-11-17 to
  2026-11-25. Merge method is mixed (merge commit, squash, rebase) per
  maintainer discretion; handbook calls merge commit the default.
- Median created→merged 21.7 days, mean 33.9, range 0.0–117.3. Monday
  maintainer review meeting; project board at
  https://github.com/orgs/FreeCAD/projects/40.
- Title shape `Module: Imperative verb ...`, e.g. `Core: Fix quantity
  expressions` (#34068), `CAM: Fix Job panel error from Adaptive prototype`
  (#34518). Body template has `## Issues`, `## Before and After Images`, and
  an AI checkbox: https://github.com/FreeCAD/FreeCAD/blob/main/.github/pull_request_template.md
- Three required checks from ruleset 4001593: `Pixi / build_with_pixi` on
  macos-latest, ubuntu-latest, windows-2022. `CI_approved.yml` only starts the
  macOS/Windows jobs when a label containing `Approved:` is present. First-time
  fork CI may need a manual start. No CLA/DCO: CONTRIBUTING.md §4 says
  "FreeCAD does not have a mandatory copyright assignment policy".
- AI_POLICY.md literal: "We request disclosure of the used technology in the
  PR description (in natural language) and with git trailers in the commit
  messages: `Assisted-by: [Model-Family] ([Version/ID])`". Also "we will not
  accept pull requests with clearly AI-generated code, commit messages, PR
  descriptions, and responses to reviewer feedback" and "human behind the
  wheel throughout the whole process and be presented by humans, not AI
  tools". New-contributor section: encourages but discourages AI use.
- Reviewer reflexes: independent rebuild on current main (#34068); API
  changes must be named in the body (#34068); architecture pushback (#33474);
  public API hesitation (#34050); commit hygiene (#34440); pre-commit run
  asked for (#33115); GUI proof with screenshots (#34473).
- Dockyard: Pixi/conda-forge, `pixi run configure`, `pixi run build`,
  `pixi run test` → `ctest --test-dir build/relWithDebInfo`. CI-measured
  macOS build 103.5 min. Pure-Python modules that import FreeCAD need a
  compiled `FreeCADCmd -t <module>`; no full GUI for headless tests.

## Qiskit/qiskit gate (source: PR mine + CONTRIBUTING.md, 2026-11-26)

- Sample: 71 merged PRs scanned, 33 genuine community PRs; squash merge in
  all 7 verified, `(#N)` suffix from the squash title. Median 11.6 days.
- Title shape `Add ...` or `Fix ...`; no `[Issue]` convention. 30/33 bodies
  carry the `### AI/LLM disclosure` template block; 14/33 use `Fixes #N`.
- CONTRIBUTING.md literal: "It is forbidden to allow an agent to post any
  content autonomously to the Qiskit repository, whether code, PRs, issues,
  or comments." And: "You must submit the pull request and drive all
  communications." And: "Generative-AI tooling *must not* be used for any
  content generation on issues labelled 'good first issue'."
- CLA: "You must be authorized to sign our Contributor License Agreement
  (CLA) for all code contributions you make." CLA assistant bot checks every
  PR. No DCO requirement found.
- CI `finalize` needs docs, lint, test-linux/macos/windows, test-rust,
  test-c-defaults, test-c-versions, test-images, miri, qpy, neko, pyo3-ffi.
  `tox -e lint` includes black, ruff, cargo fmt/clippy, reno lint. Fork PRs
  run `on: pull_request`; no repo-documented first-time approval gate.
- Reviewer reflexes: release notes requested (#17435, #16908); scope/API
  design pushback (#17524, #17453); invariants over incidental behavior
  (#17453); Rust style (#16908). Small PRs can pass one review (#17498).
- Reno: `reno new short-description-string`, file in `releasenotes/notes`,
  `reno -q lint`. Presence is reviewer-driven, not CI-enforced.
- Local build: prebuilt `qiskit-2.6.2-cp310-abi3-macosx_11_0_arm64.whl`
  exists; `pip install -e .` must build Rust (maturin), not viable at 935 MiB.

## Candidate shortlist (no open PR claims found for any of these)

- FreeCAD #34572 — Draft_Text/Label drop dashes in hyperlink paths; two regex
  char classes in `src/Mod/Draft/draftguitools/gui_hyperlink.py:95,108`.
  Pure Python, open 2026-11-23, `Status: Needs confirmation`.
- FreeCAD #34416 — FEM Elmer writes `Heat Source = Real inf` for a Total
  Power body heat on a 2D face; `_outputHeatBodyForce` in
  `src/Mod/Fem/femsolver/elmer/equations/heat_writer.py:158-190`.
- FreeCAD #33854 — legacy IFC import crashes with IfcOpenShell 0.8.5 because
  `USE_BREP_DATA` no longer exists; port the `hasattr` branch from
  `nativeifc/ifc_generator.py:399-417` to `importers/importIFC.py` and
  `importIFCmulticore.py`. `Status: Confirmed`; fork fix exists outside
  upstream, so check before competing.
- Qiskit #17459 — `CouplingMap.make_symmetric` nondeterministic with a fixed
  seed because rustworkx edge order is hash-seed dependent; maintainer gadial
  agreed the consumer must sort. `qiskit/transpiler/coupling.py:244`,
  `test/python/transpiler/test_coupling.py`. `bug`, open 2026-11-09,
  unassigned, no claimant. Best fit.
- Qiskit #15655 — `plot_gate_map` reverses caller-supplied
  `qubit_coordinates` at `qiskit/visualization/gate_map.py:1046-1047`.
  Medium confidence: the issue itself asks if the convention is intentional.
- Qiskit #13443 — timeline_drawer and unit mismatch in
  `base_scheduler.py:58`; the original repro no longer reproduces as filed.

Rejected on claim collisions or scope: FreeCAD #34383 (PR #34413 claims it),
#34386 (PR #34406), #33352 (PR #33400), #34555 (maintainer self-assigned);
Qiskit #17503 (fixed by PR #17515), #17442 (Rust, PR #16282 edits same pass),
#17454 (PRs #17456/#17492), #17398 (PR #17603), #14356 (PR #17410).

## Owner gates before any publication

- Qiskit CLA signed by the account whose email is on the commits; commits
  authored as `stussysenik` per repo rules in `AGENTS.md`.
- Human review and presentation of each PR. Agent drafts body, owner posts.
- FreeCAD: accept 21.7-day median and maintainer `Approved:` label before
  required CI runs; accept AI disclosure with `Assisted-by:` trailers.
- Disk: free at least ~5 GiB before attempting any local build; until then,
  verification is source-level plus stubbed Python repro, and PR bodies must
  say which gates could not be run.
