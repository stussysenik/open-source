# Storybook merged community PRs — raw evidence (2026-11-17)

Refresh of `docs/storybook-pr-conventions.md` + `docs/storybook-playbook.md`
against actual merged history, 2026-07-20 → 2026-11-17. Read-only `gh` queries;
no repo files touched. Audience: whoever next opens a Storybook CLI PR.

## Headline

- Window holds **1003** merged PRs; GitHub search caps at **1000** returned. Of the 1000 sampled: **133 bots**, **745 org/owner/collaborator/public-member/insider**, **122 community (~12%)** by the filter in the Sources block.
- The **30 most recently merged** community PRs (by `mergedAt`; span 2026-09-08 → 2026-11-16) are tabulated below. Detail-fetched 47 (these 30 + 17 next-newest).
- **30/30 are 2-parent merge commits** (47/47 detail-fetched). Storybook merges with merge commits, never squash, in this sample. Playbook line confirmed.
- 24/30 touch <5 files; +2,035/−273 total. Small focused diffs are the norm.

## The 30 (h = created→merged; Δ = files, +/- ; approvers)

| PR | Title (Area: Summary) | author → merger | h | files (+/-) | Approver(s) | Danger at merge |
|---|---|---|---|---|---|---|
| #37394 | CLI: Fix upgrades with --config-dir . | aleksaToljic → valentinpalkovic | 88.9 | 4 (+60/−2) | valentinpalkovic | green |
| #37395 | Preview API: Keep color args intact… | adityajai119 → valentinpalkovic | 85.9 | 2 (+21/−10) | valentinpalkovic | green |
| #37415 | MCP: Bump @tmcp/transport-http | lampmaster → valentinpalkovic | 66.4 | 7 (+81/−27) | valentinpalkovic (×2) | green |
| #37426 | Angular: Remove destroyed applications… | arturovt → valentinpalkovic | 61.9 | 2 (+36/−22) | valentinpalkovic | **red: missing `#### Manual testing`** |
| #37429 | Preview API: Keep the written form… | spokodev → valentinpalkovic | 57.0 | 3 (+33/−1) | valentinpalkovic | green |
| #37445 | Docs: Clear the inline story error… | shivastuu → valentinpalkovic | 32.5 | 2 (+55/−17) | valentinpalkovic | green |
| #37443 | CLI: Report the real configuration error… | aleksaToljic → valentinpalkovic | 39.4 | 3 (+147/−30) | valentinpalkovic | green |
| #37442 | Next.js: Fix TypeScript 6 peer conflict | Kakadus → valentinpalkovic | 39.5 | 2 (+6/−20) | valentinpalkovic | **red: qa label missing — no qa label at merge** |
| #37116 | Docs: Correct story description truncation… | MannXo → jonniebigodes | 267.9 | 1 (+10/−1) | jonniebigodes | green (Greptile errored) |
| #37044 | Angular: Reject partial loglevel matches | subhwastaken → valentinpalkovic | 396.5 | 6 (+72/−13) | valentinpalkovic | green; `needs triage` at merge |
| #37348 | CLI: Default sandbox command… | Sun-Wukhan → ndelangen | 15.3 | 2 (+19/−1) | ndelangen | green |
| #37374 | CLI: Use current commit hash in sandbox… | Sun-Wukhan → ndelangen | 6.3 | 1 (+1/−1) | ndelangen | **red: qa label missing — merged without** |
| #37032 | Builder-Vite: Write files… preview-stats.json | BenjaminMercier19 → ndelangen | 397.9 | 4 (+338/−8) | ndelangen | green; no `review:verified` at merge |
| #37342 | Build: List the correct templates… | HarshRajSinghania → ndelangen | 17.8 | 1 (+3/−3) | ndelangen | **red: missing `#### Manual testing` — merged anyway** |
| #37380 | CLI: Keep the sandbox csf-factories codemod… | imryanthedev → ndelangen | 2.2 | 2 (+26/−3) | ndelangen | green |
| #37289 | Docs: Mention the removed --no-open flag | lazerg → valentinpalkovic | 32.7 | 1 (+3/−0) | valentinpalkovic | green |
| #37288 | Angular: Destroy root components… | arturovt → valentinpalkovic | 21.1 | 4 (+102/−4) | valentinpalkovic | **red: qa label missing — merged without** |
| #37111 | Manager: Cover cleared args… | bolnet → valentinpalkovic | 207.8 | 2 (+45/−0) | valentinpalkovic | green |
| #37160 | Core: Prevent duplicate Run All test runs… | benjavicente → valentinpalkovic | 143.9 | 3 (+42/−14) | valentinpalkovic | green |
| #37187 | Addon Vitest: Run story files Vitest hasn't… | thelastbackspace → valentinpalkovic | 107.2 | 3 (+243/−10) | valentinpalkovic | **red: qa label missing — `qa:needed` applied before merge (post-hoc)** |
| #37262 | Docs: fix Web Storybook Builder link… | web-padawan → valentinpalkovic | 21.8 | 1 (+1/−1) | valentinpalkovic | **red: PR title not `Area: Capitalized summary`** ("fix" lowercase) |
| #37267 | Docs: Fix seperator typo and duplicated words | ninglinLiu → valentinpalkovic | 8.7 | 3 (+4/−4) | valentinpalkovic | **red: missing `#### Manual testing` — merged anyway** |
| #37266 | Build: Avoid duplicate oxlint flags… | nagahara-naoki → valentinpalkovic | 9.6 | 3 (+18/−3) | valentinpalkovic | green |
| #37133 | Angular-Vite: Evaluate @angular/compiler… | yngvebn → valentinpalkovic | 75.9 | 5 (+53/−4) | valentinpalkovic | green |
| #37002 | Next.js: Preserve display option… | naveedsajjdawan → valentinpalkovic | 339.9 | 8 (+148/−5) | valentinpalkovic | green |
| #36754 | React: Make nested user-event act wrappers… | smg99 → valentinpalkovic | 586.0 | 3 (+77/−9) | valentinpalkovic + bot | green; 4-round CHANGES_REQUESTED loop |
| #37101 | Docs: Update Chromatic Storybook MCP links | winkerVSbecks → **winkerVSbecks (self)** | 149.3 | 1 (+2/−2) | kylegach | green; no `review:verified` |
| #36268 | Docs: Remove comments from copyable shell… | mnkprs → jonniebigodes | 1193.4 | 7 (+17/−26) | jonniebigodes | green |
| #36231 | Core: Support XDG_CONFIG_HOME for user files | akuumaa → valentinpalkovic | 1243.8 | 12 (+363/−31) | **Sidnioulz** (after CHANGES_REQUESTED) | green; 52 days, biggest loop |
| #37001 | Addon Docs: Keep the code toggle focus ring… | BaconMan1168 → valentinpalkovic | 104.4 | 1 (+9/−1) | valentinpalkovic | **red: qa label missing — merged without** |
| — | Merge method: 2-parent merge commit for all 30 (and 47/47 detail-fetched) | | | | | |

