# bluesky-social/social-app — merged PR mine (2026-11-24)

Mined READ-ONLY with `gh` CLI, authed as `stussysenik`. Protocol: `docs/oss-playbook.md` §2 and `docs/process.md` § "Pre-contribution conventions gate". 30 most recent merged community PRs by `merged_at` (author_association `CONTRIBUTOR`, bots excluded), drawn from a 500-PR REST window; 5-10 review threads read verbatim; standards first-contact read performed.

## Verdict

Actively maintained — last merged PR #12432 at `2026-11-23T23:16:27Z`, repo `pushed_at` `2026-11-23T23:16:27Z`, 2431 open issues (repo meta command). Merge-friendly for a *small, pre-discussed bug fix with a linked issue and a detailed diagnosis-first body*; hostile to new features, refactors, and silent drive-bys (README "Contributions" rules: "We may not respond to your issue or PR", "We may close an issue or PR without much feedback", "Open an issue and give some time for discussion before submitting a PR", "Stay away from PRs like... Refactoring the codebase... Adding entirely new features without prior discussion"). The community-merge signal is inflated: 21/30 sampled "CONTRIBUTOR" merges came from **same-repo branches** (insiders with write access, e.g. `ds-boyce` 13/30, `foysalit` 3/30); only **9/30 were fork-sourced**, median turnaround 87.4h with two at ~20 days (#12183 491.9h, #12125 511.5h). Fork PRs also lose OTA preview, bundle-size and native-fingerprint CI jobs. Worth targeting only with a tiny-scoped fix that solves a filed issue, with reviewer-grade tests and screenshots; not a first-PR-friendly repo given no CoC/CONTRIBUTING/PR template, no `good first issue` lane, and a documented willingness to close without feedback.

## Hard gates

