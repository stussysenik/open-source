# react-native-svg fix-PR conventions

What `software-mansion/react-native-svg` expects for a small fix PR. Mined
2026-11-26 from the 30 most recent merged community PRs (raw evidence in the
2026-11-26 session; `gh api repos/software-mansion/react-native-svg/pulls?state=closed`
→ 765 merges, 395 eligible after dropping bots and org staff). Read before
opening or replying to a PR here.

## Merge mechanics

- Squash, 10/10 sampled merges: one-parent commit titled `<PR title> (#n)`.
- 0/30 community PRs carried a label; 0/30 had a CLA bot check.
- Single-maintainer bottleneck: `jakex7` merged 28/30 and authored 29 review
  events in a 20-PR sample; `kacperzolkiewski` merged 2.
- Median created→merged 6.26d (5.93d without the 1463.6d outlier); 4/30 under
  1d, 17/30 under 7d. Slow PRs wait on the maintainer, not CI.
- Fork PRs run normally; no `action_required` in the sampled rollups.

## PR template — fill it section by section

`.github/PULL_REQUEST_TEMPLATE.md` asks for:

- `# Summary` — motivation, issue link, implementation, affected area
- `## Test Plan` — exact commands, prerequisite section, reproduction steps
- `## Compatibility` — OS table (iOS / MacOS / Android / Web)
- `## Checklist` — four boxes; unchecked boxes merged anyway (#3131, #3104)

Compliance in the sample: Summary 30/30, Test Plan 28/30, Compatibility 25/30,
Checklist 26/30. Titles are lowercase prefixes: `fix:`, `feat:`, `docs:`,
`chore:`, `refactor:`, `perf:`, `test:`. `Fixes #N` appeared in only 4/30 —
most bodies link the issue inline.

## Review reflexes

- **Rejects narrow patches.** #2717: "should be a more generic solution rather
  than try-catching this one" — the reviewer wants all cases covered, not the
  one in the report. #3022: blank inline `suggestion` on a podspec line.
- Approvals are one line: "Thank you for contribution" (#3104), "LGTM, thank
  you!" (#2798). Approval → merge in minutes.
- Closed-unmerged shows the bar: #3019 closed in favor of another PR; #2993
  self-closed for inactivity. Being right is not enough.

## Gates

- Local: `yarn test` (lint + tsc), `yarn lint`, `yarn tsc`, `yarn jest`.
- CI: `Test JS build` (`yarn install --frozen-lockfile`, `yarn bob`, `yarn test`),
  `Example Android/iOS/macOS check`, `Test Windows build`, `E2E Android/iOS`,
  `Test consistency between Paper & Fabric` (path-gated `src/fabric/**`,
  `android/src/paper/**`).
- No REST-visible branch protection; unrelated example builds have merged red
  (#3022 macOS, #2939 Windows, #3104 test cancelled). Do not treat those as
  blockers, but do run the JS gates locally.
- Java formatting is `spotless` via `android/gradlew -p android spotlessJavaCheck`.
  It fails on clean `main` (pre-existing violations) — compare against the
  clean-tree control, not a bare green.

## Policy

- MIT license via CONTRIBUTING.md; no CLA, no DCO, no agent ban in the tree.
- No formal AI rule. One sampled body disclosed AI (#3104, "Prepared with AI
  assistance (Claude Code); reviewed and tested by me") and merged without
  comment — disclosure is customary, not mandated.
- Honest test plans are accepted: #3056 said "Type-only; no device or simulator
  test" and merged. Say what was not run; do not claim a device proof.
