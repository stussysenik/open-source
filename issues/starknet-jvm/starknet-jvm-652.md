# starknet-jvm #652 → PR #658

Issue: https://github.com/software-mansion/starknet-jvm/issues/652
PR: https://github.com/software-mansion/starknet-jvm/pull/658
State 2026-11-18: PR OPEN, not draft, MERGEABLE, `REVIEW_REQUIRED`,
maintainer edits on, head `3176b7782c`, base `main`, issue cross-referenced.
No CI workflows run on the fork branch.

## Problem

`lib/build.gradle.kts:228,243,245,247,249` and `android/build.gradle:63-67`
repeat five dependency versions as literals. The JAR and AAR share a POM but
their versions can drift. No `gradle/libs.versions.toml` existed on `main`.

## Fix

New `gradle/libs.versions.toml` holds five versions and six library aliases;
both module build files use catalog accessors. Three files, +24/−10.

## Verification on the exact commit

- Scratch assertion: exit 1 on base (no catalog, duplicated literals), exit 0
  after the change.
- `./gradlew help --no-daemon` exit 0 — configures all modules, so both the
  Kotlin DSL and Groovy accessors resolve.
- `./gradlew :lib:compileKotlin --no-daemon` exit 0.
- `./gradlew :lib:test --no-daemon -x :lib:compileContracts`: 309 tests,
  5 failed, 43 skipped. Clean-base control: identical 309 / 5 / 43 — no
  regression. The five need Cairo contract artifacts from `asdf` + Scarb
  0.4.0 / 0.7.0 / 2.6.0, unavailable here.
- Pre-existing unstaged `gradlew.bat` and initialized submodules were left
  untouched and unstaged; the commit contains only the three intended files.

Commit `3176b77` is unsigned; the SSH signing key needs a passphrase not
available here, and unsigned commits merge routinely in this repo.

## Why this repo

8 maintainer-merged outside PRs in the last 100, median 75.7 h, latest
#656 merged 2026-11-16 in 2.74 h. No CLA, no open PR referencing #652 at
selection time (rechecked directly, not just via search summaries).

## Candidate-validation lesson

Two earlier "best" picks were already fixed on main
(`react-native-svg#3074` via commit `b6269e0`, `react-native-executorch#1581`
via merged PR #1586), and `react-native-svg#3092` had open PR #3093 despite a
sweep reporting no references. Every candidate now needs a current-main code
quote plus a direct open-PR `#N` check immediately before coding.

## Lifecycle checklist

Pointer: `issues/CHECKLIST.md`. Current step: PR open, awaiting maintainer review.
No reviewer reply or merge action without owner authorization.
