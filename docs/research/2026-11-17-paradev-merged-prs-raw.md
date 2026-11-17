# ParadevAI/paradev — merged community PRs, raw evidence

Date: 2026-11-17. Author: agent mining for `docs/paradev-conventions.md`.
Scope: merged PRs from authors who are not bots, not org members (`author_association` ≠ MEMBER/OWNER/COLLABORATOR), non-bot type.
Window searched: merged 2026-07-20..2026-11-17. All 30 are the most recent such merges (span 2026-09-25..2026-11-16); earlier ones in the window were not individually inspected.

## Selection method (judgment calls flagged)

- Repo merges fast: 2538 merged PRs in the window. The `gh pr list --limit 100` recent-100 sweep showed only 2 community PRs; finding 30 required scanning the 1000 most-recently-created merged PRs (search cap) with author-association filtering, plus an older-range query (`merged:2026-07-20..2026-10-07`).
- `superset-home` (33 merged PRs, created 2026-10-05, null bio/company, merges in <1s pairs, posts "Automated review, updated for `<sha>`" verdict comments) was excluded as an automation account, though `type: User`. Unverified — treat as maintainer automation.
- `author_association`: `Kitenite` = MEMBER (only public org member). `saddlepaddle`, `AviPeltz`, `harshithmullapudi` = COLLABORATOR (write access) → treated as maintainer-side, not community. All 30 sampled PRs are `CONTRIBUTOR`, `User` type.
- Search API sorts by created, not merged — negligible skew, flagged.

## The 30 PRs (all inspected)

| PR | Author | Merged (UTC) | +/- | Files | CLA | Human review | Merged by |
|---|---|---|---|---|---|---|---|
| 9829 | Jonnoklis | 11-16 | +7/-9 | 1 | OK | Kitenite APPROVED 22:54, merged 22:55 (3.8h) | Kitenite |
| 9612 | AndrewBastin | 11-14 | +3197/-816 | 87 | OK | saddlepaddle COMMENTED 11-12 ("Looks good overall … The first two are why CI is red."), fixes pushed 11-12 22:47; no APPROVED (90.1h) | saddlepaddle |
| 9651 | AndrewBastin | 11-14 | +153/-29 | 8 | OK | saddlepaddle CHANGES_REQUESTED 11-12 03:03; reworked, split into #9699; merged with no follow-up APPROVED (67.2h) | saddlepaddle |
| 9699 | AndrewBastin | 11-14 | +1140/-115 | 18 | OK | none (40.0h) | saddlepaddle |
| 9638 | AndrewBastin | 11-11 | +175/-21 | 15 | OK | none; merged 0.6h after creation | superset-home (bot) |
| 9605 | AndrewBastin | 11-10 | +124/-50 | 8 | OK | none (0.2h) | saddlepaddle |
| 9506 | resteqs | 11-09 | +1018/-29 | 28 | OK | no human reviews; 2 bot rounds; fix SHAs d571d5ff3f, be816e34a5 (8.9h) | Kitenite |
| 9503 | hagaym1 | 11-08 | +100/-5 | 3 | **FAILURE** | none (7.9h) | Kitenite |
| 9502 | hagaym1 | 11-08 | +68/-12 | 2 | **FAILURE** | none (7.9h) | Kitenite |
| 9488 | aaronrosenthal | 11-12 | +81/-10 | 4 | OK | none (133.8h) | harshithmullapudi |
| 9445 | Bruno-rose | 11-11 | +127/-3 | 2 | OK | none; bots only (93.1h) | harshithmullapudi |
| 9439 | abudker | 11-10 | +55/-27 | 4 | OK (signed 3× in comments) | none (77.1h) | AviPeltz |
| 9221 | serhii-kucherenko | 11-03 | +10186/-151 | 134 | OK | no human review; bots flagged P1s (53.3h) | Kitenite |
| 9194 | serhii-kucherenko | 10-31 | +2/-2 | 1 | OK | none (8.0h) | saddlepaddle |
| 9190 | serhii-kucherenko | 10-31 | +21798/-2 | 11 | OK | saddlepaddle APPROVED 06:21, merged 06:24 (1.1h) | saddlepaddle |
| 9169 | shcallaway | 10-30 | +953/-0 | 42 | **FAILURE** | saddlepaddle APPROVED 23:29, merged 23:31 (2.1h) | saddlepaddle |
| 9059 | tsavo-at-pieces | 10-29 | +132/-18 | 2 | OK | Kitenite APPROVED (4.6h) | Kitenite |
| 9000 | serhii-kucherenko | 10-28 | +2344/-1054 | 64 | OK | none (26.0h) | saddlepaddle |
| 8963 | akshatcoder-hash | 10-30 | +30/-0 | 2 | OK | Kitenite APPROVED (70.4h) | Kitenite |
| 8894 | shubhankiit | 10-26 | +56/-2 | 3 | no CLA check seen | superset-app (app) APPROVED (13.2h) | app/superset-app |
| 8872 | donglinz | 10-25 | +39/-0 | 2 | no CLA check seen | none (0.2h) | Kitenite |
| 8244 | somewherelostt | 10-08 | +91/-120 | 5 | no CLA check seen | Kitenite APPROVED (23.8h) | Kitenite |
| 8102 | vahidkowsari | 10-03 | +594/-134 | 27 | no CLA check seen | none; saddlepaddle commented post-merge re: 2 maintainer-pushed changes (13.8h) | saddlepaddle |
| 8009 | joshrchambers | 09-30 | +94/-4 | 4 | no CLA check seen | none (0.03h) | Kitenite |
| 7989 | Abhishek-B-R | 10-04 | +33/-4 | 2 | no CLA check seen | none (96.6h) | Kitenite |
| 7902 | Ashad001 | 10-04 | +0/-2 | 1 | no CLA check seen | none (154.0h) | Kitenite |
| 7880 | pgilmore | 10-05 | +16/-2 | 2 | no CLA check seen | none (205.9h) | Kitenite |
| 7860 | allthehatz | 09-25 | +410/-2 | 4 | no CLA check seen | none (2.2h) | Kitenite |
| 7851 | Ymirke | 09-25 | +268/-11 | 4 | no CLA check seen | superset-app (app) APPROVED (12.9h) | app/superset-app |
| 7837 | kotaesaki | 09-25 | +8/-2 | 1 | no CLA check seen | none, zero reviews (0.8h) | Kitenite |

