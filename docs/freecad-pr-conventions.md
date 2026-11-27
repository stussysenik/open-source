# FreeCAD PR conventions — mined 2026-11-26

Source: 242 merged PRs scanned, 30 community PRs from 2026-11-17 to 2026-11-25,
5–10 review threads read verbatim, `AI_POLICY.md`, `CONTRIBUTING.md`, PR
template, ruleset 4001593, `pixi.toml` and CI workflows. Full evidence:
`docs/research/2026-11-26-freecad-qiskit-preflight.md`.

- Merge method mixed by maintainer discretion; handbook calls merge commit the
  default. Title `Module: Imperative verb ...`. Body template: `## Issues`,
  `## Before and After Images`, AI checkbox; `Fixes #N` opener is normal.
- Median created→merged 21.7 days; Monday maintainer review meeting; board at
  https://github.com/orgs/FreeCAD/projects/40.
- Required: `Pixi / build_with_pixi` on macOS, Ubuntu, Windows. macOS/Windows
  jobs only run once a maintainer applies an `Approved:` label. First-time fork
  CI can need a manual start.
- No CLA, no DCO: "FreeCAD does not have a mandatory copyright assignment
  policy".
- AI policy: disclose in the PR description in natural language AND in commit
  trailers `Assisted-by: [Model-Family] ([Version/ID])`. "We will not accept
  pull requests with clearly AI-generated code, commit messages, PR
  descriptions, and responses to reviewer feedback." PRs by outsiders are
  scrutinised; maintainers may close for non-compliance.
- Reviewer reflexes: independent rebuild on current main; API changes named in
  the body; architecture and public-API pushback; commit hygiene; pre-commit
  run; manual GUI proof with screenshots for UI changes.
- Tests: `pixi run test` → `ctest --test-dir build/relWithDebInfo`;
  `FreeCADCmd -t <module>` for headless Python tests; `pixi run pre-commit
  run --files <files>`.
- Branch: fixes go to `main` and are backported by maintainers.
