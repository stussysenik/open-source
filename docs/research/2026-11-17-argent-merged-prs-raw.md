# software-mansion/argent — merged community PRs, raw evidence

Date: 2026-11-17. Author: agent mining for argent's maintainer review culture (companion to `docs/research/2026-11-17-swe-learning-argent-2001.md`).
Scope: merged PRs, authors not bots and not org-side (`author_association` ∉ {OWNER, MEMBER, COLLABORATOR}), `type: User`.
Window: merged 2026-06-21..2026-11-17 (150 days). 530 merges in window; all 30 are the most recent community merges (span 2026-08-21..2026-11-13).

## Selection method (judgment calls flagged)

- 530 merges in 150 days (search API, 2026-06-21..2026-11-17). Scanned the 400 most-recently-created merged PRs (search cap handling as in the Paradev run). By `author_association`: 264 MEMBER, 88 COLLABORATOR, 48 CONTRIBUTOR.
- **org-side = MEMBER/COLLABORATOR/OWNER.** `hubgan` (the PR #2001 reviewer) and `pFornagiel` are COLLABORATOR association; `filip131311`, `latekvo`, `jwajgelt`, `j-piasecki`, `tomekzaw`, `wkazmierczak` etc. are MEMBER (public members list, 58 logins). COLLABORATOR ≠ org member technically, but is write access — treated as maintainer-side, as in the Paradev mining.
- `patrickmichalik` shows CONTRIBUTOR association but `company: Software Mansion` (checked 2026-11-17) — treated as org-side, excluded. He authored ~6 of the 60 most recent merges.
- `blazejkustra` excluded similarly (company Software Mansion; MEMBER anyway).
- Kept as community, flagged: **kacperkapusciak** (11 of the 30; docs-heavy, `company: "e2e"`, blog kacperkapusciak.com — plausibly a docs contractor; association CONTRIBUTOR) · **kasperski95** (3 of the 30; self-clicked merge on 954/968/1080 after approvals) · **nightlab-agent** (empty name/company, `type: User`, merged 5.6h, association CONTRIBUTOR — may be an agent account) · **szdziedzic** (`company: @expo`) · **kacperkapusciak** and **kasperski95** self-`mergedBy` on 8 of 30 — merge-rights status unverifiable (collaborator-permission API 403s for non-push users); treated as "author clicked merge after maintainer approval", not as write access.
- `merged` ordering: search sorts by created, not merged — skews boundary cases; the 30 were then sorted by actual `mergedAt`. 150-day boundary untested for stragglers created before 06-21.
- **Zero labels on all 30** — labels are not how this repo gates outside PRs (compare Paradev sample).
- `statusCheckRollup` is a post-merge snapshot; whether forks passed or were re-run before merge is not reconstructable. No fork PR in the 30 shows `action_required` — all 30 authors are returning contributors (CONTRIBUTOR); first-time fork PRs (our #2001) do sit at `action_required`. Inference: approval-needed-once, then CI runs.
- CLA: no CLA file in repo (`.github/` holds only `actions/`, `workflows/`; tree search for `cla|contrib|pull_request|codeowners|template` found none). The CLA sign phrase appears in exactly 1 of 30 PRs (#1602). No CLA check run exists on any of the 30 (checked check-runs on heads of 1602, 954, 783, 939).

## The 30 PRs (all inspected)

Sorted by merge date, newest first. Reviews = human only (bots noted separately).

| PR | Author | Merged (UTC) | +/- | Files | Human review (state) | Merged by |
|---|---|---|---|---|---|---|
| 1776 | jay23606 | 11-13 | +19/-1 | 2 | latekvo APPROVED (empty body) | latekvo |
| 1863 | Quintis1212 | 11-13 | +261/-16 | 4 | hubgan APPROVED ("Thanks for contributing") | hubgan |
| 1749 | CloudCorpRecords | 11-13 | +461/-21 | 6 | hubgan APPROVED ("Thanks for contributing!") | hubgan |
| 1820 | pcbeingused333 | 11-06 | +27/-1 | 2 | hubgan APPROVED | hubgan |
| 1825 | pcbeingused333 | 11-06 | +6/-3 | 2 | hubgan APPROVED | hubgan |
| 1602 | jay23606 | 11-03 | +58/-1 | 2 | latekvo APPROVED; author signed CLA in comment | latekvo |
| 1724 | nightlab-agent | 11-02 | +73/-4 | 2 | hubgan APPROVED | hubgan |
| 1664 | camchis | 10-30 | +1129/-170 | 29 | hubgan APPROVED ("Great PR!") | hubgan |
| 1638 | thisisshivamtiwari | 10-29 | +8/-2 | 2 | pFornagiel NIT inline, then APPROVED | pFornagiel |
| 1663 | Nabil372 | 10-29 | +142/-4 | 9 | hubgan APPROVED | hubgan |
| 1545 | monsterlag | 10-22 | +22/-1 | 2 | latekvo APPROVED ("Another great improvement, thank you 😄") | latekvo |
| 1530 | monsterlag | 10-21 | +172/-10 | 6 | latekvo APPROVED ("Great fix.") | latekvo |
| 1520 | Lay-quq | 10-19 | +93/-0 | 3 | latekvo APPROVED | latekvo |
| 1439 | alexondrius | 10-16 | +149/-13 | 5 | latekvo CHANGES_REQUESTED ×2 → APPROVED | latekvo |
| 1341 | creativityventures | 10-12 | +161/-1 | 6 | filip131311 (comment only, no formal APPROVED) | filip131311 |
| 1342 | kenny-ish | 10-12 | +56/-2 | 2 | filip131311 APPROVED | filip131311 |
| 843 | szdziedzic | 10-06 | +266/-6 | 12 | filip131311 APPROVED (live-tested on hardware, see below) | filip131311 |
| 1211 | kacperkapusciak | 09-30 | +21/-0 | 1 | none; copilot COMMENTED only ("Approval recommended") | filip131311 |
| 1200 | bjjeong | 09-25 | +204/-22 | 3 | hubgan APPROVED ("Thanks for contributing!") | hubgan |
| 1172 | kacperkapusciak | 09-17 | +1966/-13 | 38 | jwajgelt CHANGES_REQUESTED ×3 → APPROVED; filip131311 APPROVED | kacperkapusciak (self) |
| 1165 | kacperkapusciak | 09-17 | +84/-2 | 6 | filip131311 APPROVED | kacperkapusciak (self) |
| 1179 | kacperkapusciak | 09-16 | +6/-0 | 1 | filip131311 APPROVED ("it keeps the people going") | kacperkapusciak (self) |
| 1178 | kacperkapusciak | 09-16 | +5/-22 | 2 | filip131311 APPROVED ("🚢 🇮🇹") | kacperkapusciak (self) |
| 1050 | kacperkapusciak | 09-11 | +12/-8 | 1 | none (own COMMENTED replies + coderabbitai only) | filip131311 |
| 1080 | kasperski95 | 09-10 | +10/-13 | 5 | latekvo APPROVED ("I confirm all the coderabbit findings are out of scope… Merge when ready.") | kasperski95 (self) |
| 954 | kasperski95 | 09-09 | +12/-134 | 3 | latekvo CHANGES_REQUESTED ×2 → filip131311 APPROVED → latekvo APPROVED | kasperski95 (self) |
| 968 | kasperski95 | 09-08 | +63/-44 | 3 | latekvo COMMENTED → APPROVED | kasperski95 (self) |
| 783 | mjq2020 | 09-02 | +154/-5 | 2 | hubgan COMMENTED ×2 (measurement-heavy) → mjq2020 rewrote → hubgan APPROVED | hubgan |
| 939 | kacperkapusciak | 08-24 | +10/-0 | 1 | jwajgelt APPROVED | kacperkapusciak (self) |
| 889 | kacperkapusciak | 08-21 | +808/-0 | 10 | none; zero reviews, zero comments | filip131311 |

Totals: +6458/-519, 172 files; median additions 73. Merged-by: hubgan 9, filip131311 6, latekvo 6, kacperkapusciak 5, kasperski95 3, pFornagiel 1. Human approvals: latekvo 9, hubgan 9, filip131311 8, jwajgelt 2, pFornagiel 1 (29 approvals across 27 PRs; #1211, #1050, #889 merged with zero non-author human review — all kacperkapusciak docs).

## Merge method

30/30 squash-merged; subject = `<PR title> (#<n>)`, single parent. No merge commits, no rebases observed on the merge commits themselves.

## Turnaround (created → merged)

Median 44.4h (mean ~135h). Fastest: 889 (0.0h), 1179/1178 (0.2h), 939 (0.9h), 1825 (4.4h). Slowest: 843 (1157h / 48d — large platform feature, merged by filip131311 after personal hardware testing), 783 (471h / 19.6d — two hubgan rounds, full rewrite), 954 (361h / 15.1d — cross-reference sweeps + rebase), 968 (308h), 1602 (223h). Approval → merge: minutes in all approval cases (e.g. 954 latekvo APPROVED 09-09 11:54 → merged same day). No review SLA; slow PRs sat waiting on the author, not the reviewer.

## What reviewers flagged (verbatim)

1. **hubgan, PR 783 inline** (network-interceptor.ts:56) — measurement-driven, hostile to the obvious fix:
   "`text()` gives text, not the bytes of the response. … Measurements on a Pixel 7 emulator (API 34, RN 0.81.5): 1024-byte `application/octet-stream`: main gives 1024 B, this branch gives 2048 B … `view-network-logs` prints the row as `Fetch 500 MB`. The request transferred no data." (Also: HEAD/304 reporting cached `Content-Length` as body size; mixed content columns in one log; Android/iOS disagreement on the same gzipped response, 107 vs 40025.)
2. **latekvo, PR 1439 review body** — regression hunt on an adjacent platform: "One last thing - this PR introduces a regression on RN 0.72 and earlier. It's the exact same bug that happened on Vega." And inline: "I ran `debugger-connect`, then `debugger-evaluate` on a Vega VVD and every eval call returned `debugger can't perform eval: in RunningDetached, expected paused or running` on Vega while working normally on all other platforms." (Also flagged: "This flag is not present in any released RN version i checked. It was almost added to `0.76` but was dropped shortly before release.")
3. **jwajgelt, PR 1172 inline** — doc-accuracy nits a reviewer actually blocks on: "`bootstatus <UDID> -b` actually boots _and_ waits, so it's enough to call just that." / "let's not advertise that in the docs." (Also: `bootstatus` wording, `aria-current` semantics via copilot.)
4. **latekvo, PR 954** — cross-reference consistency after deletion: "`flow-yaml.md:106` says 'flow-execute documents their shapes.' which isn't true anymore due to these changes. Please run cross-reference checks to make sure no similar issues occur after these changes."
5. **filip131311, PR 843 review** — non-blocking findings documented for a stacked follow-up: "**1. `launch-app` silently drops `launchArgs` when the app is already running.** … simctl has the knob for it: `--terminate-running-process` …" then pushed 2 commits to the branch himself and merged with live verification ("process argv is `Preferences -AppleLanguages (fr)`…").
6. **pFornagiel, PR 1638 inline** — NIT-tier: "NIT: I would make the added part a little briefer."

## Review sequence

- Every PRs with requested-changes loops closed via author rework + re-review: 1439 (2 rounds, 3 days), 954 (2 rounds, 15 days), 1172 (3 rounds in 27h), 783 (2 rounds via COMMENTED, 12 days). No where was CHANGES_REQUESTED left standing at merge; final states APPROVED (or no-review merges for docs).
- Self-contained approval style for small/correct fixes: empty-body APPROVEDs dominate (1776, 1863, 1820, 1825, 1724, 1663, 1545, 1530, 1520, 1342, 1200, 1165, 1178, 1179, 889-era).
- Inline reviews by hubgan and latekvo are unusually evidence-dense: real devices, real emulators, byte counts, argv dumps, exact RN versions. That is the argent bar: **claims verified on a booted device/simulator, not argued from code.**
- Reviewer silence ≠ approval: no evidence of rubber-stamps; but docs PRs merged with no human eyeball at all (889, 1050, 1211) — maintainer time concentrates on code/skill/tool PRs.
- Bots: CodeRabbit (ASSERTIVE profile, "Advanced" plan) on most; `copilot-pull-request-reviewer` ("Approval recommended" on 1211); an internal AI reviewer cited in comments as **Diplomat** ("The AI automated reviews sweep over every open PR periodically … Feel free to ignore both the comments left by Diplomat" — latekvo, 954) whose findings latekvo pastes inline labeled `[Diplomat, Opus 5]` (flow-run.ts:1203, :1230, flow-yaml.md:106). `agent: regression fix` label exists (used by an argent-regression-bot, not in community sample). `Tool description quality (SpiderShield)` and `Skill description quality` checks gate tool/skill description edits (1664, 1863, 1080, 968, 954, 1530…). `Compile the XCUITest runner` gates iOS-runner PRs (1664).

## Author response style

- Brief, mechanical, SHA-anchored: "Fixed in 6b22ac8: …" (bjjeong 1200 ×5), "Fixed in 3b4bbb3: …" (same), "Agreed." (mjq2020 783 ×4 after hubgan's measurement dump — followed by a full interceptor rewrite, merged 19 days later), "Eliminated duplications" (kasperski95 968 ×7, mixed fix + pushback), "Out of scope of this MR." (kasperski95 968, twice — accepted both times).
- Few questions to the maintainer; asks when blocked ("What is the problem here in plain language?", kasperski95 954) — latekvo answered with a full plain-language explanation and merged after.
- No apologies, no essays; nobody argued a rejection. Pushback is scoped ("imo that is expected due to a redirection statement…" 968) and lands as information, not negotiation.
- 1439 (alexondrius): zero comments from author; engagement = commits only; latekvo approved 3 days after the second CHANGES_REQUESTED.
- CLA friction: zero in all 30 except the one sign comment. No contributor was asked to sign in this sample.

## CLA / bot gates observed

- No CLA check run on any of the 30 (heads of 1602/954/783/939 checked; neither `CLAAssistant` nor any `cla`-named job). No CLA text in repo. Sign phrase seen once (1602, verbatim "I have read the CLA Document and I hereby sign the CLA"). CLA may be enforced by the maintainer socially, not by CI.
- Checks green at snapshot on all 30: Knip (CI runs `--max-issues 0` per CONTRIBUTING), ESLint, Prettier, Static checks, `package-lock.json in sync`, Unit tests, Typecheck (absent on docs/skills-only: 939, 889, 954, 968, 783, 1050), Build (absent on several), CodeRabbit (=SUCCESS through ~Oct, =SKIPPED on all 7 PRs since ~Nov 12 — e.g. 1776, 1863, 1749).
- E2E exists but is not universal: `macOS + iOS E2E`, `Linux + Chromium E2E`, `macOS + Chromium E2E` only on 1530 and 1200; `Compile the XCUITest runner` only on 1664; vega-vvd-e2e / wayland-e2e / windows-e2e workflows exist in the repo. Trigger rules not verified — likely path- or opt-in-gated; do not assume E2E blocks outside PRs.
- No `action_required` on fork CI in this sample (returning contributors); the gate is presumably per-contributor once-off approval, not per-PR.
- Fork PRs merge fast once approved; the binding constraint is maintainer attention, usually one named reviewer per PR.

## CONTRIBUTING.md / CLAUDE.md / AGENTS.md (via contents API)

- `AGENTS.md` — **Not Found**. Repo has `CLAUDE.md` only (plus `packages/docs/CLAUDE.md`, `packages/docs/scripts/CLAUDE.md`).
- Root `CLAUDE.md` (953 B): docs live in `packages/docs/` (docs.swmansion.com/argent, two products: toolkit + Argent Cloud). **"Update the docs in the same pull request as the change"** — MCP tools/CLI/config keys/e2e test files → `reference/` (+ `features/` if user-facing capability changed); new capability → a `features/` page AND a `reference/` entry. "If no docs update is needed, say so in the pull request description." After editing docs: `npx docusaurus build` in `packages/docs/` + `npm run format` at root.
- `CONTRIBUTING.md` (13.5 KB) essentials: macOS + Xcode (XCode version unpinned), **Node 22 (22.22.2+), 24 (24.15+) or 26+**, `gh` CLI, fork+clone, `npm install`, **download prebuilt native binaries first** (`npm run download:simulator-server`, `download:native-binaries`, `download:trace-processor` — all gitignored), `npm run build`, `npm run dev`. iPhone device work needs `ARGENT_IOS_RUNNER_PROJECT=…/ArgentRunner.xcodeproj npm run dev`. On Linux `npm run dev` skips iOS dylibs.
- Tests: Vitest, per-package (`npm test -w @argent/registry`). "Checking what coding agents see": `npm run harness-check` (real agent CLIs against your build — run when you change tool schemas/descriptions/MCP instructions) and `npm run render:agent-context` (renders `tools/list` — run when descriptions/schemas/instructions change). Not framed as required gates, but the culture clearly expects agents' view of tools to be preserved on tool edits.
- Knip before PR: `npx tsc --build --clean && npm run knip` **in an unbuilt tree** — CI analyses an unbuilt tree; built-tree knip "carries phantom headroom and can pass locally while the Dead Code job fails". Gate at `--max-issues 0`. Cross-workspace and `argent-private` callers aren't visible to knip → tag `/** @public */` and name the caller.
- PR hygiene: small focused PRs; type-prefixed title feeding the auto-generated changelog (`feat:`/`fix:`/`chore:`/`docs:`/`refactor:`/`test:`); fill description with what and why; **"A maintainer will review and may request changes. Address feedback with new commits (don't force-push after review starts)."** Questions → GitHub Discussions/issue comment before large changes. No CLA section, no PR template, no bot-comment requirements, no size cap.
- `.github/pull_request_template.md` — **Not Found**. No CODEOWNERS. No CLA doc. Repo hygiene is reviewer-eyeball + CI, not templates.

## What Argent expects (synthesized from CONTRIBUTING + review behavior — scoped to this sample)

- **Native/platform PRs are held to hardware truth.** 843 was merged after filip131311 personally ran it on booted iOS 26.x/tvOS sims and read real argv; 783 was merged after hubgan's Pixel 7/iPhone 17 Pro measurements were reproduced by the rewrite; 1664 (physical-iPhone pinch/rotate) merged on "Great PR!" + a compile gate. A native code PR with no device evidence will likely bounce.
- **Docs PRs are the cheap lane** — batch many per author (kacperkapusciak), occasional merged with zero human review; accuracy nits still block if the doc can mislead an agent (jwajgelt's `bootstatus`/`aria` comments).
- **Tool/skill description edits trigger quality gates** (SpiderShield, Skill description quality) — wording constraints are enforced mechanically; "LLM added line because tool-description-quality checks for has_error_guidance" (kasperski95 954) is the tell.
- **Regression hunts happen one platform over** (latekvo vs Vega VVD and RN 0.72 on a debugger PR; hubgan vs simulator-server readiness before SIGKILL). Expect to explain why your change is safe on RN<0.76, simulator *and* device, iOS *and* Android.
- **`Fixes #n` discipline is light**: only 1341/1342/1602-ish bodies referenced issues in the sample (CodeRabbit "Linked Issues check: Passed" on 1341/1342 against #1333/#1335) — linking the issue is customary for bug fixes, not enforced.
- **Maintainers fix forward on the branch** for stacked work (843: filip131311 pushed 2 commits to the contributor branch, no force-push; 1602: latekvo amended install hint "in 1b24e50… Merging ❤️").

## Gaps / unverified

- kacperkapusciak / kasperski95 self-merge rights (403 on permission API); treated as approve-then-author-clicks-merge, not verified write access.
- Why CodeRabbit flipped from SUCCESS to SKIPPED ~2026-11-12 (repo config change? plan exhaustion?) — unknown.
- E2E trigger rules unverified; absence of `Typecheck` on docs/skills PRs unverified as path-gating.
- "Diplomat" identity (internal AI reviewer; `latekvo/Diplomat` link appears in the inline paste) unverified beyond latekvo's own comments.
- Search-by-created skew at the 150-day boundary; the oldest sampled (889/814-era) sits right at the edge.
- No CLA gate observed; cannot rule out out-of-band CLA enforcement (e.g. post-merge legal sweep).

## Sources

Commands (gh CLI, authenticated as stussysenik):

```
gh pr list --repo software-mansion/argent --state merged --limit 60 \
  --json number,title,author,mergedAt,additions,deletions,changedFiles,labels
gh api "search/issues?q=repo:software-mansion/argent+is:pr+is:merged+merged:2026-06-21..2026-11-17&per_page=1"   # total_count=530
gh api "search/issues?q=repo:software-mansion/argent+is:pr+is:merged+created:2026-06-21..2026-11-17&per_page=100&page=N&sort=created&order=desc"   # N=1..4, 400 scanned
gh api orgs/software-mansion/members --paginate --jq '.[].login'        # 58 public members
gh api users/<author>                                                   # company/type for all 30 + list-authors
gh api repos/software-mansion/argent/pulls/<n>                          # author_association, merge_commit_sha — all 30
gh pr view <n> --repo software-mansion/argent \
  --json number,title,author,createdAt,mergedAt,mergedBy,mergeCommit,additions,deletions,changedFiles,labels,body,reviews,comments,statusCheckRollup,isDraft   # all 30
gh api repos/software-mansion/argent/pulls/<n>/comments                 # inline threads — all 30
gh api repos/software-mansion/argent/commits/<mergeCommit>              # parents → 30/30 squash determinations
gh api "repos/software-mansion/argent/commits/<headSha>/check-runs?per_page=50"   # 1602, 954, 783, 939
gh api repos/software-mansion/argent/contents/CONTRIBUTING.md            # 13,508 B, read in full
gh api repos/software-mansion/argent/contents/CLAUDE.md                  # 953 B
gh api repos/software-mansion/argent/contents/.github                    # actions/, dependabot.yml, workflows/
gh api repos/software-mansion/argent/git/trees/main?recursive=1          # 1,972 paths — no CLA/template/CODEOWNERS/AGENTS.md
gh api repos/software-mansion/argent/collaborators/<user>/permission     # 403 for non-push users (permission status unverifiable)
gh api rate_limit                                                        # 4,280 core remaining after mining
```

Links (base https://github.com/software-mansion/argent):
- PRs: /pull/1776, /pull/1863, /pull/1749, /pull/1820, /pull/1825, /pull/1602, /pull/1724, /pull/1664, /pull/1638, /pull/1663, /pull/1545, /pull/1530, /pull/1520, /pull/1439, /pull/1341, /pull/1342, /pull/843, /pull/1211, /pull/1200, /pull/1172, /pull/1165, /pull/1179, /pull/1178, /pull/1050, /pull/1080, /pull/954, /pull/968, /pull/783, /pull/939, /pull/889
- Files: /blob/main/CONTRIBUTING.md, /blob/main/CLAUDE.md