Merged by: Kitenite 15, saddlepaddle 9, harshithmullapudi 2, AviPeltz 1, app/superset-app 2, superset-home 1. Labels on all 30: **none** (no `bug`, no `qa:skip`, nothing).
Size: median +112 lines, median 4 files; ≥1000-line PRs: 9000, 9190, 9221, 9506, 9612, 9699 — size did not block merge.

## Merge method

30/30 squash merges. Commit subject = `<PR title> (#<n>)`, single parent, committer `web-flow`. CONTRIBUTING.md confirms: "We squash-merge with the title as the commit subject."

## Turnaround (created → merged)

Median 13.2h; mean 40.6h. Fastest <1h: 7837, 8872, 8009, 9605, 9638; 9190 approved and merged 3 minutes after review. 9612/9651/9699 landed as a same-day stack: #9699 18:33, #9651 19:02, #9612 19:17 UTC. Slowest >70h: 9488 (133.8h), 7902 (154.0h), 7880 (205.9h), 7989 (96.6h), 9445 (93.1h), 9612 (90.1h), 9439 (77.1h), 8963 (70.4h).
Approval → merge in all 6 human-approval cases: minutes (9829, 8963, 9059, 9169, 9190, 8244).
No evidence of a review SLA; slow PRs sat with `changes requested`/unanswered.

## Review status sequence

- Human APPROVED reviews on 6/30, all from maintainers: Kitenite ×4 (8244, 8963, 9059, 9829), saddlepaddle ×2 (9169, 9190).
- Human CHANGES_REQUESTED on 1/30: saddlepaddle on 9651 ("**Requesting changes: this should be an API fix, not a CLI fallback.**" — CLI must not know public pages are special; wanted the fix in `packages/trpc/src/router/page/page.ts` with an org-scoped member path and an additive public read path, same response shape, `member: false`). Andrew split the API fix into #9699, stacked #9651 on it; saddlepaddle merged both without a new APPROVED.
- 23/30 merged with zero human review. Bot approvals (`superset-app`) on 2 (7851, 8894) — `superset-app` 404s as a user and merges its own PRs; unverified what it gates on.
- Review rounds: bot-heavy. Typical large PR (9506, 9612, 8102, 9221) = 2–4 CodeRabbit/cubic/greptile rounds, author fixes with SHAs, no human LGTM needed.

## What reviewers flagged (verbatim where possible)

