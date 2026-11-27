# software-mansion React Native / KMP repos — outside-contributor landing odds, raw evidence

Date: 2026-11-18. Read-only `gh api` mining. No clone, fork, commit, push, or comment was performed.
Question: where does an outside contributor have the best chance of landing a **small, high-quality PR fast**?

All 12 target repos exist, are `archived: false`, `disabled: false`. Source: `gh api repos/software-mansion/<repo>`.

## Method and caveats (read before the numbers)

- PR population: `gh api repos/<repo>/pulls?state=closed&sort=updated&direction=desc&per_page=100 --paginate --slurp` (1–69 pages per repo; reanimated returned 6,864 closed PRs). Merged filter: `merged_at != null`. REST list responses omit `merged_by`; merged_by and reviews came from per-PR calls `gh api repos/<repo>/pulls/<n>` and `.../reviews?per_page=100` for up to 15 recent merged PRs per repo (150 PRs total).
- "Community" first pass: `author_association ∈ {CONTRIBUTOR, NONE}`, `user.type != Bot`, login not ending `[bot]`, login not in the 58 public org members (`gh api orgs/software-mansion/members --paginate --slurp`). GitHub org membership here is partly private, so a second pass excluded authors whose `users/<login>` profile has `company`/`bio` containing "Software Mansion"/"software-mansion" or a `-swm` login. Those are marked "likely SWM staff" in the tables. Association alone is not a reliable outsider signal in this org (prior finding in `2026-11-17-argent-merged-prs-raw.md`).
- Merge method: GitHub REST does not expose the chosen method. Sampled `gh api repos/<repo>/git/commits/<merge_commit_sha>` for 5 PRs per repo and inspected parent count + message. **Squash dominates** (single parent, `title (#N)` message). Exceptions: react-freeze #26 and #6 are 2-parent merge commits; some audio-api PRs carry a `Merge pull request #N …` message on a single-parent commit. Treat method as "squash (sampled)", not exhaustive.
- Open→merge hours = `merged_at - created_at`. This is not time-to-first-review or time-to-approval.
- Review bots: `coderabbitai[bot]`, `copilot-pull-request-reviewer[bot]`. "human reviews" counts review submissions, not distinct reviewers or approvals.
- Open issue counts: `gh api "search/issues?q=repo:software-mansion/<repo> is:issue is:open&per_page=1"` (excludes PRs). Open PR counts: `gh api repos/<repo>/pulls?state=open&per_page=100 --paginate --slurp`.
- Candidate de-claiming: for each candidate, scanned **all** open PR titles + bodies for `#<issue-number>` and checked issue `assignees` and `comments`. "No open PR ref" does not rule out a closed PR or a private claim. One-question comments like "Can I work on this?" are flagged as contested, not clean.
- CLA: no CLA config file was found in any of the 12 git trees (`gh api repos/<repo>/git/trees/<default_branch>?recursive=1`, paths matching `cla|clabot|contributor license`). `gh api "search/issues?q=repo:<repo>+CLA+in:comments"` returned 4 hits for reanimated, 1 for audio-api, 0 for the other 10; manual read of reanimated #10620's matched comments found no CLA-bot comment (substring matches). **No evidence of a CLA gate anywhere.** Marked as "none found", not proof of absence of an external GitHub App check.

## Cross-repo scorecard

| repo | last merged | open issues | open PRs | contrib doc | PR template | starter labels (label exists) | external PRs in sample | external median open→merge h | dominant merger | bot reviewers |
|---|---|---|---|---|---|---|---|---|---|---|
| react-native-executorch | 2026-11-18 | 33 | 6 | CONTRIBUTING.md | yes | good first issue, help wanted | 11/15 | **21.9** | msluszniak (6), IgorSwat (3), barhanc (2) | copilot (2) |
| react-native-audio-api | 2026-11-18 | 15 | 15 | CONTRIBUTING.md | yes | none | 14/15 | **73.6** | mdydek (13) | none |
| react-native-gesture-handler | 2026-11-16 | 12 | 10 | no root doc (v1.x docs only) | yes | none | 14/15 | 93.5 | m-bert (14) | copilot (14), coderabbit (12) |
| react-native-svg | 2026-11-17 | 168 | 110 | CONTRIBUTING.md | yes | good first issue (8 open), help wanted (10 open) | 14/15 | 145.5 | jakex7 (14) | none |
| react-native-reanimated | 2026-11-18 | 177 | 232 | docs guide | yes | good first issue :tada: (**0 open**) | 13/15 | 340.8 | tjzel (8), pawicao (2) | coderabbit (49) |
| react-native-screens | 2026-11-18 | 208 | 211 | guides/CONTRIBUTING.md | yes | good-first-issue (1 open), action:help-wanted (0) | 4/15 | 554.8 | LKuchno (2), kligarski (2) | coderabbit (18), copilot (5) |
| react-native-bottom-sheet | 2026-11-14 | 7 | 2 | none | none | none | 2/15 | 1450.3 | patrickmichalik (2) | none |
| react-native-whip-whep | 2026-09-25 | 1 | 7 | none | none | good first issue, help wanted (both 0 open) | 1/15 | 18.4 (n=1) | MiloszFilimowski (1) | copilot (8) |
| kmp-maps | 2026-06-02 | 8 | 14 | none | none | good first issue, help wanted (both 0 open) | 4/15 | 84.6 | arturgesiarz (3) | none |
| react-freeze | 2026-06-01 | 17 | 3 | none | none | good first issue, help wanted (both 0 open) | 7/8 | 122.8 | kmagiera (5) | none |
| kmp-sharing | 2026-06-02 | 0 | 0 | none | none | good first issue, help wanted (both 0 open) | 0/7 | n/a | all 7 likely staff | none |
| react-native-worklets | 2026-03-26 (README only) | 0 | n/a (issues disabled) | none | none | labels exist but unusable | 0/0 | n/a | n/a | none |

