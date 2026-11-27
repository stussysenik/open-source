# software-mansion "other repos" — validated candidate research (2026-11-18)

Read-only research. Commands used only: `gh api`, `gh api graphql`, `jq`, `base64 -d`, `nl`, `grep`.
No clone, fork, commit, push, PR, issue comment, reviewer reply, or code edit.

Why this file exists: the earlier candidate lists (`2026-11-18-software-mansion-org-sweep.md`
§ Candidate issues, `2026-11-18-sw-mansion-rust-elixir-raw.md` § The 5 best concrete
candidate issues) were produced without re-reading current `main`. Several of those
picks turned out to be assigned, claimed, or already implemented. Every candidate below
is re-verified against the current default-branch file at `?ref=<default>`.

## Method

1. Open issues created `>= 2026-10-20`, PRs excluded, one saved JSON per repo:
   `gh api "search/issues?q=repo:software-mansion/<r>+is:issue+is:open+created:%3E=2026-10-20&per_page=100&sort=created&order=desc"`.
   `total_count` is authoritative; duplicate label rows in the display below are a
   display artifact (one row per label), de-duplicated by issue number.
2. Open PRs flattened from `gh api "repos/software-mansion/<r>/pulls?state=open&per_page=100" --paginate --slurp`
   with `jq '[.[][]]'`. Every PR title + body scanned for `#<number>` with a
   word-boundary-safe pattern (`#N([^0-9]|$)`).
3. Current-default-branch file fetched with
   `gh api "repos/software-mansion/<r>/contents/<path>?ref=<ref>" --jq '.content' | base64 -d`.
   `ref=main` unless the repo's default branch differs (starknet.py = `development`,
   smelter = `master`). `main` does not exist as a ref in starknet.py (404 on
   `git/ref/heads/main`); this is stated rather than papered over.
4. Merge gate via GraphQL, `pullRequests(states:MERGED, first:100, orderBy:{field:UPDATED_AT,direction:DESC})`
   (GitHub GraphQL reuses `IssueOrder`, so `MERGED_AT` is invalid), re-sorted locally by
   `mergedAt` desc. Community = author not in the 58 public org members and not in the
   known write-access extras (`maciektr ddoktorski franciszekjob mat-hek p-malecki
   srzeszut dimamik bartekryba ksew1 drknzz pFornagiel`), not a bot, and `mergedBy !=
   author`. "median h" is over up to 30 such PRs; where fewer than 30 exist in the
   100-PR window, `n` is printed instead of pretending a 30-PR sample.

## 1. Open issues created since 2026-10-20 (PRs excluded)

Age = days before 2026-11-18. `c:` = comment count, `a:` = assignee.

### scarb — TOTAL 0
No open issue created since 2026-10-20. Earlier pick `scarb#1041` is 1044 days old
(outside this window); `#623` and `#1152` are claimed in comments (prior file § Explicitly avoid).