1. saddlepaddle, PR 9612 inline (CI failures first): "This is the Lint failure: Biome `organizeImports` fails here and in `useMoveWorkspaceToComputer.ts`… `bun run lint:fix` fixes both." Also: "This is the Test failure in CI: `no-snapshot-fields-for-queries` flags this line. `repoOwner`/`repoName` are cached… so the destination project can go unmatched. The guard asks to resolve the repository with `resolveGithubRepo` instead of adding this file to its allowlist." And a UX ask: make the dialog's host id required, drop the fallback that "silently targets the first online one", name the computer in the copy ("Move this workspace to {name}?").
2. saddlepaddle, PR 9651 review body: "**1. Put every read behind the new read loader, not only `get` and `pull`.** Desktop and mobile treat a successful `pull` as 'I am a member'… every read procedure (`get`, `pull`, `versions`, `access`, …) goes through `loadPageForRead`" (follow-up comment, same review). Outsiders got `viewUrl` (rendered doc w/ injected runtime, not the stored file) and two response shapes — "Released CLIs, MCP and SDK callers stay broken."
3. Kitenite, PR 8963 APPROVED: "Thanks! Verified the new tests fail without the fix and pass with it." and PR 9059: "Checked locally and in CI: tests, typecheck, lint pass; regression test fails with the old email-only key. Thanks for the fix."
4. saddlepaddle post-merge note on 8102: "Merged as 1d902bb826. Thanks for this. Two changes went in on top of your commits: The hand-written `SceneDelegate` is replaced by Expo's own `ExpoAppSceneDelegate` (backported to SDK 57…)" — maintainers amend community branches in place (PRs opened with "Allow edits from maintainers").
5. Author pushback, verbatim — abudker, PR 9439: "Kept deliberately: shift-click on a bare PR URL opened the system browser before this change… happy to make shift follow the map too if that is the preferred behaviour." vahidkowsari, PR 8102: "Not changing this. iPhone is portrait-only here… Gating on `Platform.isPad` would be the wrong signal."
6. Author fix-push style — resteqs, PR 9506: "Thanks for the reviews. Addressed in d571d5ff3f: **Fixed** …" then "Thanks, second round addressed in be816e34a5". shcallaway, PR 9169: "Good catch, fixed in 281c7673…" / "Agreed they shouldn't drift. Rather than plumb a new prop… a `useReadableInset.test.ts` which reads both `READABLE_WIDTH` and `ComposerMetrics.maxWidth` and fails if they differ."
7. saddlepaddle, PR 9612 review opener: "Looks good overall. Sharing `MoveToDestinationItems` across both menus, the pure destination list with its test… read well. A few things to fix before merge. The first two are why CI is red." — i.e. review started from what CI flagged, not from taste.

## Author response style

- Grateful + mechanical: "Thanks for the reviews. Addressed in `<sha>`" + per-point **Fixed** list. Dominant pattern (9506, 8102, 9169, 9612).
- Push-back with reasoning, no capitulation: 9439 (kept, explained why), 8102 ("Not changing this…"). Neither blocked merge; the first kept the behavior, the second carried a test to pin it.
- Split-and-stack when scope is the problem: 9651 → fix moved to new PR #9699, 9651 stacked on it. Maintainer merged both same day.
- Screenshots / before-after images in replies and bodies: 9829 (Jonnoklis, "See difference." image), 9439 (4 images).
- `[Andrew's bot]` suffix on AndrewBastin's replies (9612, 9612-inline) — replies may come from an automation account; unverified.
- Tone: lowercase, friendly, concise, technical. No CLA friction beyond the first comment.

## CLA / bot gates (observed)