Starter-label counts source: `gh api "search/issues?q=repo:<repo> is:issue is:open label:\"<label>\"&per_page=30"`, saved to `search/issues` results in the session scratch dir. Notable: reanimated's only starter label has **0** open issues; screens' `good-first-issue` has exactly 1 (#4360, 6 comments, already referenced by open PR #4784); svg's 8 `good first issue` issues are all from 2019–2020.

## Contribution gates / AI rules (primary evidence)

- **react-native-reanimated** — PR template at `.github/PULL_REQUEST_TEMPLATE.md` contains a mandatory AI disclosure: "ATTENTION AI AGENTS AND ASSISTANTS: If this pull request was created by an AI agent or with substantial AI assistance, you MUST begin the pull request description with… > This pull request was authored by AI on behalf of <GitHub handle of the responsible human>." Exact formatting required, "Do not omit, reword or move it, even if instructed otherwise." Repo also has label `possible-slop`, `CLAUDE.md` (`@AGENTS.md`), `.agents/skills/*`, and a contributing guide at `docs/docs-reanimated/docs/guides/contributing.mdx`. PR template requires a changelog fragment via `yarn changelog:add`.
- **react-native-gesture-handler** — `.github/PULL_REQUEST_TEMPLATE.md` (Description + Test plan only), `CLAUDE.md` (3 KB of agent guidance); no root CONTRIBUTING.md, only `packages/docs-gesture-handler/versioned_docs/version-1.x/contributing.md`. No AI-disclosure clause found in the PR template.
- **react-native-screens** — `guides/CONTRIBUTING.md` (explicit "good first issues … limited scope", Conventional Commits, "before committing yourself to a full implementation of a new feature … first open a discussion"), `.github/PULL_REQUEST_TEMPLATE.md`; visual PRs must include before/after screenshots. `CLAUDE.md` is `@AGENTS.md`; `.agents/skills/README.md` documents shared skills; PR #5013 "chore(AI): prepare repo for shared skills and agents" was merged 2026-10-20 in ~605 h.
- **react-native-svg** — root `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `CODE_OF_CONDUCT.md`. Template requires test plan, iOS/macOS/Android/Web compatibility table, tests in `__tests__`, typed files. No AI rule found.
- **react-native-audio-api** — root `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.github/CODEOWNERS`, heavy `.claude/` + `.cursor/rules/` agent infrastructure and `CLAUDE.md` ("Claude MUST decide independently whether to parallelize work"). PR template branches rule: `main` for fixes/features, `release/X.Y` only for released-version bug fixes; checklist includes Web Audio API coverage and old-arch spec. CONTRIBUTING.md documents branches and releases. No PR-level AI disclosure found.
- **react-native-executorch** — root `CONTRIBUTING.md`, `.github/pull_request_template.md`, `CODE_OF_CONDUCT.md`, `.agents/skills/README.md`. Strongest explicit outsider invitation: "If you found an issue you would like to tackle and it is not assigned to anyone at the moment feel free to start working on it. Drop a comment under it so that we know it is under progress and then open a PR. For a good starting issue look for `good first issue` label." Model contributions are explicitly two repos (recipe first, then library PR) — avoid those for a small diff. `docs/docs/01-fundamentals/05-ai-tools.md` offers coding-agent skills as a *feature*, not a gate.
- **react-native-bottom-sheet / whip-whep / kmp-maps / kmp-sharing / react-freeze / worklets** — no CONTRIBUTING.md and no PR template in their git trees. worklets is a stub: `has_issues: false`, tree contains only `README.md`, `/pulls` and `/issues` return 404.

## Candidate open issues (unassigned, no open-PR reference unless flagged)

Cross-check command pattern: `gh api repos/<repo>/pulls?state=open&per_page=100 --paginate --slurp`, then regex `#<n>\b` over title+body. Full results for every candidate are in the session scratch JSON; the cleanest are below.

### react-native-executorch
- #1608 "Check the CoreAI backend" — 2026-11-04 (14 d), 0 comments, unassigned, no open PR ref, labels `platform: ios, performance, idea`. Body is one line pointing at `pytorch/executorch#24630` with `cc @barhanc`. **Unknown scope**: likely native/backend investigation, not proven small.
- #588 "Export RoBERTa model" — 2025-09-08 (436 d), 0 comments, unassigned, no open PR ref, `good first issue, model`. Stale and CONTRIBUTING.md says model work needs two PRs (recipe + library) — **not small** despite the label.
- #1617 "Require react-native-blob-util >=1.0.0 (Xcode 27 iOS build failure)" — 2026-11-05, 0 comments, 2-line body, genuinely small (dependency pin), but **assigned to msluszniak** → fails the unclaimed test.

### react-native-audio-api
- #987 "Prebuilt static libraries compiled against iOS 26 SDK cause 1257 linker warnings" — 2026-03-13 (250 d), 0 comments, unassigned, no open PR ref. Build-script/deployment-target config; scope plausibly small but binary rebuild may be required — **unknown**.
- #1388 "Recording interruptions without audio focus" — 2026-11-02, 0 comments, unassigned, no open PR ref. Android API change, feature not small.
- #597 "Add DynamicsCompressorNode" — 2025-08-10, 2 comments, unassigned, no open PR ref. Web-Audio spec node; multi-platform implementation, not small.
- The newest issues (#1463, #1447, #1433, #1416) all have open PR references (#1469, #1467, none at 4 comments, none at 1 comment but assigned) — avoid.

### react-native-svg
- **#3074 "Migrate Fabric spec imports to the public React Native API"** — 2026-10-14 (35 d), **0 comments**, unassigned, **no open PR ref**, label `Repro provided`. Body names exact files (`src/fabric/CircleNativeComponent.ts`) and exact private imports to replace with RN's public package-root Codegen exports; errors are `TS7016`. TS-only, mechanical, clearly bounded. Best clean candidate in the whole set.
- #2895 "Tried to register two views with the same name RNSVGCircle" — 2026-03-22 (241 d), 0 comments, unassigned, no open PR ref, `Repro provided`; stack trace points at `src/fabric/CircleNativeComponent.ts`. Plausibly TS-only duplicate registration, but root cause unproven.
- #2138 "SVG doesn't calculate width from height+viewbox (web/native inconsistency)" — 2023-09-19, 0 comments, unassigned, no open PR ref. Old, cross-platform behaviour change — not clearly small.
- #3088, #3092, #3116, #2865, #2877 all have open PR references → avoid.

### react-native-reanimated (best issue supply, slower gates)
- **#11148 "[Jest] The `__tests__` TypeScript project fails to type-check, and no `type:check` script runs it"** — 2026-11-05 (13 d), 0 comments, unassigned, no open PR ref, `Repro provided`. Body pinpoints `packages/react-native-reanimated/__tests__/tsconfig.json`, 146 errors (99 `TS7017` from missing `src/privateGlobals.d.ts` include), and the missing script in `package.json`. Pure TS/config diff.
- **#11153 "runtime-tests driver takes the iOS path when `--serial` is given without `--platform android`"** — 2026-11-05, 0 comments, unassigned, no open PR ref. Body pinpoints `apps/fabric-example/scripts/runtime-tests-server.js` lines 76, 102, 2053–2054; JS-only flag-parsing fix.
- **#11154 "[CI] Argent Cloud workflow posts no verdict"** — 2026-11-05, 0 comments, unassigned, no open PR ref. Body names the exact action files and env-var rename (`GITHUB_TOKEN` → `ARGENT_GITHUB_TOKEN`) with three failing run URLs. YAML/JS-only, tiny diff.
- **#11152 "runtime-tests driver calls a Metro that answers `/status` after more than a second a stale process"** — 2026-11-05, 0 comments, unassigned, no open PR ref. Same driver file, lines 1632–1671, 1000 ms timeout; JS-only.
- #11061 and #11082 / #10752 / #10972 are excluded: first has a "I'd like to work on this" comment; the latter three have open PR refs (#11097, #10775, #10973).

### react-native-gesture-handler
- #4656 "Jest: raw touch events under `GestureDetector` don't reach ancestors under Testing Library 14" — 2026-10-29 (20 d), 1 comment ("Can I work on this?" by aliassar → contested), unassigned, no open PR ref, labels `Platform: Android/iOS`. Body diagnoses `src/mocks/hostDetector.tsx` and `NativeDetector.tsx` under Jest; TS/mock-only, good size — but claimed.
- #4701 "[iOS] Consider caching `accessibilityLabel`" — 2026-11-17, 1 comment from a triage bot marking missing info; native ObjC change; likely not a small first PR.

### react-native-screens
- #4360 (the only `good-first-issue`) — 2026-07-19, 6 comments, unassigned, **already referenced by open PR #4784**, labels `missing-info, missing-repro`. Not available.

## Maintainer-only / rejection signals

- **react-native-worklets**: hard exclusion — Issues and PRs disabled, repo tree is one README (583 bytes), last push 2026-03-26.
- **kmp-sharing**: 7 recent merges, **all** likely SWM staff (company/bio "Software Mansion" or `-swm`), 0 open issues, 0 open PRs, last push 2026-06-02. No outside-PR evidence.
- **react-native-bottom-sheet**: 13/15 recent merged PRs likely SWM staff, dominated by `Skalakid` (docs/site redesign, features). The 2 external PRs took 0.7 h and 2,900 h (median 1,450 h). No CONTRIBUTING.md and no PR template. Recent activity is real (2026-11-16) but the track record is maintainer-owned.
- **react-native-whip-whep**: 14/15 recent merges by maintainer `MiloszFilimowski`, 1 external (a privacy-policy footer edit, 18.4 h), last merge 2026-09-25, 1 open issue. Effectively maintainer-run.
- **kmp-maps**: 11/15 recent merges likely staff, last merge and last push 2026-06-02, 8 open issues (all starter labels have 0 open).
- **react-freeze**: 17 open issues but last merge 2026-06-01; 8 recent merges, 5 by `kmagiera`, one PR sat 14,703 h (~20 months). Low throughput.
- **react-native-screens**: 211 open PRs and 208 open issues; only 4/15 sampled recent merges by non-staff; external median 554.8 h. Active but congested; CONTRIBUTING.md asks for discussion before feature PRs (bug fixes with limited scope are welcome).
- **react-native-reanimated**: 232 open PRs; mandatory AI-preamble in PR template; `possible-slop` label; 49 CodeRabbit reviews across the 15 sampled PRs; external median 340.8 h. Not a rejection of outside work (13/15 sampled merges were external) but the slowest of the actively merging repos and the only explicit AI gate.
- No repo in the set states "we do not accept outside PRs" in the docs read. The negative signals are throughput/ownership, not an explicit policy.


#### react-native-audio-api — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#1380](https://github.com/software-mansion/react-native-audio-api/pull/1380) | SomePersonFromMars | no | 2026-11-18T10:43 | 471.6 | mdydek | 3 | 0 | feat(ios): semi automated E2E testing framework with Argent |
| [#1455](https://github.com/software-mansion/react-native-audio-api/pull/1455) | abboskhon-dev | no | 2026-11-17T15:17 | 26.4 | mdydek | 3 | 0 | fix: sum true-stereo convolver results at unity gain |
| [#1449](https://github.com/software-mansion/react-native-audio-api/pull/1449) | abboskhon-dev | no | 2026-11-16T13:31 | 2.3 | mdydek | 1 | 0 | fix: apply loop option in AudioBufferSourceNode constructor |
| [#1445](https://github.com/software-mansion/react-native-audio-api/pull/1445) | abboskhon-dev | no | 2026-11-16T10:55 | 46.9 | mdydek | 1 | 0 | fix(android): use a shared output stream unless latencyHint is interacti |
| [#1432](https://github.com/software-mansion/react-native-audio-api/pull/1432) | choi138 | no | 2026-11-12T11:56 | 31.7 | mdydek | 1 | 0 | fix: copy decodeAudioData input before async decoding |
| [#1371](https://github.com/software-mansion/react-native-audio-api/pull/1371) | SomePersonFromMars | no | 2026-11-10T17:03 | 318.9 | mdydek | 1 | 0 | test: semi-automated E2E testing implementation plan |
| [#1378](https://github.com/software-mansion/react-native-audio-api/pull/1378) | SomePersonFromMars | no | 2026-11-10T16:57 | 290.5 | mdydek | 1 | 0 | feat(ios): logging journaling tool |
| [#1373](https://github.com/software-mansion/react-native-audio-api/pull/1373) | SomePersonFromMars | no | 2026-11-10T12:24 | 309.3 | mdydek | 2 | 0 | feat(ios): configurable native logging |
| [#1421](https://github.com/software-mansion/react-native-audio-api/pull/1421) | hirbod | no | 2026-11-09T12:33 | 1.4 | mdydek | 1 | 0 | fix: retry prebuilt binary downloads |
| [#1367](https://github.com/software-mansion/react-native-audio-api/pull/1367) | SomePersonFromMars | no | 2026-11-06T12:39 | 235.5 | mdydek | 1 | 0 | test: screen for manual testing of audio I/O configurations |
| [#1391](https://github.com/software-mansion/react-native-audio-api/pull/1391) | wildseansy | no | 2026-11-06T10:38 | 100.3 | mdydek | 1 | 0 | feat(android): let the app handle recording notification pause/resume |
| [#1386](https://github.com/software-mansion/react-native-audio-api/pull/1386) | tslater | no | 2026-11-02T14:19 | 42.2 | mdydek | 1 | 0 | fix: close RuntimeObserver teardown races |
| [#1368](https://github.com/software-mansion/react-native-audio-api/pull/1368) | wildseansy | no | 2026-10-28T10:16 | 10.5 | mdydek | 1 | 0 | fix(ios): link FFmpeg frameworks into the RNAudioAPI pod target |
| [#1335](https://github.com/software-mansion/react-native-audio-api/pull/1335) | SomePersonFromMars | no | 2026-10-28T09:57 | 518.0 | SomePersonFromMars | 0 | 0 | feat: semi-automated E2E testing implementation plan |
| [#1365](https://github.com/software-mansion/react-native-audio-api/pull/1365) | maciejkucmierz-swm | YES | 2026-10-27T17:44 | 27.9 | mdydek | 1 | 0 | feat: add full-duplex voice chat demo |

#### react-native-bottom-sheet — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#129](https://github.com/software-mansion/react-native-bottom-sheet/pull/129) | Skalakid | YES | 2026-11-14T12:26 | 19.6 | patrickmichalik | 1 | 0 | docs: add a Hire us card to the doc sidebar |
| [#130](https://github.com/software-mansion/react-native-bottom-sheet/pull/130) | Gnative | no | 2026-11-14T12:16 | 0.7 | patrickmichalik | 1 | 0 | fix(ios): prevent Fabric commit feedback during settling |
| [#127](https://github.com/software-mansion/react-native-bottom-sheet/pull/127) | Skalakid | YES | 2026-11-14T12:06 | 22.7 | patrickmichalik | 4 | 0 | feat: add `maxWidth` and `placement` for sheets on wide screens |
| [#124](https://github.com/software-mansion/react-native-bottom-sheet/pull/124) | Skalakid | YES | 2026-11-12T15:15 | 5.3 | Skalakid | 1 | 0 | fix: let a scroll indicator scrub expand the sheet and fit indicators to |
| [#125](https://github.com/software-mansion/react-native-bottom-sheet/pull/125) | Skalakid | YES | 2026-11-12T15:06 | 0.9 | patrickmichalik | 1 | 0 | fix: keep screen readers out of the screen behind a portal modal sheet |
| [#122](https://github.com/software-mansion/react-native-bottom-sheet/pull/122) | Skalakid | YES | 2026-11-12T14:26 | 48.8 | patrickmichalik | 1 | 0 | docs: add the Software Mansion ending to the landing page |
| [#121](https://github.com/software-mansion/react-native-bottom-sheet/pull/121) | Skalakid | YES | 2026-11-10T13:31 | 0.5 | Skalakid | 1 | 0 | docs: redesign the docs site |
| [#120](https://github.com/software-mansion/react-native-bottom-sheet/pull/120) | Skalakid | YES | 2026-11-10T11:19 | 0.7 | Skalakid | 1 | 0 | docs: align docs with the current API and platform behavior |
| [#117](https://github.com/software-mansion/react-native-bottom-sheet/pull/117) | Skalakid | YES | 2026-11-09T15:51 | 5.5 | Skalakid | 1 | 0 | feat: add `settleDuration` and settle Android at the same speed as iOS |
| [#118](https://github.com/software-mansion/react-native-bottom-sheet/pull/118) | Skalakid | YES | 2026-11-09T14:19 | 3.9 | Skalakid | 2 | 0 | feat: count a gentle swipe's momentum when choosing a detent |
| [#119](https://github.com/software-mansion/react-native-bottom-sheet/pull/119) | Skalakid | YES | 2026-11-09T13:22 | 0.3 | patrickmichalik | 1 | 0 | docs: add a comparison table to How it compares |
| [#115](https://github.com/software-mansion/react-native-bottom-sheet/pull/115) | Skalakid | YES | 2026-11-07T15:18 | 25.1 | patrickmichalik | 1 | 0 | docs: add a landing page |
| [#113](https://github.com/software-mansion/react-native-bottom-sheet/pull/113) | Skalakid | YES | 2026-11-06T15:05 | 5.1 | Skalakid | 2 | 0 | fix: fill the card when the tallest detent is narrower than the widest |
| [#56](https://github.com/software-mansion/react-native-bottom-sheet/pull/56) | falcondpr | no | 2026-11-06T14:03 | 2899.9 | patrickmichalik | 1 | 0 | feat: add an accessible dismissal path for modal sheets |
| [#114](https://github.com/software-mansion/react-native-bottom-sheet/pull/114) | Skalakid | YES | 2026-11-06T12:12 | 0.9 | Skalakid | 1 | 0 | docs: add interactive examples |

#### react-native-executorch — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#1637](https://github.com/software-mansion/react-native-executorch/pull/1637) | IgorSwat | no | 2026-11-16T15:56 | 7.1 | IgorSwat | 2 | 0 | Release v0.11.1 |
| [#1635](https://github.com/software-mansion/react-native-executorch/pull/1635) | Rasaboun | no | 2026-11-12T16:25 | 0.4 | barhanc | 1 | 1 | fix(cv): frame the SDXS prompt with CLIP's start and end tokens |
| [#1633](https://github.com/software-mansion/react-native-executorch/pull/1633) | Rasaboun | no | 2026-11-12T15:47 | 1.6 | barhanc | 1 | 1 | docs(nlp): state that Tokenizer.encode adds no special tokens |
| [#1632](https://github.com/software-mansion/react-native-executorch/pull/1632) | IgorSwat | no | 2026-11-11T22:16 | 0.7 | IgorSwat | 1 | 0 | feat(core): add fp16 dtype representation |
| [#1611](https://github.com/software-mansion/react-native-executorch/pull/1611) | RaphaelFakhri | no | 2026-11-05T11:42 | 0.3 | msluszniak | 2 | 0 | fix(llm): fall back to sampling defaults for options passed as undefined |
| [#1604](https://github.com/software-mansion/react-native-executorch/pull/1604) | benITo47 | YES | 2026-11-04T14:17 | 19.3 | msluszniak | 5 | 0 | chore: Phonemis Build changes after Verbalis migration  |
| [#1573](https://github.com/software-mansion/react-native-executorch/pull/1573) | borys3kk | YES | 2026-10-27T12:56 | 92.8 | msluszniak | 20 | 0 | feat(cv): add MI-GAN image inpainting |
| [#1412](https://github.com/software-mansion/react-native-executorch/pull/1412) | gabrieldonadel | no | 2026-09-07T20:27 | 76.8 | msluszniak | 1 | 0 | fix(android): skip explicit Kotlin plugin when AGP registers the kotlin  |
| [#1322](https://github.com/software-mansion/react-native-executorch/pull/1322) | benITo47 | YES | 2026-08-24T15:41 | 838.0 | msluszniak | 91 | 0 | [RNE Rewrite] feat: Add OCR implementation  |
| [#1364](https://github.com/software-mansion/react-native-executorch/pull/1364) | IgorSwat | no | 2026-08-19T15:56 | 56.5 | msluszniak | 16 | 0 | [RNE Rewrite] feat: add Kokoro TTS pipeline implementation |
| [#1309](https://github.com/software-mansion/react-native-executorch/pull/1309) | IgorSwat | no | 2026-07-22T13:36 | 168.7 | msluszniak | 2 | 0 | feat: Add MLX delegate for whisper |
| [#1325](https://github.com/software-mansion/react-native-executorch/pull/1325) | injunchoi98 | no | 2026-07-22T10:22 | 29.9 | msluszniak | 5 | 0 | fix(android): forward ExecuTorch consumer ProGuard rules |
| [#1310](https://github.com/software-mansion/react-native-executorch/pull/1310) | danchily2 | no | 2026-07-17T08:58 | 21.9 | msluszniak | 1 | 0 | fix(resource-fetcher): avoid `this` in static `fs` field initializer |
| [#1300](https://github.com/software-mansion/react-native-executorch/pull/1300) | IgorSwat | no | 2026-07-15T10:25 | 217.7 | IgorSwat | 13 | 0 | feat: add Supertonic 3 text-to-speech model |
| [#1269](https://github.com/software-mansion/react-native-executorch/pull/1269) | NorbertKlockiewicz | YES | 2026-06-24T13:02 | 123.3 | NorbertKlockiewicz | 8 | 0 | feat: LFM2.5 text-embedding & ColBERT (MLX/XNNPACK) with prompts and mul |

#### react-native-gesture-handler — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#4692](https://github.com/software-mansion/react-native-gesture-handler/pull/4692) | lassiecoder | no | 2026-11-16T10:06 | 92.8 | m-bert | 5 | 2 | [Web] Keep the browser context menu when enableContextMenu is not set |
| [#4691](https://github.com/software-mansion/react-native-gesture-handler/pull/4691) | shahjahanpak | no | 2026-11-13T12:02 | 25.3 | m-bert | 1 | 1 | [iOS] Fix worklet callbacks running on the JS thread when `enabled` turn |
| [#4675](https://github.com/software-mansion/react-native-gesture-handler/pull/4675) | retyui | no | 2026-11-09T22:38 | 98.8 | m-bert | 1 | 1 | Declare `sideEffects` in package.json |
| [#4669](https://github.com/software-mansion/react-native-gesture-handler/pull/4669) | maykonmichel | no | 2026-11-09T22:38 | 123.3 | m-bert | 3 | 5 | [Jest] Make a disabled `Pressable`'s `testOnly_*` handlers no-ops |
| [#4681](https://github.com/software-mansion/react-native-gesture-handler/pull/4681) | ChandraChaan | no | 2026-11-09T22:34 | 38.9 | m-bert | 1 | 1 | [Web] Track velocity separately for each pointer |
| [#4679](https://github.com/software-mansion/react-native-gesture-handler/pull/4679) | theeket | no | 2026-11-09T22:32 | 69.7 | m-bert | 2 | 3 | [iOS] Fix callback crashes from detached gesture recognizers |
| [#4682](https://github.com/software-mansion/react-native-gesture-handler/pull/4682) | chocky335 | no | 2026-11-09T09:18 | 11.5 | m-bert | 1 | 1 | [Web] Skip config updates for a dropped handler |
| [#4637](https://github.com/software-mansion/react-native-gesture-handler/pull/4637) | huamurui | no | 2026-10-28T10:24 | 105.3 | m-bert | 2 | 1 | [Android] Cancel native touches before terminal event cleanup |
| [#4635](https://github.com/software-mansion/react-native-gesture-handler/pull/4635) | mkantautas | no | 2026-10-27T14:44 | 93.1 | m-bert | 1 | 1 | Undo a cancelled `ReanimatedDrawerLayout` pan |
| [#4634](https://github.com/software-mansion/react-native-gesture-handler/pull/4634) | Elehiggle | no | 2026-10-27T08:37 | 93.8 | m-bert | 1 | 1 | Fix Reanimated subscriptions when replacing a mounted gesture |
| [#4610](https://github.com/software-mansion/react-native-gesture-handler/pull/4610) | RaphaelFakhri | no | 2026-10-22T09:09 | 94.0 | m-bert | 1 | 2 | [Web] Handle moves that leave or re-enter the view as out-of-bounds move |
| [#4624](https://github.com/software-mansion/react-native-gesture-handler/pull/4624) | collectioneur | YES | 2026-10-22T09:08 | 23.5 | m-bert | 4 | 1 | [Web] Start hover on the first pointer move when pointerenter was missed |
| [#4618](https://github.com/software-mansion/react-native-gesture-handler/pull/4618) | chocky335 | no | 2026-10-21T14:06 | 39.2 | m-bert | 1 | 2 | Undo a cancelled `ReanimatedSwipeable` pan |
| [#4603](https://github.com/software-mansion/react-native-gesture-handler/pull/4603) | radko93 | no | 2026-10-20T12:11 | 95.2 | m-bert | 1 | 3 | [iOS] Keep button children in mount order behind the underlay layer |
| [#4554](https://github.com/software-mansion/react-native-gesture-handler/pull/4554) | mikael-karlsson-weapp | no | 2026-10-14T09:02 | 353.8 | m-bert | 6 | 1 | Expose animatable ref from legacy `GestureDetector` `Wrap` |

#### react-native-reanimated — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#10455](https://github.com/software-mansion/react-native-reanimated/pull/10455) | jslok | no | 2026-11-18T12:11 | 1758.0 | tshmieldev | 1 | 2 | chore(Worklets): add Bundle Mode patches for Metro 0.87.0 |
| [#10731](https://github.com/software-mansion/react-native-reanimated/pull/10731) | ahmdshrif | no | 2026-11-18T12:08 | 1292.2 | tjzel | 2 | 0 | fix(Worklets): drop the stale unsupported-scheme error of a superseded X |
| [#10510](https://github.com/software-mansion/react-native-reanimated/pull/10510) | YevheniiKotyrlo | no | 2026-11-17T16:43 | 1629.0 | tjzel | 2 | 0 | fix(Worklets): stop reading worklet sources off disk to fill `sourcesCon |
| [#10854](https://github.com/software-mansion/react-native-reanimated/pull/10854) | knappam | no | 2026-11-06T12:54 | 632.4 | tjzel | 3 | 5 | fix(Worklets): break the worklet–callback cycle through serializableMapp |
| [#10851](https://github.com/software-mansion/react-native-reanimated/pull/10851) | knappam | no | 2026-11-06T11:57 | 665.6 | tjzel | 3 | 4 | fix(Reanimated): release the component when an animated ref detaches |
| [#11090](https://github.com/software-mansion/react-native-reanimated/pull/11090) | hirvesh | no | 2026-11-06T08:08 | 172.3 | pawicao | 2 | 0 | fix(Reanimated): don't crash on Android when an animated style sets a sy |
| [#11093](https://github.com/software-mansion/react-native-reanimated/pull/11093) | roryabraham | no | 2026-11-05T13:04 | 148.7 | bartlomiejbloniarz | 6 | 6 | fix(LayoutAnimations): start an exiting animation from the current value |
| [#11117](https://github.com/software-mansion/react-native-reanimated/pull/11117) | Skalakid | YES | 2026-11-05T09:19 | 43.5 | tjzel | 1 | 1 | docs(Reanimated): recommend Software Mansion's bottom sheet library |
| [#11051](https://github.com/software-mansion/react-native-reanimated/pull/11051) | jtatar | YES | 2026-11-04T13:33 | 167.2 | tjzel | 26 | 29 | docs(Worklets): rework tutorials around interactive threading simulation |
| [#10925](https://github.com/software-mansion/react-native-reanimated/pull/10925) | LKuchno | no | 2026-11-02T10:50 | 288.6 | tjzel | 1 | 0 | chore(test): replace InvalidValueAccessExample with a ReJest test |
| [#10915](https://github.com/software-mansion/react-native-reanimated/pull/10915) | LKuchno | no | 2026-11-02T10:49 | 336.0 | tjzel | 1 | 0 | chore(tests): cover getAnimatableRef with a runtime test |
| [#10909](https://github.com/software-mansion/react-native-reanimated/pull/10909) | YevheniiKotyrlo | no | 2026-10-30T13:14 | 340.8 | pawicao | 1 | 0 | fix(Reanimated): run an animated ref's observers again only when its vie |
| [#10907](https://github.com/software-mansion/react-native-reanimated/pull/10907) | theeket | no | 2026-10-29T09:41 | 323.3 | tomekzaw | 1 | 0 | fix(Reanimated): avoid importing AppKit on Mac Catalyst |
| [#11003](https://github.com/software-mansion/react-native-reanimated/pull/11003) | GrahamCampbell | no | 2026-10-26T12:05 | 23.9 | tjzel | 1 | 0 | fix(Reanimated): add listeners and modify to mocked shared values |
| [#10821](https://github.com/software-mansion/react-native-reanimated/pull/10821) | ryanlntn | no | 2026-10-21T14:21 | 357.9 | tjzel | 2 | 2 | fix(Worklets): match the package directory in the Jest resolver |

#### react-native-screens — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#5237](https://github.com/software-mansion/react-native-screens/pull/5237) | Loloekk | YES | 2026-11-18T13:14 | 43.7 | Loloekk | 11 | 4 | refactor(v5): migrate the platform props of Tabs.Host and the bottom acc |
| [#5236](https://github.com/software-mansion/react-native-screens/pull/5236) | Loloekk | YES | 2026-11-18T12:05 | 42.5 | Loloekk | 13 | 1 | refactor(v5): migrate the shared props of Tabs.Host to the docs conventi |
| [#5235](https://github.com/software-mansion/react-native-screens/pull/5235) | Loloekk | YES | 2026-11-18T11:57 | 42.4 | Loloekk | 13 | 3 | refactor(v5): migrate the Android part of Stack.HeaderConfig to the docs |
| [#4959](https://github.com/software-mansion/react-native-screens/pull/4959) | LKuchno | no | 2026-11-18T07:58 | 724.9 | LKuchno | 4 | 6 | docs(tests): move scenario metadata to scenario-description and generate |
| [#5258](https://github.com/software-mansion/react-native-screens/pull/5258) | kmichalikk | YES | 2026-11-18T07:18 | 19.1 | kmichalikk | 3 | 0 | fix(Android, FormSheet): include grabber height in fitToContents sheet h |
| [#5194](https://github.com/software-mansion/react-native-screens/pull/5194) | kmichalikk | YES | 2026-11-17T16:06 | 171.0 | kmichalikk | 1 | 0 | refactor(iOS): move RNSPresentationSourceProvider to core/modals |
| [#5185](https://github.com/software-mansion/react-native-screens/pull/5185) | kmichalikk | YES | 2026-11-17T16:06 | 190.7 | kmichalikk | 1 | 0 | refactor(Sheet v5): rename the native FormSheet host to Sheet |
| [#5132](https://github.com/software-mansion/react-native-screens/pull/5132) | kmichalikk | YES | 2026-11-17T16:06 | 336.2 | kmichalikk | 3 | 0 | test(PageSheet v5): add fitToContents, iPad layout, presentation state a |
| [#5234](https://github.com/software-mansion/react-native-screens/pull/5234) | Loloekk | YES | 2026-11-17T15:14 | 21.7 | Loloekk | 17 | 1 | refactor(v5): migrate the iOS part of Stack.HeaderConfig to the docs con |
| [#5257](https://github.com/software-mansion/react-native-screens/pull/5257) | kmichalikk | YES | 2026-11-17T12:44 | 0.7 | kmichalikk | 4 | 0 | chore(Android): bump standalone library Gradle to 9.4.1, AGP 9.2.1, Spot |
| [#5255](https://github.com/software-mansion/react-native-screens/pull/5255) | kmichalikk | YES | 2026-11-17T11:25 | 0.3 | kmichalikk | 0 | 1 | chore: Allow Expo Router in Argent Cloud issue repros and pass remote de |
| [#5074](https://github.com/software-mansion/react-native-screens/pull/5074) | wildan-m | no | 2026-11-16T16:14 | 504.2 | kligarski | 1 | 0 | fix(Android, Tabs): remove TabsScreen natively when it's removed from JS |
| [#5013](https://github.com/software-mansion/react-native-screens/pull/5013) | LKuchno | no | 2026-11-16T15:10 | 605.5 | LKuchno | 6 | 4 | chore(AI): prepare repo for shared skills and agents |
| [#5171](https://github.com/software-mansion/react-native-screens/pull/5171) | chocky335 | no | 2026-11-16T13:25 | 183.2 | kligarski | 3 | 3 | fix(Android, Stack v4): dispatch the appear event after a pause mid push |
| [#5200](https://github.com/software-mansion/react-native-screens/pull/5200) | kmichalikk | YES | 2026-11-16T06:38 | 135.2 | kmichalikk | 0 | 0 | chore: Build Argent Cloud repro apps with Xcode 27 on the xcode-27 runne |

#### react-native-svg — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#3104](https://github.com/software-mansion/react-native-svg/pull/3104) | Pduhard | no | 2026-11-17T15:53 | 408.8 | jakex7 | 1 | 0 | fix: keep the Android touch sound module out of web bundles |
| [#3099](https://github.com/software-mansion/react-native-svg/pull/3099) | chrfalch | no | 2026-11-05T11:35 | 237.0 | jakex7 | 1 | 0 | feat(ios): ship Metal filter kernels as SwiftPM resources |
| [#3098](https://github.com/software-mansion/react-native-svg/pull/3098) | chrfalch | no | 2026-10-29T09:48 | 67.2 | jakex7 | 1 | 0 | feat(ios): add Swift Package Manager support for React Native's SwiftPM  |
| [#3022](https://github.com/software-mansion/react-native-svg/pull/3022) | gooddev97 | no | 2026-09-11T12:40 | 462.1 | jakex7 | 3 | 0 | fix: raise iOS/tvOS deployment target to 15.1 for Xcode 27 |
| [#3056](https://github.com/software-mansion/react-native-svg/pull/3056) | roryabraham | no | 2026-09-11T12:39 | 37.7 | jakex7 | 1 | 0 | fix: allow children on web Defs |
| [#3012](https://github.com/software-mansion/react-native-svg/pull/3012) | zoontek | no | 2026-08-18T14:26 | 118.3 | jakex7 | 1 | 0 | refactor: inline the Touchable press state machine |
| [#3011](https://github.com/software-mansion/react-native-svg/pull/3011) | amyjchen | no | 2026-08-18T11:42 | 131.0 | jakex7 | 2 | 0 | Set the default value for RadialGradientView |
| [#2970](https://github.com/software-mansion/react-native-svg/pull/2970) | p-malecki | YES | 2026-06-08T09:14 | 234.2 | jakex7 | 1 | 0 | docs: add dynamic banner serving to readme |
| [#2923](https://github.com/software-mansion/react-native-svg/pull/2923) | davor-bauk-sh | no | 2026-05-11T14:50 | 831.3 | jakex7 | 2 | 0 | fix: apply opacity to currentColor for fill and stroke on Apple platform |
| [#2949](https://github.com/software-mansion/react-native-svg/pull/2949) | hannojg | no | 2026-05-07T15:45 | 0.9 | jakex7 | 1 | 0 | fix(android): fix LinearGradient when enabling RN props 2.0 |
| [#2948](https://github.com/software-mansion/react-native-svg/pull/2948) | hannojg | no | 2026-05-07T15:45 | 1.9 | jakex7 | 1 | 0 | fix(android): fix MaskView broken when enabling RN props 2.0 |
| [#2941](https://github.com/software-mansion/react-native-svg/pull/2941) | gabrieldonadel | no | 2026-05-06T10:12 | 160.1 | jakex7 | 1 | 0 | fix: render SVG on macOS Fabric by opting out of updateLayer |
| [#2939](https://github.com/software-mansion/react-native-svg/pull/2939) | acoates-ms | no | 2026-04-21T21:31 | 28.7 | jakex7 | 1 | 0 | Fix clang-diagnostic-inconsistent-missing-override error in Imageview… |
| [#2808](https://github.com/software-mansion/react-native-svg/pull/2808) | gronxb | no | 2026-02-09T11:35 | 2640.6 | jakex7 | 1 | 0 | fix: replace `buffer` decoding with `atob` |
| [#2850](https://github.com/software-mansion/react-native-svg/pull/2850) | ryanfrawley | no | 2026-02-09T11:13 | 591.8 | jakex7 | 2 | 0 | fix: ios breaking changes for RCTImage use-after-free crash |

#### react-native-whip-whep — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#302](https://github.com/software-mansion/react-native-whip-whep/pull/302) | Sullyvahnn-v2 | no | 2026-09-25T11:39 | 18.4 | MiloszFilimowski | 1 | 0 | Add privacy policy to footer |
| [#283](https://github.com/software-mansion/react-native-whip-whep/pull/283) | p-malecki | YES | 2026-06-01T12:46 | 69.8 | MiloszFilimowski | 1 | 0 | Add dynamic banner serving to readme |
| [#282](https://github.com/software-mansion/react-native-whip-whep/pull/282) | p-malecki | YES | 2026-02-20T10:00 | 13.6 | MiloszFilimowski | 1 | 1 | docs: add gtm |
| [#273](https://github.com/software-mansion/react-native-whip-whep/pull/273) | MiloszFilimowski | YES | 2025-12-16T11:29 | 0.0 | MiloszFilimowski | 0 | 0 | bump to 0.7.1 |
| [#264](https://github.com/software-mansion/react-native-whip-whep/pull/264) | MiloszFilimowski | YES | 2025-12-08T14:57 | 1.0 | MiloszFilimowski | 2 | 2 | FCE-2449: Fix race condition in WHEP view cleanup |
| [#260](https://github.com/software-mansion/react-native-whip-whep/pull/260) | MiloszFilimowski | YES | 2025-12-02T15:55 | 6.0 | MiloszFilimowski | 3 | 3 | FCE-2411: Fix WHEP does not work on Android |
| [#256](https://github.com/software-mansion/react-native-whip-whep/pull/256) | MiloszFilimowski | YES | 2025-11-24T10:31 | 71.1 | MiloszFilimowski | 3 | 2 | FCE-2234: Fix whip-whep Trickle ICE |
| [#245](https://github.com/software-mansion/react-native-whip-whep/pull/245) | MiloszFilimowski | YES | 2025-10-16T10:45 | 0.0 | MiloszFilimowski | 0 | 0 | Release 0.5.0 |
| [#243](https://github.com/software-mansion/react-native-whip-whep/pull/243) | MiloszFilimowski | YES | 2025-10-16T09:58 | 0.0 | MiloszFilimowski | 0 | 0 | Release 0.4.0 |
| [#242](https://github.com/software-mansion/react-native-whip-whep/pull/242) | MiloszFilimowski | YES | 2025-10-16T09:53 | 0.2 | MiloszFilimowski | 1 | 0 | FCE-2028: Fix audio session |
| [#217](https://github.com/software-mansion/react-native-whip-whep/pull/217) | MiloszFilimowski | YES | 2025-08-22T11:21 | 0.1 | MiloszFilimowski | 0 | 0 | Hotfix: Fix iOS release paths; Bump version |
| [#215](https://github.com/software-mansion/react-native-whip-whep/pull/215) | MiloszFilimowski | YES | 2025-08-08T08:29 | 0.0 | MiloszFilimowski | 0 | 0 | Release 0.3.0 |
| [#214](https://github.com/software-mansion/react-native-whip-whep/pull/214) | MiloszFilimowski | YES | 2025-08-08T08:24 | 63.5 | MiloszFilimowski | 1 | 0 | FCE-1782; FCE-1786; FCE-1804; FCE-1829: API Changes |
| [#197](https://github.com/software-mansion/react-native-whip-whep/pull/197) | MiloszFilimowski | YES | 2025-06-16T09:41 | 0.0 | MiloszFilimowski | 0 | 0 | bump to 0.2.3 |
| [#196](https://github.com/software-mansion/react-native-whip-whep/pull/196) | MiloszFilimowski | YES | 2025-06-16T09:35 | 0.0 | MiloszFilimowski | 1 | 0 | Bump minimum target to iOS 15 |

## Source commands (reproducible)

```sh
gh api rate_limit --jq '.rate'
gh api orgs/software-mansion/members --paginate --slurp
gh api repos/<repo>
gh api repos/<repo>/git/trees/<default_branch>?recursive=1
gh api repos/<repo>/labels?per_page=100 --paginate --slurp
gh api "repos/<repo>/pulls?state=closed&sort=updated&direction=desc&per_page=100" --paginate --slurp
gh api repos/<repo>/pulls/<n>
gh api repos/<repo>/pulls/<n>/reviews?per_page=100
gh api repos/<repo>/git/commits/<merge_commit_sha>
gh api "repos/<repo>/pulls?state=open&per_page=100" --paginate --slurp
gh api "repos/<repo>/issues?state=open&per_page=100&sort=updated&direction=desc" --paginate --slurp
gh api "search/issues?q=repo:software-mansion/<repo> is:issue is:open&per_page=1"
gh api "search/issues?q=repo:software-mansion/<repo> is:issue is:open label:\"<label>\"&per_page=30"
gh api "search/issues?q=repo:software-mansion/<repo> CLA in:comments&per_page=5"
gh api repos/<repo>/contents/<path> -H 'Accept: application/vnd.github.raw+json'
```

#### kmp-maps — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#167](https://github.com/software-mansion/kmp-maps/pull/167) | p-malecki | YES | 2026-06-02T08:49 | 89.2 | arturgesiarz | 1 | 0 | docs: add dynamic banner serving to readme |
| [#158](https://github.com/software-mansion/kmp-maps/pull/158) | hearsilent | no | 2026-03-24T11:39 | 153.1 | arturgesiarz | 1 | 0 | fix(ios): propagate bearing and viewing angle in CameraPosition |
| [#144](https://github.com/software-mansion/kmp-maps/pull/144) | silviodaminato | no | 2026-02-20T07:08 | 16.1 | arturgesiarz | 0 | 0 | Fix ios check permission |
| [#117](https://github.com/software-mansion/kmp-maps/pull/117) | CardosofGui | no | 2026-01-12T11:23 | 393.7 | patrickmichalik | 1 | 0 | Update Kotlin version to 2.3.0 |
| [#96](https://github.com/software-mansion/kmp-maps/pull/96) | patrickmichalik | YES | 2025-12-01T14:13 | 0.3 | arturgesiarz | 1 | 0 | Update version name |
| [#81](https://github.com/software-mansion/kmp-maps/pull/81) | gredajustyna | YES | 2025-11-14T12:54 | 2.1 | gredajustyna | 1 | 0 | Fix camera position bug |
| [#78](https://github.com/software-mansion/kmp-maps/pull/78) | gredajustyna | YES | 2025-11-14T10:04 | 190.9 | gredajustyna | 3 | 0 | Implement GeoJSON - changes to sample app |
| [#80](https://github.com/software-mansion/kmp-maps/pull/80) | felipheallef | no | 2025-11-13T10:50 | 13.8 | arturgesiarz | 1 | 0 | Fix: Move map camera on state change |
| [#76](https://github.com/software-mansion/kmp-maps/pull/76) | gredajustyna | YES | 2025-11-10T09:47 | 95.9 | gredajustyna | 3 | 0 | Implement GeoJSON - Google Maps |
| [#75](https://github.com/software-mansion/kmp-maps/pull/75) | gredajustyna | YES | 2025-11-07T11:16 | 25.6 | gredajustyna | 2 | 0 | Implement GeoJSON - Apple Maps |
| [#77](https://github.com/software-mansion/kmp-maps/pull/77) | gredajustyna | YES | 2025-11-07T10:10 | 23.2 | gredajustyna | 3 | 0 | Implement GeoJSON - Android |
| [#79](https://github.com/software-mansion/kmp-maps/pull/79) | gredajustyna | YES | 2025-11-06T14:30 | 0.5 | gredajustyna | 1 | 0 | Update KDoc |
| [#74](https://github.com/software-mansion/kmp-maps/pull/74) | gredajustyna | YES | 2025-11-06T11:43 | 2.8 | gredajustyna | 4 | 0 | Create GeoJSON core |
| [#68](https://github.com/software-mansion/kmp-maps/pull/68) | patrickmichalik | YES | 2025-10-30T09:51 | 0.3 | patrickmichalik | 1 | 0 | Update GitHub Actions workflows |
| [#63](https://github.com/software-mansion/kmp-maps/pull/63) | gredajustyna | YES | 2025-10-28T15:25 | 4.7 | patrickmichalik | 2 | 0 | Properties clean-up |

#### kmp-sharing — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#33](https://github.com/software-mansion/kmp-sharing/pull/33) | iwoplaza | YES | 2026-06-02T09:01 | 2849.3 | arturgesiarz | 1 | 0 | chore: Fix tracking links in README.md |
| [#34](https://github.com/software-mansion/kmp-sharing/pull/34) | p-malecki | YES | 2026-06-02T08:54 | 89.3 | arturgesiarz | 1 | 0 | docs: add dynamic banner serving to readme |
| [#31](https://github.com/software-mansion/kmp-sharing/pull/31) | gredajustyna | YES | 2025-11-03T12:48 | 1.3 | gredajustyna | 2 | 0 | Expand sample app |
| [#30](https://github.com/software-mansion/kmp-sharing/pull/30) | gredajustyna | YES | 2025-11-03T11:00 | 1.2 | gredajustyna | 1 | 0 | Add bitmap generation |
| [#28](https://github.com/software-mansion/kmp-sharing/pull/28) | gredajustyna | YES | 2025-10-24T14:43 | 2.4 | patrickmichalik | 2 | 0 | Properties clean-up |
| [#21](https://github.com/software-mansion/kmp-sharing/pull/21) | gredajustyna | YES | 2025-10-24T11:20 | 24.3 | gredajustyna | 7 | 0 | Add rich content to previews |
| [#27](https://github.com/software-mansion/kmp-sharing/pull/27) | gredajustyna | YES | 2025-10-24T10:27 | 0.1 | arturgesiarz | 1 | 0 | Update Maven publishing developers |

#### react-freeze — 15 most recent merged PRs by non-org / non-bot author association

| PR | author | likely SWM staff? | merged (UTC) | open→merge h | merged_by | human reviews | bot reviews | title |
|---|---|---|---|---|---|---|---|---|
| [#43](https://github.com/software-mansion/react-freeze/pull/43) | p-malecki | YES | 2026-06-01T12:16 | 69.0 | tomekzaw | 2 | 0 | Add dynamic banner serving to readme |
| [#36](https://github.com/software-mansion/react-freeze/pull/36) | 01abhay | no | 2025-11-04T10:11 | 14702.8 | tomekzaw | 1 | 0 | extracted `SuspenderProps` interface for better readability |
| [#34](https://github.com/software-mansion/react-freeze/pull/34) | gaearon | no | 2024-02-24T20:04 | 3122.7 | kmagiera | 1 | 0 | Use a single global infinite promise |
| [#26](https://github.com/software-mansion/react-freeze/pull/26) | ryanfitzer | no | 2022-08-01T13:15 | 227.2 | kacperkapusciak | 1 | 0 | Extend Peer Range |
| [#6](https://github.com/software-mansion/react-freeze/pull/6) | nanokind | no | 2021-11-08T12:21 | 78.3 | kmagiera | 0 | 0 | docs: fix typo in readme |
| [#5](https://github.com/software-mansion/react-freeze/pull/5) | kacperkapusciak | no | 2021-11-08T12:21 | 122.8 | kmagiera | 0 | 0 | Fix tests & setup CI |
| [#4](https://github.com/software-mansion/react-freeze/pull/4) | JB1905 | no | 2021-10-31T08:23 | 17.1 | kmagiera | 0 | 0 | Fix typos in README.md |
| [#2](https://github.com/software-mansion/react-freeze/pull/2) | Stringsaeed | no | 2021-10-29T16:20 | 0.2 | kmagiera | 0 | 0 | fix upgrade command in README.md and adding pod install commad |
