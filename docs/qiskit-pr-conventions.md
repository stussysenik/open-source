# Qiskit PR conventions — mined 2026-11-26

Source: 71 merged PRs scanned, 33 community PRs sampled, 9 review threads read
verbatim, `CONTRIBUTING.md`, PR template, `branch-protection.yml`, `lint.yml`,
`qiskit_bot.yaml`. Full evidence:
`docs/research/2026-11-26-freecad-qiskit-preflight.md`.

- Squash merge; the PR title becomes the commit summary and CI changelog
  generation reads PR numbers from git log. Median created→merged 11.6 days.
- Title `Add ...` / `Fix ...`; no `[Issue]` convention. Body must fill the
  template, including `### AI/LLM disclosure`; `Fixes #N` exact phrasing.
- CLA mandatory: "You must be authorized to sign our Contributor License
  Agreement (CLA) for all code contributions you make." Bot checks every PR.
  No DCO requirement found.
- Agent policy: "It is forbidden to allow an agent to post any content
  autonomously to the Qiskit repository, whether code, PRs, issues, or
  comments." The human submits and drives all communication, has fully
  reviewed and can explain the code. Generative AI must not be used for any
  content generation on `good first issue` issues; other AI use disclosed in
  the PR template.
- `Community PR` and `Changelog: *` labels are bot/maintainer applied, though
  authors also self-apply some labels. `Changelog: Fixed` needed for user-visible
  fixes; request it in the body.
- CI `finalize` needs docs, lint, test-linux/macos/windows, test-rust,
  test-c-defaults, test-c-versions, test-images, miri, qpy, neko, pyo3-ffi.
  `tox -e lint` includes black, ruff, cargo fmt/clippy and `reno -q lint`.
- Releases notes: `reno new short-description-string` →
  `releasenotes/notes/*.yaml`, `fixes:` for bug fixes. Presence is
  reviewer-driven; `reno lint` checks syntax, not presence.
- Reviewer reflexes: release notes for user-visible changes; scope/API design;
  reliance on documented invariants over incidental behavior; Rust style.
  Small PRs can pass in one review; refactors get deep scrutiny.