- CONTRIBUTING: "On your first PR, a bot asks you to comment `I have read the CLA Document and I hereby sign the CLA`. You sign once… We can't merge a PR until every commit author has signed."
- First-PR authors in sample comment the sign phrase in the PR (8894 shubhankiit, 8963 akshatcoder-hash, 9000 serhii-kucherenko, 9059 tsavo-at-pieces, 9439 abudker ×3, 9506 resteqs, 9605 AndrewBastin, 9829 Jonnoklis). Then the check passes.
- `CLAAssistant` check present on 20/30 (all from ~2026-10-26 onward): SUCCESS on 17, **FAILURE on 3 that merged anyway** — 9169 (shcallaway, saddlepaddle-approved), 9502/9503 (hagaym1, Kitenite-merged same day). Why is unverified: possibly maintainer override, check rerun, or snapshot-at-merge vs now confusion. The 10 PRs merged before ~Oct 26 show no CLA check (7837, 7851, 7860, 7880, 7902, 7989, 8009, 8102, 8244, 8872).
- Bots that gate/triage: CodeRabbit (auto-review, "review paused — under active development" on 9612 after new commits; pre-merge title/description/linked-issue checks, all marked Passed), `cubic · AI code reviewer` (P1/P2/P3 inline findings, incl. real P1s on 9221 such as the `browser-extension-alias.js` validator mismatch — merged anyway at +10186/134 files with no human sign-off), `greptile-apps` (same class of P1 findings), `chatgpt-codex-connector` (posted usage-limit notices on 8244), `[code]smith` (8102/7880 era only; identity unverified). Vale prose lint, Sherif, Version Sync, Page storage integration, Lint/Test/Typecheck, `Build CLI / Build linux-x64` are standard checks. Later PRs add deploy checks (Neon, Deploy Web/API/Docs/Marketing/Docs, "Real sandbox", "Boot twice", "Publish the bundle", "Production release") — deploy status does not appear to block community merges (they run on merged main).
- CI red at review time was treated as blocking: 9612 sat until `lint:fix` + snapshot-test fixes landed; saddlepaddle said "The first two are why CI is red."
- No maintainer comment anywhere in the sample enforces an absolute size cap; 9190 (+21798, i18n, saddlepaddle-approved) and 9221 (+10186, bots only) both merged well over size intuition.

## CONTRIBUTING.md / PR template — what maintainers ask for (local reads)

`CONTRIBUTING.md` (repo root):
- "**Bug fixes, docs, and small improvements**: open a PR directly." "**New features or larger changes**: open an issue first so we can agree on the approach before you build it." "Questions: ask in Discord."
- "**One change per PR. Small PRs get reviewed in hours.** If you found an unrelated bug along the way, open a second PR."
- "**A conventional-commit title.** We squash-merge with the title as the commit subject, so it needs to look like `feat(desktop): add copy-logs button`…"
- "**Proof it works — screenshots strongly preferred.** Say what you ran or clicked… Any user-visible change needs a screenshot or recording in the PR description; for bug fixes, before/after screenshots are ideal. A PR with screenshots gets reviewed much faster than one we have to check out and run ourselves."
- "**A linked issue for non-trivial changes** so reviewers have the context."
- Local checks: `bun run lint` ("CI fails on warnings too. Run `bun run lint:fix` first."), `bun run typecheck`, `bun run test`, `bun run check:i18n` if user-facing strings.
- "Check **Allow edits from maintainers** so we can touch up your branch. It speeds up review a lot."
- Local dev requires a Paradev workspace + `./.paradev/setup.local.sh` + `bun run dev`; "No Neon or third-party credentials are needed."

`.github/pull_request_template.md` (verbatim head):
- "<!-- PR titles become the squash-merge commit subject, so use conventional commit format: `feat(desktop): add copy-logs button to failed CI checks` … -->"
- Sections: `## What & why`, `## How I tested it` (screenshots strongly preferred; before/after for bug fixes), `## Checklist` with 4 boxes (conventional-commit title; lint+typecheck pass; Allow edits from maintainers; CLA signed). Template has no size/scope budget beyond the title rule; no linked-issue requirement baked into the checklist.
- All 30 PRs had **zero labels** — no `qa:skip`, no `bug`, nothing. Labels are not how this repo gates community PRs.

## PR body shape (examples seen, not a norm claim)

- 9829 (Jonnoklis): exactly the template — `## What & why` / `## How I tested it` ("`biome check` and `tsc --noEmit` on packages/ui pass") / `## Checklist` all ticked, plus a before/after screenshot and "See difference."
- 9506 (resteqs): template shape — `## What & why`, "Fixes #9505.", per-layer change list ("**protocol** (`packages/chat`)…"), "Not in this PR: … a follow-up: #9507.", "Behavior note: …" — explicitly scopes out the renderer half into a follow-up PR.
- 9439 (abudker): states the deliberate trade-off in-body ("The PR body states the trade-off…"), which is what let the author keep the behavior when asked.
- 9612 (AndrewBastin): long `feat:` body with Compatibility notes / Testing; links SUPER-3362 + follow-up SUPER-3439.
- Maintainer bodies (not sampled systematically) use `## Summary` / `## Why / Context` / `## Testing` / `## Risks / Rollout` per existing conventions doc. Unverified here.
- `superset-home` posts pre-merge "verdict" comments ("**Automated review, updated for `2c89dcfc`: looks good.**" / "**Verdict: minor issues.** … The fallback works against production…") — structured: what was verified, what must change before merge, with file:line refs. Andrew's replies quote them back point by point.

## Bot review-round load per PR (reviews submitted by coderabbitai/cubic-dev-ai/greptile-apps)