- **CI checks that run on PRs** (observed check-run names on merge commit `c85e67b` / #12472, plus workflow files): `Run linters` matrix `lint`, `intl:lint`, `prettier`, `lexicons:verify`, `typecheck:ios`, `typecheck:android`, `typecheck:web`; `Run tests` shards (1-4); `build-and-test`; `Verify Node versions`; `Check asset licensing notices`; `CodeQL` / `Analyze (actions|go|javascript-typescript|ruby)`; `No manual pnpm-lock.yaml edits` (`.github/workflows/verify-pnpm-lock.yml` regenerates lockfile from base and fails on any diff); `zizmor`.
- **Fork CI behavior**: `.github/workflows/pull-request-commit.yml` gates `bundle-analyzer` ("Web bundle size and browser support"), `fingerprint-native`, and `publish-pr-ota` ("Publish PR OTA to denis") with `github.event.pull_request.head.repo.full_name == github.repository` — all three are **skipped for fork PRs**, so no OTA QR preview and no bundle-size/fingerprint signal for external contributors. No `pull_request_target` workflow found.
- **CLA: none.** No CLA check in check-runs/statuses, no CLA string in any `.github/workflows/*` file, no CLA bot review on any sampled PR. **DCO: none.** No signoff check found.
- **Title/body rules: none enforced.** No PR template (`.github/PULL_REQUEST_TEMPLATE.md` and root variants return HTTP 404), no Danger-style title regex, no required body sections. The `pull-request-commit.yml` name is misleading — it is the build/OTA/fingerprint workflow, not a commit-message linter.
- **Required labels: none.** No label gate in workflows; labels are informational (see "Maintainer-only labels"). Branch protection API returned 404 (no protection or insufficient token scope) — required checks cannot be confirmed from the API; the evidence above is observed check-runs.
- **Standards docs**: no `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` (all 404). Security disclosure is README-only: email `security@bsky.app`. License MIT with carve-outs — `ASSETS.md` (artwork/icons/fonts/brand) and `NOTICE.md` (third-party attribution); `Check asset licensing notices` is a real CI job.
- **No explicit AI-generated-content policy** found in README, `AGENTS.md`, `CLAUDE.md`, issue templates, or `claude-review-prompt.md`. AI review is institutionalized: `.github/workflows/claude-review.yml` reviews **same-repository PRs from people with write access** on `opened|synchronize|reopened|ready_for_review`, skipping clean rebases via `git patch-id`.

## Title/body shape

- Titles: plain descriptive imperatives, no conventional-commit prefix in the community sample (`Fix...`, `Add...`, `Show...`, `Remove...`). Internal PRs carry `[APP-####]` (#12468 title is community-authored but uses that shape); dependency PRs use `chore(deps): bump ...` (#12245).
- Bodies: diagnosis first, then mechanism, then scope limits and validation. Successful bodies name the root cause, the exact file/symbol, the platform affected, and often what they deliberately did *not* do. UI fixes include before/after table images (#12194, closed, still had a before/after table).
- 5 real merged examples (number + title + body first lines):
  - #12472 "Show report status and record previews in moderation inbox" — "Reported posts can become unavailable when their author is taken down or the content is deleted. Show known adverse account and content statuses on report details..." — ends "Validation: focused Jest tests, web typecheck, lint, and Roast review." (body 1896 chars, `codex/inbox-report-status` branch, merged by `foysalit`)
  - #12405 "Fix web feed viewability rootMargin to avoid deadzone at top of feed" — "## Summary\n\nIn `List.web.tsx`, `ON_ITEM_SEEN_INTERSECTION_OPTS` used `rootMargin: '-200px 0px -200px 0px'`." then explains inset deadzone and why top margin becomes `0px` (fork, merged in 2.5h)
  - #12340 "Stop iOS Safari zooming into the search box" — "Fixes #11743\n\nThe search input uses a 15px font, so mobile Safari on iOS zooms the page when you tap it. #10340 fixed this for DMs with `useViewportZoomLock`..." (fork, 97.2h)
  - #12235 "Add rel=\"me\" to profile links on web" — "Profile links point to the user's own sites, so they should carry `rel=\"me\"`. This is what IndieAuth, web sign-in and other identity verification tools look for..." — closes with "One thing this does not solve: most rel-me verifiers fetch the page without running JS..." (fork, 321.6h)
  - #12433 "Make the supported sites list scrollable on Android" — "Fixes the Android half of #12146 (#12178 fixed iOS).\n\n## What was wrong\n\nOn Android, a full-height sheet lays out its content once with no height limit..." (fork, 32.9h)
- Issue linkage is common in the body, not the title: `Fixes #11743` (#12340), `For #6918` (#12235), `Fixes the Android half of #12146` (#12433), `Closes #10516` (closed-unmerged #12409).

## Who reviews / what they flag

Reviewers are a mix of maintainers (`mozzius`, `estrattonbailey`) and write-access community contributors (`ds-boyce` requested changes and approved #12472). AI review is first-wave and explicit: `github-actions[bot]` inline findings are cross-model "roast" reviews (PR body #12472 names "Roast review" as validation; `mozzius` on #12230: "Ran this through roast (cross-model review) and dug into a couple of things around it. Code comments are inline."). `claude[bot]` also commented on #12230. All bot findings sampled are prefixed "non-blocking:" and target tests that restate implementation, platform edge cases with repro steps, and stale comments. Human approvals are terse: "Nice! lgtm" (#12312), "Good stuff" (#12230), ":shipit:" (#12472).

Verbatim key feedback:

- #12472 `github-actions[bot]` (roast, inline `PostSubjectPreview.test.tsx:208`): "**non-blocking: self-label test checks the call arguments, not the result** — This spies on `moderateExternalView` and checks that a `{src: did, val: 'porn'}` label was passed in. That just repeats how `BskyRecordSnapshotPreview` builds its labels. It would still pass if the SDK ignored these synthesized labels... Instead, check the outcome like the muted-words and hidden-posts tests do."
- #12472 `ds-boyce` ([CHANGES_REQUESTED], review body): "A couple of findings via roast worth buttoning up." Inline on `bskyRecordSnapshot.ts:32`: "**Snapshot previews bypass some muted-word settings.** L24–29 discards `facets`, `tags`, and `langs`... I reproduced both: `#spoiler` with a hashtag-only mute, and Japanese `ネタバレ` within `これはネタバレです`. Normal post moderation hides both; fallback moderation shows both. Let's use `matchMuteWords` from the SDK here." Then approved `":shipit:"`.
- #12230 `mozzius` (review body): "**bskyweb canonicalizes `?tab=` away.** APP-3656 is about letting Google crawl reply-heavy accounts, but the server-rendered profile page sets `<link rel=\"canonical\">` and `og:url` to `bskyProfileURL(pv.Handle)`... So `/profile/alice?tab=replies` tells crawlers it's a duplicate of `/profile/alice`... Also **Description vs tests:** the description says tests cover placeholder-data updates, but that test was removed in b78eea44d." Inline `Profile.tsx:165` supplied a `key={\`${route.params.tab}-${isPlaceholderProfile}\`}` suggestion; later re-review: "This fallback changes which tab labeler profiles open on... Falling back to the first tab keeps the no-`?tab` behaviour identical to main... Index 0 also doesn't depend on placeholder data".
- #12387 `github-actions[bot]` (roast, inline `Tooltip/index.tsx:470`): "**non-blocking: Tooltip stays open when you start a scroll on the target (native)**... How to reproduce: open the view-count tooltip on a thread, then drag the list with your finger starting on 'N views'. The scroll cancels the button press, so `setTooltipVisible` never runs..." and a third finding on `const.ts:40`: "**non-blocking: `outlined` arrow is wrong when the native bubble flips above the target**".
- #12312 `github-actions[bot]` (roast, inline `PostThread/__tests__/title.test.tsx:135`): "**non-blocking: this test is tied to PostThread's full import graph, not to the title behaviour.** To render `PostThread`, the test stubs about 30 modules... A direct test of `useSetPostTitle`, mocking only `useNavigation` and `useUnreadNotifications`, would cover the first two durably."
- #11684 (closed-unmerged) `estrattonbailey` AI-style review comment: "**Verdict: looks correct, ship-able.** The two guards genuinely close different windows, and both are needed... **Testing:** The author flagged they couldn't verify on an Android device (the platform where the echo timing is the root cause)... Nice work — the comments added to the code explain the 'why' clearly, which fits the repo's conventions." Then closed 4 minutes later: "Fixed by https://github.com/bluesky-social/social-app/pull/11656".

What they flag, distilled: (1) tests must assert rendered/user-visible outcomes, not spied call arguments or implementation structure; (2) iOS/Android/Web platform variants must be traced, with concrete repro steps; (3) route params are untrusted strings — type them as `string`, validate at use (#12230 `types.ts:40`); (4) comments must describe final state and carry durable "why" (#12472 duplicated-comment finding; #11684 praise for exactly that); (5) canonical/SEO and logged-out behavior are in scope for web; (6) moderation, mutes, labels and hidden content are high-impact paths. `.github/claude-review-prompt.md` codifies this: new UI uses ALF (`#/alf`, `#/components`) not legacy `#/view/com`/`StyleSheet.create`; user-facing strings use Lingui; React Compiler is on (no `useMemo`/`useCallback` requests without a concrete hot path); TanStack Query changes trace keys/cache/invalidation/rollback; overlays close through the close callback.

## Merge method & turnaround

- **Squash merge, confirmed mechanically**: merge commits for #12472 (`c85e67b`), #12468 (`abc18084`), #12387 (`9aea435`), #12433 (`df9a88b`), #12412 (`bf148d2`), #12312 (`5b25c74`), #12235 (`bdf2630`), #12340 (`bbd2ad3`) each have exactly **1 parent** (`gh api repos/.../commits/<sha> --jq '[.parents[].sha]'`). Repo meta returns `null` for `allow_merge_commit`/`allow_rebase_merge` (not publicly visible).
- `merged_by` sampled: `foysalit`, `ds-boyce`, `mozzius`, `estrattonbailey` — community insiders and maintainers both merge.
- All 30-community-PR turnaround (created_at → merged_at): median **32.9h**, mean 110.8h, min 0.1h (#12309), max 511.5h (#12125).
- Fork-sourced only (9): #12433 32.9h, #12183 491.9h, #12405 2.5h, #12125 511.5h, #12340 97.2h, #12235 321.6h, #12346 76.5h, #12341 87.4h, #12316 20.0h — median **87.4h**. The sub-hour merges (#12468, #12467, #12309, #12308) are same-repo insider PRs and are not an external-contributor expectation.

## Maintainer-only labels

- Repo label set (full list, 35 labels): `blocked`, `bot: fingerprint changed`, `bot: fingerprint compatible`, `bug`, `bugfix`, `cannot-reproduce`, `dependencies`, `docker`, `fabric`, `feature`, `feature-request`, `github_actions`, `go`, `hold-for-next-release`, `improvement`, `intl`, `intl-needs-confirmation`, `javascript`, `lang-related`, `missing-api-declarations`, `need-help`, `new embed`, `question`, `repro-needed`, `security`, `x:changes-requested`, `x:discussing`, `x:duplicate`, `x:invalid`, `x:on-the-roadmap`, `x:planned`, `x:putting-this-off`, `x:wontfix`.
- Maintainer/automation-only in practice: `x:*` workflow states, `blocked`, `hold-for-next-release` (seen on member PRs #12065/#12067), `bot: fingerprint changed` (bot-applied, e.g. #12472/#12239), `dependencies`/`github_actions`/`javascript` (Dependabot PRs #12427/#12391). No label is required on a community PR — sampled merged community PRs had empty label arrays.
- **No `good first issue`, `help wanted`, or `good-first-issue` label** (each returns HTTP 404 on the labels endpoint).

## Closed-unmerged examples and why they died

- #12409 "Show recent searches in the desktop sidebar search" (`whoisanku`) — closed by the author 2026-11-23 with **0 comments, 0 reviews**; follow-up to merged #12069, likely self-abandoned.
- #12194 "Add character counter to video alt text" (`whoisanku`) — closed by the author 2026-11-11 with **0 comments, 0 reviews** despite a before/after table in the body; silent self-close.
- #12244 "chore(deps): bump satori in bskyogcard" (`haileyok`) — closed by the author **4 minutes** after opening; #12245 with the same title merged 2026-11-17 (duplicate bump race).
- #11684 "Prevent duplicate DMs when the send button is pressed rapidly" (`Minhal128`) — positive "looks correct, ship-able" review, closed by maintainer `estrattonbailey` with "Fixed by https://github.com/bluesky-social/social-app/pull/11656". **A good community fix died to an internal duplicate.**
- #6134 "improvements for posts and notifs loading placeholders" (`Simek`) — 2-year-old PR, approved by `gaearon` ("lgtm but let's make border work like elsewhere"), author did the edits, then closed by `mozzius` 2026-11-11: "Superceded by notifications v2 work".
- #9841 "Display and edit pronouns" (`easrng`) and #9060 "[Draft][APP-1405]: Adding metadata to profile" (`APiligrim`) — both closed by `mozzius` 2026-11-05 as "Superceded by #12334" / "Superceded by #12334 and #11867"; #9060 had ~2 years of community discussion and repeated "any movement on merging this?" bumps. **Feature PRs can sit for years and then be closed by an internal implementation.**
- #12153 "Migrate starter-pack App Clip to scene lifecycle" and #12152 "Replace InteractionManager in image prefetching" (`ds-boyce`) — self-closed by the author days after opening.

## Candidate issue lanes

- No `good first issue` / `help wanted` labels exist; on-ramp must come from issue discussion first (README: "Open an issue and give some time for discussion before submitting a PR"). 2431 open issues; issue templates are `bug_report.yml`, `bug_report_fabric.yml`, `feature_request.yml`. `x:planned` etc. are maintainer roadmap states, not contributor on-ramps.
- Observed working lanes for community PRs: narrow bug fixes with a repro and issue link (#12405, #12340, #12316), i18n additions (#12341 "Add Japanese translation to bskylink link warning pages"), web profile-link/metadata details (#12235), and incremental moderation-inbox UI under an active area (#12472, #12412, #12330). Avoid: new features (#9060, #9841 died this way), refactors (README explicitly warns), dependency bumps (duplicate-race with internal bots, #12244).
- AI policy: no disclosure/ban rule found in repo docs. Signals: maintainer `mozzius` has open PR #11983 on branch `claude/storybook-home-screen`; `jmhodges` (association NONE) has open PR #11975 on branch `claude/confident-wright-vfzocq`; merged #12472 was authored from branch `codex/inbox-report-status` and validated with "Roast review" — so AI-assisted work is not per se rejected, but every sampled PR still carries human review and detailed problem framing.

## Evidence commands

```bash
# auth / repo meta / activity
gh auth status
gh api repos/bluesky-social/social-app --jq '{license:.license.spdx_id,pushed_at,open_issues_count,...}'
gh api repos/bluesky-social/social-app/branches/main/protection   # 404

# merged PR mine (REST includes author_association; gh pr list does not)
gh api 'repos/bluesky-social/social-app/pulls?state=closed&base=main&sort=updated&direction=desc&per_page=100' --jq '.[] | select(.merged_at != null) | [.number,.author_association,.user.login,.merged_at,...] | @tsv'
gh api 'repos/bluesky-social/social-app/pulls?state=closed&base=main&sort=updated&direction=desc&per_page=100&page=$p'  # p=2..6

# per-PR metadata, merge method, turnaround
gh api repos/bluesky-social/social-app/pulls/N --jq '{merged_by:.merged_by.login,commits,head:.head.ref,...}'
gh api repos/bluesky-social/social-app/commits/<merge_commit_sha> --jq '[.parents[].sha]'

# review threads (verbatim)
gh api repos/bluesky-social/social-app/pulls/N/reviews --jq '.[] | "\(.user.login) \(.state) \(.body)"'
gh api repos/bluesky-social/social-app/pulls/N/comments --jq '.[] | "\(.user.login) \(.path):\(.line) \(.body)"'
gh api repos/bluesky-social/social-app/issues/N/comments --jq '.[] | "\(.user.login) \(.created_at) \(.body)"'
gh api repos/bluesky-social/social-app/issues/N/events --jq '.[] | select(.event=="closed") | .actor.login'

# gate / standards reads
gh api repos/bluesky-social/social-app/contents/ --jq '.[].name'
gh api repos/bluesky-social/social-app/contents/README.md --jq '.content' | base64 -d
gh api repos/bluesky-social/social-app/contents/.github/workflows --jq '.[].name'
gh api repos/bluesky-social/social-app/contents/.github/workflows/{lint,claude-review,pull-request-commit,verify-pnpm-lock}.yml --jq '.content' | base64 -d
gh api repos/bluesky-social/social-app/contents/.github/claude-review-prompt.md --jq '.content' | base64 -d
gh api repos/bluesky-social/social-app/commits/c85e67b62082df8a2b0a45640298f18e8c48ce3d/check-runs --jq '[.check_runs[].name]|unique'
gh pr view 12472 --repo bluesky-social/social-app --json statusCheckRollup --jq '.statusCheckRollup[].name'
gh api 'repos/bluesky-social/social-app/labels?per_page=100' --jq '.[].name'
gh api repos/bluesky-social/social-app/labels/good%20first%20issue   # 404
```

## Open questions

- Are any status checks actually *required* by branch protection? The protection endpoint returned 404; check-run names alone do not prove blocking status. Verify with owner's browser view of Settings → Branches before relying on the list.
- Is `CONTRIBUTOR` association on `ds-boyce`/`foysalit`/`haileyok`/`sarahmaeve`/`matthieusieben` a contractor arrangement? Their merges come from same-repo branches and sub-hour turnarounds, so they should be treated as insiders for expectation-setting.
- Why did #12409 and #12194 get self-closed with zero feedback — withdrawn, or maintainer signal off-thread? Timeline shows only the close event.
- Does `@roast` have a documented trigger / is it available to external contributors? It appears as `github-actions[bot]` inline findings invoked by `ds-boyce` and `mozzius` but no workflow file names "roast" (the reusable workflow lives in `bluesky-social/.github`).
- No AI-disclosure rule was found, but `claude-review.yml` is restricted to same-repo write-access PRs; whether an external AI-assisted PR gets the same cross-model treatment is unconfirmed.
