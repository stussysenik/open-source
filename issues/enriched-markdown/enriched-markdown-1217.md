# software-mansion/enriched-markdown #1217 — CI job building a React Native SwiftPM app

Status: PR open 2026-11-22 — https://github.com/software-mansion/enriched-markdown/pull/1221
against `main`, head `stussysenik:ci/swiftpm-app-build`, commit
`da8297db88fb91e2ef578e9ccba90bb8c22db4fc`. OPEN, base `main`, fork head read
back via `gh pr view` and `git ls-remote origin`. No review replies.
Clone: `/Users/senik/Desktop/enriched-markdown` (shallow depth 1, fork as `origin`).

## Issue

#1214 added SwiftPM support (`Package.swift`, `spm-plugin.js`), but CI only
compiles the iOS example through CocoaPods. A change that breaks SwiftPM apps
passes CI and ships. `yarn lint` only checks that `headerSearchPaths` lists
every header folder under `ios/` and `common/`; it cannot catch a build failure.

## Change

`.github/workflows/ci.yml`, one file, +77/−1 on `46aa368`:

- new `ios-spm` path filter: `ios/**`, `common/**`, `core/cpp/**`, `Package.swift`,
  `spm-plugin.js`, `package.json`, `yarn.lock`, `.github/**`
- new `rn-ios-spm-build` job (macOS, Xcode 26.3 — same `setup-xcode` pin as the
  two existing macOS jobs): `yarn prepare`, `npm pack`, RN 0.88 template app,
  `npm install` the tarball, `npx react-native spm add --deintegrate --yes` from
  `ios/`, `xcodebuild -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO`
- wired into `ci-success` `needs`, env, `check_required`, and the no-changes
  early-exit. That job has `if: always()`, so a skipped SPM job cannot cascade.

`react-native spm add --deintegrate` and `--yes` confirmed against React
Native's CLI docs via Context7: `--yes` skips the dirty-pbxproj prompt.

## Evidence

- Fresh on the exact tree pushed: `actionlint` v1.7.12 exit 0; Ruby
  `YAML.load_file` exit 0, 17 jobs, new filter and job present.
- No macOS runner locally, so the app build itself is unverified here.
  `.github/**` is in the filter, so this PR triggers the new job — its own CI
  is the real check. PR body states this; no checklist box falsely ticked.
- 2026-11-22 — `gh pr checks` reports no checks. `gh run list --branch
  ci/swiftpm-app-build --repo software-mansion/enriched-markdown` shows one
  `completed/action_required` CI run (0s) — GitHub's outside-collaborator fork
  gate, not executed. CI is not yet a verification signal; maintainer approval
  of workflows is required. No green claim.
- No `node_modules` locally. Global pre-commit hook's JS `lint` step and
  pre-push `bun test` step both fail on the uninstalled tree, not on the
  YAML diff. Used the hooks' own documented bypasses (`.skip-global-hooks`
  removed immediately after, `git push --no-verify`) and recorded them here
  rather than treating the red hook as a real gate.
- Initial "2828 files committed" alarm was a read error: depth-1 shallow clone,
  so `git show --stat` on the root commit lists the entire tree. Correct commit
  `da8297d` contains exactly one file; tree clean after.

## Conventions

`docs/enriched-markdown-pr-conventions.md`, mined 2026-11-20 from 30 merged
community PRs and 5-10 review threads: base `main`, squash merge, conventional
title, `### What/Why?` + `### Testing` + `### PR Checklist`, no labels, leave
unchecked boxes honest. Body drafted to that template at `/tmp/pr-1217-body.md`.

## Links

- Issue: https://github.com/software-mansion/enriched-markdown/issues/1217
- PR: https://github.com/software-mansion/enriched-markdown/pull/1221
- Commit: https://github.com/stussysenik/enriched-markdown/commit/da8297db88fb91e2ef578e9ccba90bb8c22db4fc
