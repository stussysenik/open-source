# software-mansion/starknet-jvm #658 — Centralize shared dependency versions in a Gradle catalog

Status: fix pushed 2026-11-20 to PR https://github.com/software-mansion/starknet-jvm/pull/658
against `main`, head `stussysenik:docs/dependency-version-catalog`, commit
`950ab1cb110a70a06311cc1f0a3a664664bd346b`. PR open, un-merged.
Clone: `/Users/senik/Desktop/starknet-jvm` (shallow, fork as `origin`).
Pre-fix PR head was `3176b7782ccdda1330374d16218532dd3e461c8b`, which already
introduced a partial catalog for six library versions.

## Maintainer request

`snickerdoodle2`, review on #658, verbatim:

> Hi, thanks for the contribution! Could you move **all** dependencies to
> `gradle/libs.versions.toml`?
>
> I believe it's better to have single source of truth

and on the PR thread:

> Note: dependabot supports `gradle/libs.versions.toml`

Scope was every dependency and plugin version, not only the six already in the
partial catalog.

## Change

Six files, +73/−30:

- `gradle/libs.versions.toml` — 22 versions, 21 libraries, 8 plugins. Added
  versions and aliases for Android Gradle plugin, Dokka, Kotlinter, Kover,
  Nexus publish, JUnit 4/5, Mockito, AndroidX test/core/appcompat/constraintlayout,
  Material, coroutines and starknet. All eight root plugin declarations now have
  `[plugins]` aliases.
- `build.gradle.kts` — eight `id(...) version "..."` declarations replaced with
  `alias(libs.plugins....)`.
- `android/build.gradle` — three hardcoded test versions to catalog aliases.
- `lib/build.gradle.kts` — JUnit 5, platform launcher, Mockito and the Dokka
  kotlin-as-java-plugin version to catalog aliases.
- `androiddemo/build.gradle.kts` — AndroidX, Material, coroutines, JUnit and
  Espresso to aliases. The `@aar` dependency keeps its inline notation (catalog
  aliases cannot carry an artifact-only suffix) but sources its version through
  `libs.versions.starknet.get()`.
- `javademo/build.gradle.kts` — starknet and JUnit 5 to aliases.

The `allprojects { version = "0.18.0" }` is the library's own publish version,
not a dependency, and was left alone. The Mockito pin rationale moved from an
inline comment to the catalog line that now owns the value.

## Evidence

- RED→GREEN: `catalog-check.py` scans every `*.gradle`/`*.gradle.kts` for
  `group:artifact:digit...` literals and versioned `id(...)`, and checks every
  `libs.*` reference against the catalog. RED before: `hardcoded=30 bad_refs=0`,
  exit 1. GREEN after: `hardcoded=0 bad_refs=0`, exit 0.
- TOML parsed with `tomllib`: 22 versions, 21 libraries, 8 plugins.
- Zero alias prefix conflicts (`foo` vs `foo-bar`) across all three sections —
  this is the rule that would otherwise break Gradle accessor generation.
- All eight `[plugins]` `id` values compared against the originals: no mismatch.
- `git diff --check`: exit 0.
- Repo pre-commit hook: all five checks passed, commit message format valid.
- Local commit `950ab1c` as `stussysenik` /
  `35629779+stussysenik@users.noreply.github.com`.
- Pushed to `origin docs/dependency-version-catalog`; `git ls-remote` read back
  `950ab1cb110a70a06311cc1f0a3a664664bd346b`.
- PR head via `gh api repos/software-mansion/starknet-jvm/pulls/658` matches
  the pushed commit.

## Not run

No Gradle execution: no Java runtime on this machine (`java -version` fails),
and the data volume is 99% full with 2.9Gi free, so no toolchain download.
Verification is structural (TOML parse, alias rules, regex scan, plugin-id
cross-check). CI is the final gate for the Gradle build itself. This limit is
stated honestly here; the PR body is unchanged.

`gradlew.bat` shows as modified in the clone — a CRLF checkout artifact from
`.gitattributes` (`*.bat text eol=crlf`), present before any edit. It was never
staged; only the six owned files were committed by explicit path.

## Publishing

Owner yes covered this PR this turn. No PR body edit, no review reply, no
comment on any other PR. No screenshots (no visual change).