### pathfinder — TOTAL 9
```
#3622 2026-11-11  6d c:1 a:franciszekjob  Performance tuning docs guide
#3621 2026-11-11  6d c:0 a:franciszekjob  Benchmark different database engine
#3620 2026-11-10  7d c:0 a:ddoktorski     Narrow the search for event Bloom filters
#3619 2026-11-10  7d c:0 a:franciszekjob  Improve trie pruning deletes
#3618 2026-11-10  7d c:0 a:franciszekjob  Estimate the gain from changing how transactions are stored
#3616 2026-11-09  8d c:0 a:franciszekjob  Reproducible performance benchmark suite
#3615 2026-11-09  8d c:0 a:ddoktorski     Improve snapshot docs        <- ASSIGNED, prior pick, REJECT
#3614 2026-11-09  8d c:0 a:franciszekjob  Prepare workload-specific hardware profiles
#3613 2026-11-09  8d c:0 a:-              Performance improvements      <- umbrella, no spec
```
Only `#3613` is unassigned; its body is one line ("Umbrella issue for performance work
that came out of benchmarking Pathfinder") — not a small-diff spec. Prior picks `#3615`
(assigned) and `#3622` (assigned) are REJECTED-ASSIGNED.

### starknet-jvm — TOTAL 5
```
#652 2026-11-12  6d c:0 a:-  Centralize shared JVM and Android dependency versions
#648 2026-11-09  9d c:0 a:-  Setup typo checks in CI            (empty body)
#647 2026-11-09  9d c:0 a:-  Setup stale bot for PRs            (empty body)
#646 2026-11-09  9d c:0 a:-  Maintenance improvements            (empty body)
#641 2026-10-22 27d c:0 a:-  Re-enable the `get storage proof` network test
```
All five unassigned; zero PR references (see §3). No claim comments found on `#652`,
`#641`, `#648`.

### cairo-lint — TOTAL 0
### cairo-profiler — TOTAL 0
### live-debugger — TOTAL 0
### voyager — TOTAL 0
### smelter — TOTAL 0

### cairols — TOTAL 4
```
#1438 2026-11-04 14d c:0 a:-          Make sure all completions take the text before the cursor when searching completions. (empty body)
#1434 2026-10-29 20d c:0 a:-          Inconsistent `completion_label` for methods `name()`, `name(...)`
#1431 2026-10-26 23d c:0 a:hakiers    [BLOCKED BY CAIRO BUG] Navigation doesn't work inside multi-token declarative macro arguments   <- ASSIGNED + label Waiting: external
#1427 2026-10-21 28d c:0 a:-          Get rid of `cargo-machete` in multiple repos
```
`#1434` body is only a link to PR 1424 discussion; it is a code-behaviour bug, not a
config/doc/test diff.

### popcorn — TOTAL 1
```
#929 2026-11-16  2d c:3 a:-  published .d.ts files lack extensions on relative imports, breaking moduleResolution node16/nodenext
```
REJECTED: open PR `#930` "Fix #929: add .js extensions to relative imports in JS sources"
(title and body both contain `#929`); issue comment 2026-11-16 by `Huyvux12` links a
claim file; maintainer `jgonet` objected to the approach (2026-11-16), so this is both
claimed and design-contested.

### enriched-markdown — TOTAL 20
```
#1212 2026-11-18  0d c:0 a:-         iOS: code block allocates a full-size backing store (drawRect), hundreds of MB for long blocks
#1208 2026-11-17  1d c:0 a:-         Android: onChangeState keeps reporting an inline style as active after toggled off on a selection  <- prior pick
#1191 2026-11-15  3d c:0 a:-         Android: build the markdown view managers' configs on demand instead of at startup
#1186 2026-11-14  4d c:0 a:-         iOS: text that becomes a link while streaming keeps the plain text color   <- PR #1190
#1152 2026-11-09  9d c:1 a:-         add diff/patch to the curated tree-sitter grammar list   <- maintainer said "our team will ... implement it"
#1147 2026-11-09  9d c:0 a:-         Android: Yoga re-measure changes ImageSpan state while the UI thread draws
#1137 2026-11-06 12d c:1 a:-         Feature Request: Real-time collaboration support via Yjs
#1127 2026-11-02 16d c:3 a:jnowakow  iOS getMarkdown()/setValue() round-trip loses content             <- ASSIGNED
#1120 2026-11-02 16d c:4 a:maksg     iOS Main Thread Checker: inline-code measurement off main         <- ASSIGNED
#1118 2026-11-02 16d c:2 a:jnowakow  Web: long URLs and words don't wrap                               <- ASSIGNED + PR
#1117 2026-11-01 17d c:1 a:Redy144   Ship a Package.swift                                              <- ASSIGNED
#1114 2026-10-30 19d c:1 a:-         Opt-in wiki link support via md4cFlags.wikiLinks
#1110 2026-10-29 20d c:0 a:jnowakow  Web: renders nothing on first render on SSR                       <- ASSIGNED + PR
#1100 2026-10-27 22d c:1 a:-         Support selecting and copying text within table cells
#1084 2026-10-24 25d c:1 a:-         Web: onLinkPress swallows cmd/ctrl/shift-click  [help wanted]    <- PR #1097
#1082 2026-10-24 25d c:6 a:jnowakow  Web: renders nothing on first render, stale content              <- ASSIGNED
#1081 2026-10-24 25d c:1 a:-         Web: images inside a link render as block images [help wanted]   <- PR #1098
#1072 2026-10-23 26d c:0 a:-         Android: code block box in RTL list ignores paragraph direction
#1051 2026-10-21 28d c:1 a:-         RN: optional hierarchical ordered-list numbering                 <- PR #1053
#1050 2026-10-21 28d c:1 a:-         RN: opt-in table row borders and header styling                 <- PR #1052
```
`#1208` (the prior pick) is still open and unassigned with no PR reference, but it is a
Kotlin/Android state-tracking bug in a repo whose PR template demands iOS + Android +
E2E evidence — not a small diff. `#1152` has a maintainer comment on 2026-11-10:
"Our team will do our best to implement it in the future however we can't promise when
we'll be free to work on it" — treated as team-owned, REJECTED-CLAIMED despite no formal
assignee. Its current-main gap is documented below as a rejected-but-verified finding.

### react-native-enriched-html — TOTAL 3
```
#862 2026-11-11  7d c:0 a:-  Option to disable custom styles from pasted HTML
#855 2026-11-04 14d c:0 a:-  Typing or autocorrecting inside a mention strips it   <- PR #858
#832 2026-10-22 27d c:1 a:-  Vertical spacing for headings/lists in htmlStyle       <- PR #838
```
`#862` has no PR reference, but its own body enumerates parser + normalizer changes on
web, iOS and Android (`EnrichedCustomStyleSpan`, `onChangeHtml`) — not a small diff.

### starknet.py — TOTAL 4
```
#1738 2026-11-09 9d c:0 a:-  Setup typo checks for CI       (empty body)
#1737 2026-11-09 9d c:0 a:-  Setup stale bot for PRs        (empty body)
#1736 2026-11-09 9d c:0 a:-  Setup actions dependabot        (empty body)
#1735 2026-11-09 9d c:0 a:-  Maintenance improvements        (empty body)
```
All four unassigned, zero comments, zero open PRs in the repo (fresh `state=open`
query returned 0). No merged PR references any of them.

## 2. Current-default-branch verification of promising candidates

### VALIDATED — software-mansion/starknet-jvm#652 "Centralize shared JVM and Android dependency versions"
Ref `main`. Gap still present.
- `git/trees/main?recursive=1` filtered on `gradle|versions.toml` returns only
  `gradle`, `gradle/wrapper`, `gradle/wrapper/gradle-wrapper.jar`,
  `gradle/wrapper/gradle-wrapper.properties` — **no `gradle/libs.versions.toml`**.
- `lib/build.gradle.kts`:
  ```
  223  dependencies {
  225      implementation(platform("org.jetbrains.kotlin:kotlin-bom"))
  228      implementation("org.jetbrains.kotlin:kotlin-stdlib-jdk8:2.4.21")
  234      testImplementation("org.junit.jupiter:junit-jupiter-params:6.1.3")
  235      testImplementation("org.junit.jupiter:junit-jupiter-engine:6.1.3")
  243      implementation("org.bouncycastle:bcprov-jdk18on:1.86")
  245      implementation("com.squareup.okhttp3:okhttp:5.5.1")
  247      implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:1.12.0")
  249      implementation("com.github.zafarkhaja:java-semver:0.10.2")
  ```
- `android/build.gradle` duplicates five of those literals:
  ```
  59   dependencies {
  63       implementation 'org.bouncycastle:bcprov-jdk18on:1.86'
  64       implementation 'com.squareup.okhttp3:okhttp:5.5.1'
  65       implementation 'org.jetbrains.kotlinx:kotlinx-serialization-json:1.12.0'
  66       implementation 'org.jetbrains.kotlin:kotlin-reflect:2.4.21'
  67       implementation 'com.github.zafarkhaja:java-semver:0.10.2'
  ```
Issue body supplies the mechanism (`gradle/libs.versions.toml`) and two Gradle doc
links. Config-only; build is the verifier.

### VALIDATED — software-mansion/cairols#1427 "Get rid of `cargo-machete` in multiple repos"
Ref `main`. Gap still present.
- `.github/workflows/ci.yml`:
  ```
  100      - uses: taiki-e/install-action@v2.90.3
  101        with:
  102          tool: cargo-machete
  103      - run: cargo machete
  ```
- `search/code?q=repo:software-mansion/cairols+cargo-machete` → 2 hits:
  `.github/workflows/ci.yml` and `tests/scarb_procedural_macros_v2/Cargo.toml`
  (a `[[package.metadata.cargo-machete]] ignored` entry, not the CI step).
Issue body: "As for now, `cargo check` checks it itself, so theres no point of keeping
the machete as part of the CIs." Scope note: body names four repos
(scarb, cairols, cairo-lint, cairo-toolchain-xtasks); scarb's `ci.yml` and
cairo-lint's `ci.yml` also still reference cargo-machete. A single-repo PR is possible
but does not close the whole issue.

### VALIDATED — software-mansion/starknet-jvm#641 "Re-enable the `get storage proof` network test"
Ref `main`. Gap still present.
- `lib/src/test/kotlin/network/provider/ProviderTest.kt`:
  ```
  575      @Disabled("TODO(#641)")
  576      @Test
  577      fun `get storage proof`() {
  578          assumeTrue(NetworkConfig.isTestEnabled(requiresGas = false))
  579
  580          val erc20BalancesKey = StorageKey("0x45524332305f62616c616e636573")
  581          val request =
  582              provider.getStorageProof(
  583                  blockId = BlockId.Number(556669),
  ```
Exact `TODO(#641)` marker still in source; test-only file. Caveat: the issue also asks
to pick a block the configured node still serves and update expected roots/proof sizes,
which needs a live RPC endpoint with credentials (`NETWORK_TEST_MODE=all`,
`TESTNET_RPC_URL` in `.github/workflows/checks.yml`).

### VALIDATED — software-mansion/starknet.py#1736 "Setup actions dependabot"
Ref `development` (repo has no `main` ref — 404). Gap present but partial.
- `.github/dependabot.yml` entire file, lines 6–17:
  ```
  6   version: 2
  7   updates:
  8     - package-ecosystem: "pip" # See documentation for possible values
  9       directory: "/" # Location of package manifests
  10      schedule:
  11        interval: "monthly"
  12      versioning-strategy: increase-if-necessary
  13      groups:
  14        production-dependencies:
  15          dependency-type: "production"
  16        dev-dependencies:
  17          dependency-type: "development"
  ```
No `package-ecosystem: "github-actions"` entry. `git log -- path` shows this file was
last changed 2023-08-23 (`3bd0f1f3`), so the gap is not a recent regression.
Counter-evidence to weigh: the repo pins actions via `.github/workflows/actions.lock`
(machine-generated by `gh actions-lock`) and `verify-lockfile.yml` fails when the
lockfile is out of sync. Adding a github-actions dependabot entry therefore implies
regenerating that lockfile on each bump — a small config diff, but not a pure one-file
edit. Issue body is empty, so the exact intent is inferred from the title only.

### VALIDATED — software-mansion/starknet-jvm#648 "Setup typo checks in CI"
Ref `main`. Gap present (absence verified two ways).
- `search/code?q=repo:software-mansion/starknet-jvm+typos` → `total_count: 0`.
- `git/trees/main?recursive=1` filtered on `stale|typo` → no paths.
- `.github/workflows/checks.yml` `lint` job, lines 109–134, ends at a single Kotlin
  lint step:
  ```
  109    lint:
  110      runs-on: ubuntu-latest
  111      steps:
  112        - uses: actions/checkout@v3.7.0
  ...
  132        - name: Lint
  133          run: ./gradlew :lib:lintKotlin
  134
  135    check-guides:
  ```
No spelling/typo step anywhere in `.github/workflows/`. Issue body is empty; the tool
choice (`crate-ci/typos` + config) is an implementation decision, not specified upstream.

### REJECTED-ALREADY-FIXED / REJECTED-CLAIMED checks on earlier picks
- `popcorn#929` — REJECTED-PR-EXISTS. Open PR `#930` is a complete fix with a real
  `node_modules` copy repro; maintainer objected to the approach in-thread.
- `pathfinder#3615` — REJECTED-ASSIGNED (`ddoktorski`). Doc gap itself is real but
  the owner is on it. `pathfinder#3622` — REJECTED-ASSIGNED (`franciszekjob`).
- `enriched-markdown#1152` — REJECTED-CLAIMED by maintainer comment 2026-11-10.
  Current-main proof that the gap is real (for the record): `vendor/grammar-versions.json`
  has a `"grammars"` object with keys json/html/css/markdown/yaml/go/java/... and no
  `diff` or `patch`; `packages/core/cpp/highlight/CodeBlockLanguages.cpp:20-50` is a
  `constexpr std::array<LanguageName, 42>` whose sorted keys run
  `"dockerfile"` → `"go"` → ... → `"css"` → `"js"` → `"json"` and contain no
  `diff`/`patch`; the repo tree has no path matching `diff`. A file search for
  `diff|patch` in `vendor/grammar-versions.json`, both `CodeBlockLanguages.cpp` files
  and the tree returned zero hits. Still not a valid candidate because of the claim.
- `enriched-markdown#1208` — not fixed, not claimed, but rejected on size/cost: Kotlin
  multiplatform state bug + iOS/Android/E2E PR checklist. No PR reference found.
- `scarb#1041` — outside the 2026-10-20 window (1044 days old); not re-verified here.
- `react-native-enriched-html#862` — open, unassigned, no PR, but a three-platform
  parser/normalizer feature. No PR reference found.
- `starknet-jvm#647`, `#646`, `starknet.py#1738`, `#1737`, `#1735` — same class as
  #648/#1736 (empty body). Not claimed, no PR, gaps plausible; left as alternates.

## 3. Open-PR collision scan (all open PRs, title + body, paginated)

Open-PR counts freshly fetched: scarb 2, pathfinder 0, starknet-jvm 2, cairo-lint 9,
cairols 2, cairo-profiler 0, live-debugger 0, voyager 14, popcorn 11,
enriched-markdown 55, react-native-enriched-html 33, smelter 16, starknet.py 0.

Exact `#N` matches against the validated candidates:
```
starknet-jvm#652  PRrefs=0
starknet-jvm#648  PRrefs=0
starknet-jvm#641  PRrefs=0
starknet.py#1736  PRrefs=0
cairols#1427      PRrefs=0
```
Rejected because a PR references the number:
```
popcorn#929       -> PR #930
enriched-markdown#1186 -> PR #1190
enriched-markdown#1084 -> PR #1097
enriched-markdown#1081 -> PR #1098
enriched-markdown#1051 -> PR #1053
enriched-markdown#1050 -> PR #1052
react-native-enriched-html#855 -> PR #858
react-native-enriched-html#832 -> PR #838
```
Caveat from the record: this is a literal `#N` string scan of title+body, not a
semantic scan; a PR that fixes an issue without naming it would not be caught.

## 4. Contribution gates

Sources: fresh tree/PR queries plus `2026-11-18-sw-mansion-rust-elixir-raw.md` §
Contribution gates by repo and `2026-11-18-sw-mansion-tooling-raw.md` for the RN repo.
Merge sample = up to 30 `mergedBy != author` community PRs from the last 100 merged.

| Repo | CONTRIBUTING | PR template | CLA / AI rule | Starter labels | Last community merge | n / median h | Self-merge dominated |
|---|---|---|---|---|---|---|---|
| scarb | yes, "open for contributions" | no | none / none | 5 GFI + 9 HW | 2026-11-10 (#3309) | 3 / 123.7 | yes (4 genuine outside PRs in 100) |
| pathfinder | `contributing.md` | yes + CODEOWNERS | none / none | none | 2026-09-09 (#3549) | 5 / 19.5 | yes (14/15 sample self-merged) |
| starknet-jvm | no | yes + CODEOWNERS | none / none | none | 2026-11-16 (#656) | 8 / 75.7 | yes in raw sample (10/14 self-merged); genuine lane exists |
| cairo-lint | yes | no | none / none | 2 GFI | none in 100 | 0 / — | yes (7/7 self-merged) |
| cairols | yes, "open for contributions" | no + CODEOWNERS | none / none | 5 HW | 2026-10-27 (#1392) | 2 / 729.9 | yes |
| cairo-profiler | no | yes | none / none | none | 2026-09-07 (#268) | not recomputed | yes |
| live-debugger | yes, explicit welcome | no | none / none | labels unused | 2026-11-10 (#1014) | 9 / 124.1 | no (9/9 outsider-written, maintainer-merged) |
| voyager | no | no; AGENTS.md + CLAUDE.md + `@claude review` restricted to OWNER/MEMBER/COLLABORATOR | none / none | none | none in 100 | 0 / — | yes |
| popcorn | no | no | none / none | none | 2026-10-13 (#854) | not recomputed | mostly yes |
| enriched-markdown | yes | yes, checklist iOS+Android+E2E | none / none | none | 2026-11-17 | 26 / 155.4 | no, but 55 open PRs and heavy gate |
| react-native-enriched-html | no | no | none / none | GFI + HW defined | not recomputed | — | — |
| smelter | no; CODEOWNERS + per-area CLAUDE.md | no | none / none | none | 2026-11-09 (#2298) | not recomputed | yes (2/15, both one author) |
| starknet.py | yes | yes + CODEOWNERS | none / none | 2 GFI | 2026-10-05 (#1730) | 4 / 849.3 (two recent: 0.79h, 22.47h) | mostly yes |

No CLA file, CLA bot, or CLA check was found in any tree. No CONTRIBUTING.md in any of
these repos states an AI/LLM contribution rule. Software Mansion's own
`agentic-engineering` guide says external collaboration should behave as a human owner
and not spam reviewers with slop; disclosure is customary, not required.

Ranking by merge evidence for the validated picks: `starknet-jvm` (8 maintainer-merged
outside PRs in 100, median 75.7 h, most recent 2026-11-16) is the strongest lane;
`starknet.py` has 0 open PRs and fast recent merges but only 4 qualifying PRs in 100;
`cairols` has only 2 qualifying PRs in 100 and a 730 h median, so expect a long wait.