Median turnaround 66h; avg 197h. Fast cohort (CLI/one-liners) merges in 2–39h when valentinpalkovic/ndelangen are on.

## Author style & turnaround

- Buckets (30 PRs): same-day <24h **8** (#37380 2.2h, #37374, #37267, #37266, #37348, #37342, #37288 21.1h, #37262 21.8h); 1–7 days **14** (#37445 32.5h … #37101 149.3h); 8–17 days **5** (#37111, #37116, #37002, #37044, #37032); >3 weeks **3** (#36754 24d, #36268 50d, #36231 52d).
- Authors answer bots with commit-trace replies: "Fixed in d4e75358de4: the component loop now runs in `try`…" (maintainer, #37288), "Pushed a follow-up commit:  - **S1-1**: registration now lives in `VitestManager.registerTestFiles()`." (#37187), "Addressed the remaining CodeRabbit nit in 413de4cce0…" (#36754), "Thanks! Here is the test output. I ran the color tests in `parseArgsParam.test.ts` against `next`'s …" (#37395), "Re-done with the input of the storybook agent. Nice agent!" (#37160), "Sorry for the slow reply, was busy the last while. pushed fixes for all four points" (#36231), "Rebased on `next`…" (#36268).
- Asking for labels in-thread works: #37044's no-permission request preceded `bug` + `qa:needed` being applied before merge.
- Nobody in the sample argued a bot/maintainer finding down; every accepted path was "fix + push + re-review".

## Who reviews community PRs (review states, not comment order)

- Approvers across the 30: **valentinpalkovic 22**, **ndelangen 5**, **jonniebigodes 2** (docs), **storybook-contribution-review[bot] 2** (stage-3 passes), **Sidnioulz 1** (#36231), **kylegach 1** (#37101).
- **shilman, yannbf, brendonco: zero reviews** across all 47 detail-fetched PRs (scan of review + inline + issue comment authors). ghengeveld appears once, on non-top-30 #36294. Maintainer attention concentrates on valentinpalkovic/ndelangen.
- Bots: storybook-contribution-review[bot] posted 35 review states across the 30; greptile-apps[bot] 13/30; coderabbitai[bot] 5/30; one copilot-pull-request-reviewer[bot] (#37032); one hard Greptile outage ("Greptile encountered an error while reviewing this PR", #37116).
- Community reviews community: codykaup 3 inline on #37032; rahul05ranjan audited focus-ring constants on #37001.
- **jonniebigodes** (approver/merger on #37116, #36268) and **winkerVSbecks** (self-merged #37101): affiliation unverifiable via public API; counted as community. [JC]

## CHANGES_REQUESTED loops (verbatim)

1. **#36231 — human maintainer Sidnioulz:**
   "The env reading and migration logic works fine, but I'd like you to make a few further changes: * Some small cleanup and code deduplication (see PR comments) * Improvements to the migration logic, to ensure we don't have partial migrations * Separation between config and state"
   → author pushed fixes for "all four points"; Sidnioulz later: "Sorry about that @akuumaa. That review bot is new and doesn't know all our processes yet. It shouldn't have bothered you on a PR I already approved!" → APPROVED → merged after 52 days.
2. **#36754 — storybook-contribution-review[bot] (messages maintainer-approved), stage 1:**
   "**Please move `createEventWrapper` out of `entry-preview.tsx`.** … A new named export there becomes a public import path, and an extra key on the annotations object… Once released, removing it would be a breaking change."
   → author moved it; stage 2 passed with nits; stage 3 (runtime verification) PASS. Then CI caught a type error post-approval and the bot **moved APPROVED back to CHANGES_REQUESTED**: "Our approval on `80c04b3` missed a type error that CI found once the full pipeline ran: `typescript-validation` fails on the new test file." → author pushed `4aad49e`; final APPROVED: "All three review stages now pass for this PR."
3. **#37187 — bot triage to a first-timer:** "For first-time contributions, we ask for runtime evidence that the change fixes the reported problem. The description says the manual reproduction from #37090 has not been run yet. Could you please run it and add the result to the PR description, under a `#### Manual testing` section (Danger also asks for this section)?"
   → author ran it, pushed "a follow-up commit: - **S1-1**: registration now lives in `VitestManager.registerTestFiles()`. `TestManager` calls it from…"; all three stages passed on `62a26cb`; merged.
4. **#36202 — human reviewer jonniebigodes:** "Left a small item for you to look into when you can. Let me know once you've addressed this and I will gladly take another look into it." → author addressed; re-approved; merged by valentinpalkovic. Danger stayed red on qa-label + the trusted-teams approval until the core/DX approval landed.
5. **#37032 — heaviest loop:** author 11 inline replies, codykaup (community) 3, ndelangen 1 + APPROVED.

Common shape: 1–3 blocking findings from a human or the three-stage bot; author pushes additive commits (no force-push visible in commit lists [JC]); re-review; merge. Nobody in the sample argued a flag down — every finding was addressed or the author re-explained and the maintainer accepted.

## Danger & gates for external contributors

- **9 of 30 merged with a red Danger**: above (`#### Manual testing` ×3, qa-label ×4, title ×1, qa-label post-hoc on #37187). Failing Danger does not block merge; it is a maintainer-discretion signal.
- Verbatim failures (this refresh): qa-label: `" PR is not labeled with one of: ["qa:needed","qa:skip","qa:success"] "`; manual testing: ` "PR description is missing the mandatory \"#### Manual testing\" section. …"`; title: `"PR title must be in the format of \"Area: Summary\"…"`; docs path: `"This PR needs an approving review from a Storybook Core or Developer Experience team member before it can be merged. No approvals from trusted teams found."` (#36202).
- Authors **cannot** apply repository labels — #37044 verbatim: "I don't have permission to apply repository labels from my account. Could a maintainer add `bug` and `qa:skip` so the PR meets the required metadata checks?" → maintainers applied `bug` + `qa:needed`; merged. smg99 (#36754) traced the same wall: "I traced the remaining Danger failure to two maintainer-controlled requirements: a qa:needed/qa:skip/qa:success label and approval from Storybook Core or Developer Experience team."
- Manual-testing Danger failures were merged anyway on docs/one-liners (#37342, #37262, #37267) without maintainer remark.
- Flaky/related red CI is called out by the bot so the author doesn't chase it (verbatim, #36754): "Two other red checks don't come from your change. The `next-js-latest` sandbox jobs fail inside Next.js's own `useRouter` because this branch predates #36732, which fixed the app router mock. Merging the latest `next` into your branch should clear them. `benchmark-packages` also fails on unrelated PRs, so you don't need to act on it." Use this: if two reds match that description, ask before burning time.
- First-time contributors get runtime verification run **for** them before merge (#37187): the bot reproduced #37090 against the internal Storybook and posted a `next` vs PR results table ("Run a story file added after startup | 0 tests ran | Both stories ran…"). Good sign-off material to wait for, not bypass.

## Labels (read at query time 2026-11-17)

- `ci:focus`/`ci:docs`/`ci:*` on **30/30** (maintainer-applied at test time; `ci:*` is how the full sandbox matrix is scoped).
- Change-type (exactly one, applied by maintainers): **bug 18**, documentation 5, build 3, maintenance 2, cleanup 1, feature request 1.
- `qa:` : **skip 19, needed 7, success 0, none 4** (the 4 are the red-Danger qa merges; no `qa:success` in sample).
- **`review:verified` on 28/30** (missing: #37032, #37101). Expect merge-time maintainer application — not author-settable.
- `agent-scan` (author classification on forks): **human 19** (one also carries `community-flagged` — #37289), **automated 5** (#37395, #37116, #37187, #37267, #36268 — all merged like the human ones; the label is not merge-blocking), **mixed 1** (#37262), **community-flagged 1** (#37429), **none 4** (#37348, #37342, #37380, #37101 — all CLI/docs one-liners).
- Also seen at merge: `verification:pending` twice (#37395, #37267 — stale after review passed), `needs triage` once (#37044).
- CLA/DCO: **zero occurrences** in any of the 47 detail-fetched PRs. No licence gate, no CLA bot. [JC: 47/1000 sampled]

## CLI community bugfixes — 6 concrete examples (all merged)

1. **#37394** aleksaToljic "CLI: Fix upgrades with --config-dir ." +60/−2, 4f → valentinpalkovic, 88.9h. `agent-scan:human`, `bug`+`qa:skip`+`review:verified`. The direct analogue of our #37488/#37487.
2. **#37443** aleksaToljic "CLI: Report the real configuration error when doctor cannot read a project" +147/−30, 3f → valentinpalkovic, 39.4h. `cli`, `bug`, `qa:skip`.
3. **#37380** imryanthedev "CLI: Keep the sandbox csf-factories codemod out of linked template stories" +26/−3, 2f → ndelangen, 2.2h. `cli`, `build`, `automigrations`, `qa:needed`.
4. **#37348** Sun-Wukhan "CLI: Default sandbox command to initializing Storybook" +19/−1, 2f → ndelangen, 15.3h (he added a "Merge branch 'next'" commit on the branch). `cli`, `bug`, `qa:needed`.
5. **#37374** Sun-Wukhan "CLI: Use current commit hash in sandbox publish commit title" +1/−1, 1f → ndelangen, 6.3h. `maintenance`. Danger qa-label red; merged without.
6. **#36384** ArjunCodess "CLI: Report when a CSF file could not be parsed" +36/−1, 2f, merged 2026-09-23 by ndelangen. `maintenance`, `cli`, `ci:normal`, `agent-scan:automated`, `qa:skip`. First-time CSF/automigration path (`code/lib/cli-storybook`).

Pattern: ≤147 LOC, exactly one change-type label, maintainer APPROVED, merge commit, hours (not days) once a maintainer picks it up. Community CLI cadence in the window is weekly. Gatekeepers: valentinpalkovic (core CLI) and ndelangen (sandboxes/CI).

## Deltas vs. our conventions docs (Oct → Nov 2026)

1. **NEW: three-stage automated review after Danger.** storybook-contribution-review[bot] now posts Architecture → Thermo-nuclear code quality → Runtime verification, as APPROVED/CHANGES_REQUESTED; messages marked "a human maintainer approved this message before it was posted" (or auto-posted). It restarts from stage 1 on each push and can flip APPROVED→CHANGES_REQUESTED post-approval when CI goes red (#36754). Fork PRs hit this automatically; expect every push to be a fresh review cycle, and runtime verification to burn minutes-to-an-hour before merge.
2. `agent-scan:automated` does **not** block merge (5/30 merged with it); CONTRIBUTING's "closed after 3 days" is not observed in the sample. Real-person replies in-thread still expected.
3. Danger-red merges are common (9/30); qa-label and manual-testing failures bypass freely at maintainer discretion; title failures too (#37262). The maintainer applies `bug` + `qa:skip`/`qa:needed` post-hoc — our PRs should ask for exactly that in the agent-scan reply.
4. CI (`circleci-completion`) is the real gate — #36754 shows the bot blocking on `typescript-validation` alone.
5. Maintainers push fix commits onto external PR branches (verified via commits API, appearing in the PR head before merge: #37288 `d4e75358de`, `11aea52f36`; #37044 `73f1a230c3` + merge `cc5a8c98fd`; #37348 `e80957f19e`) even with `maintainerCanModify: false` recorded on the fork — permission mechanism not visible via API [JC]. Treat "author bounce" as optional for maintainers; small external fixes may arrive pre-patched.
6. `review:verified` is near-universal at merge (28/30); expect maintainer application — do not ask for it, ask for `bug` + qa label.
7. Playbook "merge commits, don't force-push" confirmed 47/47.
8. shilman/yannbf/brendonco did not review any of the 30 — routing to valentinpalkovic/ndelangen is the working path.

## Judgment calls (flagged)

1. **"Community" filter** = not Bot, not OWNER/MEMBER/COLLABORATOR, not in the 38 public org members, not these non-public insiders: valentinpalkovic, JReinhold, huang-julien, Sidnioulz, kylegach, unpunnyfuns, mrginglymus, EastonShin, MichaelArestad, seanogdev, vanessayuenn. Public org list is unreliable for employment (private members invisible); insider list is hand-built from merge dominance + our own repo docs. [JC]
2. Kept in pool despite core-adjacent profiles: naveedsajjdawan, PaulMest, BaconMan1168, alexicum, eskres, fixfon, smg99, ump45nose, solp721, winkerVSbecks, codykaup, BenjaminMercier19, HarshRajSinghania (association NONE), mnkprs (NONE). [JC]
3. winkerVSbecks (#37101, self-merged) and jonniebigodes: affiliation unverifiable via public API; counted community. [JC]
4. Search cap 1003 actual / 1000 returned; community share ~12% (122/1000).
5. "Last 30" = 30 most recent by `mergedAt`; candidate pool selected by created-date proxy, re-ranked by mergedAt, cut at 30 (2026-09-08 → 2026-11-16).
6. Labels read at query time, not merge time; post-hoc application inferred from author no-permission comments + red-at-merge cases, not from label event timeline.
7. Force-push not ruled out; "additive commits" from commit lists only.
8. CLA absence scanned on 47 PRs, not all 1000.

## Next 17 detail-fetched (not in the 30; the pool beyond the newest cut)

`37017 · 35460 · 36778 · 36202 (CHANGES_REQUESTED → APPROVED, Danger qa+trusted-teams red) · 36505 · 36976 · 36967 · 36815 · 36345 (storybook-contribution-review CHANGES_REQUESTED) · 36877 · 36857 · 36828 · 36061 · 36780 · 36294 (ghengeveld) · 36054 · 36384` — all 2-parent merge commits, all merged by valentinpalkovic (except #36294 by ghengeveld and #36384 by ndelangen). Largest two diffs in the pool: #36780 (+823/−62) and #36815 (+181/−492).

## Crosswalk: our two open PRs vs this evidence

| Ours | Closest merged analogue | Gap to close before merge |
|---|---|---|
| #37488 (Storybook PR, CLI docgen TS version) | #37394 (88.9h, agent-scan:human, merged) | 3-day agent-scan reply; ask valentinpalkovic/ndelangen for `bug` + `qa:skip`/`qa:needed`; expect the three-stage bot to CHANGES_REQUEST on each push |
| #37487 (storySort migration error) | #37443 (39.4h, agent-scan:human, merged) | same labels ask; body per conventions doc; Danger will stay red on qa until maintainer applies it |

Pattern position: our PRs carry `agent-scan:automated`; five automated-labelled externals merged in October–November anyway. The working recipe is additive commits + in-thread `label ask`, not a body rewrite alone.

## Sources

All run 2026-11-17 from `/Users/s3nik/Desktop/open-source` as `gh` (auth `stussysenik`), read-only GETs.

- `gh pr list --repo storybookjs/storybook --state merged --search "merged:>=2026-07-20" --limit 100 --json …` (newest sweep; spans ~2 weeks)
- `gh api search/issues?q=repo:storybookjs/storybook+is:pr+is:merged+merged:%3E=2026-07-20&sort=created&order=desc&per_page=100&page=1..10` → 1000 items (total_count 1003, cap 1000)
- `gh api orgs/storybookjs/members --paginate` → 38 public members (`yannbf`, `ndelangen`, `kasperpeulen`, `ghengeveld`, `AriPerkkio`, `TheSeydiCharyyev`, …)
- Per PR n ∈ 47: `gh api repos/storybookjs/storybook/pulls/<n>` (stats, merge_commit_sha, merged_by, labels, maintainerCanModify); `…/pulls/<n>/reviews`; `…/issues/<n>/comments`; `…/pulls/<n>/comments`; `…/pulls/<n>/commits`; `gh api repos/storybookjs/storybook/commits/<sha> --jq '.parents | length'` → all 2 (merge commit)
- `gh pr list … --search "CLI in:title merged:>=2026-07-20" --limit 100` (CLI-targeted sweep; 90 items; community CLI hits used above)
- Template: `gh api repos/storybookjs/storybook/contents/.github/PULL_REQUEST_TEMPLATE.md?ref=next` (86 lines; matches conventions doc, incl. `## Checklist for Maintainers`, canary markers)
- Contributing: `gh api repos/storybookjs/storybook/contents/CONTRIBUTING.md?ref=next` — "About AI contributions" (lines 23–33): "All issues and pull requests must be opened by a real person using the official templates. If AI assisted in creating a pull request, please disclose the tool used (e.g. Claude, Codex, Copilot). … Pull requests or issues entirely generated by AI … will be labeled by maintainers and closed automatically after 3 days unless a real person responds."
- Working files (not committed): `/private/var/folders/3k/srd3hkwx14v758g291s_7_n40000gn/T/opencode/sb-*`
- GitHub PR pages: `https://github.com/storybookjs/storybook/pull/<n>` for every #n cited.
