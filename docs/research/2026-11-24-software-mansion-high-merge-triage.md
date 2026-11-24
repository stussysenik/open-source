# software-mansion — high-merge-probability issue triage (2026-11-24)

READ-ONLY triage with `gh` CLI / `gh api`, authed as `stussysenik` (`gh auth status`: `repo`, `read:org`, `workflow`). No clone, fork, push, PR, issue comment, or review reply. Sources: authenticated GitHub REST only; no web search. Protocol: `docs/oss-playbook.md` §2, `docs/process.md` § "Pre-contribution conventions gate", and prior org evidence `docs/research/2026-11-20-software-mansion-unoccupied.md` (reused, not edited).

## Verdict

Two candidates survive the collision, staleness and scope gates. **Pick: `software-mansion/react-native-enriched-markdown#1191`** — unclaimed, zero comments, reporter offers the PR, named upstream precedents, 12/82 community merges since 2026-09-25. **Runner-up: `software-mansion/react-native-reanimated#11486`** — stronger bug and a reporter with a merged PR in that repo (#10510, 2026-11-17), but the repo merges only 5/92 community PRs in the same window. The org-wide field is thin: 30+ recently updated issues were screened and almost all are claimed, PR-covered, maintainer-owned, design-gated, or stale.

## Repo activity

Window 2026-09-25 → 2026-11-24; counts from the 100 most recently updated closed PRs per repo (`gh api repos/software-mansion/<repo>/pulls?state=closed&per_page=100&sort=updated&direction=desc`, filter `merged_at >= "2026-09-25"`). "Non-bot" excludes logins matching `bot`. Push dates from `gh api "orgs/software-mansion/repos?per_page=100&type=public&sort=pushed&direction=desc"`.

| Repo | Pushed | Open issues | Merged in window | CONTRIBUTOR | Non-bot CONTRIBUTOR | Last non-bot community merge | Verdict |
|---|---|---|---|---|---|---|---|
| `react-native-enriched-markdown` | 2026-11-23 | 115 | 82 | 12 (15%) | 12 | 2026-11-19 #1126 `officialasishkumar` | **Primary target** |
| `react-native-audio-api` | 2026-11-23 | 35 | 73 | 24 (33%) | 16 | 2026-11-19 #1444 `abboskhon-dev` | Active, but all fresh issues claimed or device/maintainer-bound |
| `react-native-gesture-handler` | 2026-11-19 | 32 | 91 | 39 (43%) | 19 | 2026-11-16 #4692 `lassiecoder` | Active, but every 2026-11 issue is claimed/PR-covered or device-bound |
| `react-native-reanimated` | 2026-11-23 | 413 | 92 | 5 (5%) | 5 | 2026-11-19 #11428 `Kacper-Ksiazek` | One strong runner-up; low merge rate |

Enriched-markdown review latency is real but not fast: #1126 opened 11-02, approved 11-05 by `jnowakow`, merged 11-19; #1075 opened 10-23, approved 11-06 by `hryhoriiK97`, merged 11-07 (`gh api repos/software-mansion/react-native-enriched-markdown/pulls/{1126,1075}/reviews`). Reanimated's five community merges are all fork-sourced: #11428, #11370, #10455, #10731, #10510 — the last authored by `YevheniiKotyrlo`, the reporter of #11486 (`jq` on the cached closed-PR response).

## Ranked shortlist

### 1. `react-native-enriched-markdown#1191` — Android: build view manager configs on demand

- **State**: open, created 2026-11-15, updated 2026-11-16, **0 comments**, 0 labels, no linked PR (`gh api repos/software-mansion/react-native-enriched-markdown/issues/1191`; open-PR scan shows no `ViewManagerOnDemandReactPackage` PR).
- **Ask**: make `EnrichedMarkdownTextPackage` implement `ViewManagerOnDemandReactPackage` — `getViewManagerNames` for the four names, `createViewManager` for the requested one, keep `createViewManagers`. Reporter offers to send the PR and test in `apps/react-native-example`.
- **Why it merges**: three named precedents already ship this pattern (`MainReactPackage`, `react-native-gesture-handler`, `react-native-svg`); reporter supplies measurements (110 ms → 66 ms JS start with all packages on-demand, RN #59173; screens 15.8 → 9.8 ms); harmless on RN < 0.89. Narrow interface implementation, no new API surface or design decision.
- **Risk**: enhancement, not a bug — needs a maintainer nod on approach; effective only on RN 0.89+. Body itself asks "if this approach works for you", so a one-comment confirm is the natural first step.
- URL: https://github.com/software-mansion/react-native-enriched-markdown/issues/1191

### 2. `react-native-reanimated#11486` — Android codegen headers break when `layout.buildDirectory` is relocated

- **State**: open, created/updated 2026-11-22, **0 comments**, `Repro provided`, no linked PR (`gh api repos/software-mansion/react-native-reanimated/issues/11486`).
- **Failure**: `android/CMakeLists.txt` L34/L39 and `Common/NativeView/CMakeLists.txt` L4-L5 hardcode `build/generated/source/codegen/jni`; codegen follows `layout.buildDirectory` (ReactPlugin.kt L198), so a relocated build dir yields `fatal error: 'react/renderer/components/rnreanimated/Props.h' file not found`. `build.gradle.kts` L152 already derives the prefab dir from `layout.buildDirectory`; L212-L222 pass CMake no build dir. RN passes its own as `-DPROJECT_BUILD_DIR` (NdkConfiguratorUtils.kt L46-L47).
- **Why it merges**: complete diagnosis with exact lines, an automated gist repro (`https://gist.github.com/YevheniiKotyrlo/46eaea3a0962c592c52974a44b8e7cd1`), and a reporter whose PR #10510 merged 11-17 in this repo.
- **Risk**: only 5/92 community merges in the window; repro is Windows/Android-SDK-bound and takes 2m33s per run, so verification is heavier than the pick.
- URL: https://github.com/software-mansion/react-native-reanimated/issues/11486

## Pick and runner-up

**Pick — #1191.** Best ratio of merge probability to effort in this org: active repo (pushed 11-23), 12 community merges since 09-25 including one as recent as 11-19, an unclaimed issue with zero maintainer disagreement on disk, and a change shaped as a narrow interface implementation with three shipped precedents. First move is a short "approach?" comment referencing those precedents, then the PR the reporter already offered.

**Runner-up — #11486.** Stronger engineering case and a proven contributor, but a 5% community-merge repo and a build-environment-dependent repro. Take it if a native Android build is available; otherwise #1191 needs no emulator.

## Explicit rejects

Enriched-markdown:
- **#1216** (duplicate `EnrichedMarkdownTextSpec_ModuleProvider`) — **stale**. The named stub `packages/react-native-enriched-markdown/android/src/main/jni/EnrichedMarkdownTextSpec.cpp` was **removed** on 2026-10-22 in commit `52481e5` (`gh api repos/software-mansion/react-native-enriched-markdown/commits/52481e5 --jq '.files[] | select(.filename|contains("EnrichedMarkdownTextSpec.cpp")) | .status'` → `removed`), before v1.2.0 was tagged on 11-12 (`fc41835`). Absent from both tag and `main` trees; `main` no longer has `jni/CMakeLists.txt`. Build-timing-dependent and unreproducible on current source.
- #1208 → our open PR #1219; #1084 → PR #1097; #1081 → PR #1098; #1120 → PR #1154; #1127 maintainer `jnowakow`; #1036 maintainer/upstream md4c #436; #1110/#1147/#1072 maintainer-owned; #944 reporter patch, large; #1212 design/CATiledLayer-gated.
- #732 (web `markdownStyle` parity) — umbrella issue: 5 low/medium/high clusters including tree-sitter-wasm and canvas particles, 1 comment, created 08-31; not a small PR.
- #1217 (SwiftPM CI), #925, #1152, #1114 and other enhancements — design/roadmap decisions or CI scope, no owner signal.

Gesture-handler:
- #4711 → PR #4712; #4707 → PR #4708; #4700 → PR #4709; #4703 → our open PR #4705; #4656/#4670 claimed; #4710 claimed by `nihar777` with reporter go-ahead; #4706 Android-device-bound; #4701 physical-iPhone-bound; #4622 fixed upstream in `react/react-native#59322`.

Audio-api:
- #1491 → PR #1492; #1487 → PR #1489; #1358/#1388 → PR #1488; #1494 Samsung/no MRE; #1416 Samsung/maintainer-owned; #1438 needs `mdydek` decision; #1266 large leak fix; #1209 maintainer investigation; #1238 reporter-dependent; #1363 feature request with background-timer/wake-lock design open.

Reanimated:
- Only #11486 survived; the other fresh issues are either larger refactors, design/API requests, or carry no diagnosis.

Other repos: `react-native-screens` is insider-dominated; TypeGPU is owner-vetoed; `starknet.py`/`starknet-jvm` already have our merged PRs; maat/argent/voyager are off the RN-tooling thesis; dormant repos were dropped by push date.

## Evidence / gaps

- All claims above come from `gh api` reads on 2026-11-24; commands are listed below. No state was mutated.
- Search API returned HTTP 422 for cross-PR collision queries (`search/issues?q=...` and `gh search issues` both rejected the queries), so PR collisions were checked by scanning full open-PR lists per repo and by reading issue bodies/comments for "PR"/"working on it" claims — not by text search. A private or freshly opened duplicate could be missed.
- #1216's published npm tarball was not downloaded; the reject rests on the source tree at tag `v1.2.0` and on `main`, plus the 10-22 removal commit. If the tarball itself still ships the stub, the bug is a packaging bug — a different PR than the issue proposes.
- Neither candidate was reproduced locally (read-only mandate; no clone/build). #1191 needs no build to scope; #11486's 2m33s Windows/Android repro is the main verification cost.
- Merge counts use a 100-PR window sorted by update time; for these repos the window reaches back past 2026-09-25, but it is a sample, not the full history.
- Association `CONTRIBUTOR` includes same-repo insiders in general; for reanimated all five were verified fork-sourced, for enriched-markdown the recent #1126 is an external handle.

## Evidence commands

```bash
# identity and activity
gh auth status
gh api "orgs/software-mansion/repos?per_page=100&type=public&sort=pushed&direction=desc" \
  --jq '.[] | [.name, .pushed_at[0:10], (.open_issues_count|tostring)] | @tsv'

# merge counts (per repo)
for repo in enriched-markdown react-native-audio-api react-native-gesture-handler react-native-reanimated; do
  gh api "repos/software-mansion/$repo/pulls?state=closed&per_page=100&sort=updated&direction=desc" \
    --jq '[.[] | select(.merged_at != null and .merged_at >= "2026-09-25")] | length'
done

# candidates and collisions
gh api repos/software-mansion/react-native-enriched-markdown/issues/1191
gh api repos/software-mansion/react-native-enriched-markdown/issues/732
gh api repos/software-mansion/react-native-enriched-markdown/issues/1216
gh api repos/software-mansion/react-native-enriched-markdown/pulls?state=open\&per_page=100
gh api repos/software-mansion/react-native-reanimated/issues/11486
gh api repos/software-mansion/react-native-audio-api/issues/1363

# #1216 staleness
gh api "repos/software-mansion/react-native-enriched-markdown/commits?path=packages/react-native-enriched-markdown/android/src/main/jni/EnrichedMarkdownTextSpec.cpp&per_page=10"
gh api repos/software-mansion/react-native-enriched-markdown/commits/52481e5 \
  --jq '.files[] | select(.filename|contains("EnrichedMarkdownTextSpec.cpp")) | .status'
gh api "repos/software-mansion/react-native-enriched-markdown/git/trees/fc41835?recursive=1"
gh api "repos/software-mansion/react-native-enriched-markdown/git/trees/main?recursive=1"

# review latency
gh api repos/software-mansion/react-native-enriched-markdown/pulls/1126/reviews
gh api repos/software-mansion/react-native-enriched-markdown/pulls/1075/reviews
```