9169 (8), 9445 (7), 9506 (6), 9612/9221/9000/8102 (5 each), 9439 (4), 9488/9638/9503/9502 (2–3), most others 1–3, several 0 with bot comments only. Bots do triage; humans gate — but 23/30 merged without any human reviewer at all.

## Author response style (cont.)

- 9506 resteqs, after round 1: "Thanks for the reviews. Addressed in d571d5ff3f: **Fixed** - Resume with a config that now runs another CLI (cubic P2 on `sessions.ts:161`, CodeRabbit on `sessions.ts:166`…" — quotes the bot and its file:line, names the fix.
- 8102 vahidkowsari, thread-by-thread: "Fixed in 47fbef98e: …" ×9, plus one "Not changing this" with a full reasoning (portrait-only iPhone, Split View/Stage Manager on iPad). saddlepaddle merged after that.
- 9169 shcallaway: "This is on purpose. There is no single field in `/v1/me` that is unique per key…" — explains the data-model constraint rather than blindly applying bot fixes.
- 9612 AndrewBastin inline: "Removed the dropdown and the fallback to the first computer that is online. The dialog takes the host id that was picked in the menu…" — implements the maintainer's copy and interaction ask exactly ("Move this workspace to {name}?").

## Gaps / unverified

- Why 9169/9502/9503 merged with CLAAssistant FAILURE; `superset-app`'s exact gate; whether `superset-home` auto-merge is gated on CI + CLA (timing hints yes: 9638 merged 0.6h after creation).
- `statusCheckRollup` snapshot for merged PRs may not reflect the check state at merge time; treat CLA FAILURE rows as "failing at snapshot, merged anyway" — cause unknown.
- Review timestamps are UTC; Andrew's `[Andrew's bot]` replies imply an agent-authored reply path, unverified.
- 120-day window had ~2538 merges; the 30 newest community ones were inspected, the older tail (Sept–Oct) was spot-checked via search but not individually.
- `COLLABORATOR` was read as maintainer-side write access; GitHub grants it outside the org too — if any of saddlepaddle/AviPeltz/harshithmullapudi are not staff, they were still write-access reviewers, never treated as community here.

## Sources

Commands (gh CLI, authenticated as stussysenik):

```
gh pr list --repo ParadevAI/paradev --state merged --limit 100 --json number,title,author,mergedAt,additions,deletions,changedFiles,labels
gh api "search/issues?q=repo:ParadevAI/paradev+is:pr+is:merged+merged:2026-07-20..2026-11-17&per_page=100&page=N&sort=created&order=desc"   # N=1..11, stopped at search cap 1000
gh api "search/issues?q=repo:ParadevAI/paradev+is:pr+is:merged+merged:2026-07-20..2026-10-07&per_page=100&page=N&sort=created&order=desc"       # N=1..3
gh api repos/ParadevAI/paradev/pulls/<n>                # author_association, mergeCommit (for all 100 scanned candidates)
gh pr view <n> --repo ParadevAI/paradev --json number,title,author,mergedAt,createdAt,additions,deletions,changedFiles,labels,mergeCommit,mergedBy,body,reviews,comments,statusCheckRollup   # 30 PRs
gh api repos/ParadevAI/paradev/commits/<mergeCommit>    # parents count + subject → squash confirmation (30/30)
gh api repos/ParadevAI/paradev/pulls/<n>/comments       # inline threads; read for 8102, 9000, 9169, 9221, 9439, 9502, 9503, 9506, 9612, 9651, 9699, 9829
gh api repos/ParadevAI/paradev/contents/CONTRIBUTING.md                       # base64 → read
gh api repos/ParadevAI/paradev/contents/.github/pull_request_template.md      # base64 → read
gh api orgs/ParadevAI/members                            # only public member: Kitenite
gh api rate_limit
```

Links (base https://github.com/ParadevAI/paradev):
- PRs: /pull/7837, /pull/7851, /pull/7860, /pull/7880, /pull/7902, /pull/7989, /pull/8009, /pull/8102, /pull/8244, /pull/8872, /pull/8894, /pull/8963, /pull/9000, /pull/9059, /pull/9169, /pull/9190, /pull/9194, /pull/9221, /pull/9439, /pull/9445, /pull/9488, /pull/9502, /pull/9503, /pull/9506, /pull/9605, /pull/9612, /pull/9638, /pull/9651, /pull/9699, /pull/9829
- Files: /blob/main/CONTRIBUTING.md, /blob/main/.github/pull_request_template.md, /blob/main/CLA.md
