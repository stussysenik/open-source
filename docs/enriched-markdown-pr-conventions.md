# enriched-markdown — PR conventions

Dated mine: 2026-11-20. Source: 30 sampled merged community PRs, 5–10 review
threads verbatim, 3 full merged PR bodies, CONTRIBUTING.md and
`.github/PULL_REQUEST_TEMPLATE.md` in `/Users/senik/Desktop/enriched-markdown`.
Supersede when >14 days stale.

## Hard gates

- Base branch `main`; feature/topic branch off `main`
- Squash merge; single-parent commit, message = PR title + `(#N)`
- Conventional commits mandated by CONTRIBUTING.md (`fix:` / `feat:` / `docs:`)
- No labels on community PRs; no CLA/DCO gate
- PR template `### What/Why?` + `### Testing` + `### PR Checklist`, all filled
- Checklist: compiles iOS, compiles Android, docs updated if needed, example
  app run, E2E passing, required E2E tests added if applicable
- CI gates: `android-kotlin-lint`, `android-unit-tests`, `rn-build-android`,
  `rn-android-unit-tests`, `core-tests`, `rn-lint` (`yarn lint`,
  `yarn typecheck`); docs checks if docs touched
- Screenshots optional; if attached, use `<img src="" width=200/>` with a
  before/after or iOS/Android comparison table

## Reviewer reflexes (from merged + closed-unmerged)

- Median review 2.0d (n=23), median merge 4.2d (n=24); fast native fixes
  6.4h–2.0d
- Maintainers reproduce on-device first (#1011/#1012 "I reproduced … on an
  Android emulator"); wrong-approach PRs closed outright (#933, #1090)
- Merged bodies lead with root cause + exact error + repro commit/device +
  honest "not tested" lines (#1087, #971, #699) — match that shape
- Work often resumes in a fresh PR after a close; apply nits, stay responsive

## Honesty on the PR Checklist

- Local environment has no Java runtime, Gradle or Android SDK — Android
  compile and E2E cannot be run locally
- Leave those boxes unchecked and state the caveat in `### Testing`; a false
  tick is a defect (ULTIMATE.md §10 "a tick is a claim")

## Our issue — #1208

- Fix absent from main: `EnrichedMarkdownTextInputView.kt:661-666` still calls
  `applyFormattingAndEmit()` before `pendingStyles.clear()`,
  `pendingStyleRemovals.clear()`, `seedPendingStylesFromSelection(selStart,
  selEnd)`
- Applied reorder: `pendingStyles.clear()` → `pendingStyleRemovals.clear()` →
  `seedPendingStylesFromSelection(selStart, selEnd)` →
  `applyFormattingAndEmit()`
- `fix:` title; `Fixes #1208` in `### What/Why?`; reporter supplied root cause
  + device repro + exact patch, static review confirms, CI compiles native
- No open PR references #1208; nearest is #1184 (jnowakow), CMake only
