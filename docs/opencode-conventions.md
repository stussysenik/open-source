# opencode contributor conventions

Distilled 2026-11-17 from the 30 most recent merged community PRs on
`anomalyco/opencode` (#64221–#64462, all merged 2026-11-16→17). Raw evidence
table at the end. Read before any claim, PR, or reply here.

Scope: `authorAssociation == CONTRIBUTOR` (GitHub's external-contributor class),
excluding bot-authored PRs where noted. The repo's `contributor` label matches
43/44 such PRs and appears on 0/56 member/collaborator PRs — it is a reliable
community marker, added by `.github/workflows/triage-contributor.yml`.

## Merge mechanics

- Base branch `dev` for all 30. Squash merge; commit subject is
  `<PR title> (#n)` (verified on #64462, #64435, #64341, #64221, #64160).
- Titles: `type(scope): summary`. Valid types are `feat`, `fix`, `docs`,
  `chore`, `refactor`, `test`; scopes optional. 29/30 valid — #64285 used
  `ci:`, which is off-spec despite merging.
- Branch names: at most three words, hyphens, no `feat/` or `fix/` prefix
  (root `AGENTS.md` § Branch Names).
- 27/30 merged by their own author. The other three went to Brendonovich
  (1), jlongster (1), MrMushrooooom (1). Community authors self-merge.
- 29/30 were branches inside `anomalyco/opencode`, not forks. Across the last
  100 merged PRs, only one was cross-repo (Hona, a maintainer). A cold fork PR
  is an off-pattern first contact here.

## Hard gates and soft checks

- `check-test`: affected packages, `unit (linux)`, build and e2e matrices —
  present on all 30. Zero FAILURE conclusions across the 30.
- `check`: `typecheck` on all 30. `check-nix`: `nix-eval` on all 30.
- `check-bot-scope`: passes every branch except `bot/nix-hashes`.
- `check-docs`: `docs build` when site/docs files move (11/30).
- `triage-pr-standards`: two soft checks. `check-standards` adds `needs:title`
  / `needs:issue`; `check-compliance` adds `needs:compliance`, posts a
  `<!-- issue-compliance -->` comment, and allows 72h to fix. Neither fails
  CI. #64221 merged carrying `needs:compliance`.
- `triage-contributor`: adds the `contributor` label on open.
- `triage-close-prs`: daily job closes PRs older than one month with fewer
  than two positive reactions. Claims go stale here.
- No CLA file in the repo root. No sign-off bot observed.

## PR body

- Template sections: `### Issue for this PR`, `### Type of change`,
  `### What does this PR do?`, `### How did you verify your code works?`,
  `### Screenshots / recordings`, `### Checklist`. 16/30 used the full set;
  use all of them anyway.
- Bug fixes, chores and tests must reference an issue (`Closes #123` or
  `Fixes #123`). Docs, refactor and feat PRs are exempt. The bot reads either
  the closingIssuesReferences or an issue number in the body section.
- The template says, in caps, that a large clearly AI-generated description
  may get the PR ignored or closed. CONTRIBUTING repeats it: long AI walls of
  text may be ignored, and flagged issues close after two hours. Keep it short
  and in our own words.
- UI changes need before/after screenshots or a recording. Several merged UI
  PRs state that the bot could not render the UI and relied on those shots.
- Tests run from the affected package, never the repo root. Read the matching
  `.opencode/skills` doc (`unit-tests`, `tui-tests`, `app-e2e-tests`,
  `component-tests`) before writing or changing a test. Also read
  `packages/app/e2e/AGENTS.md`: a test that cannot fail must not be kept, and
  computed CSS values are only valid when that measurement is the contract. A
  computed class value cannot prove a compositor paint fix.
- The bot re-reviews on every push (`:push:N` marker). Answer its points in a
  short PR comment, keep the diff minimal, and let the next push re-review.
- `gh pr edit` can fail on the Projects classic GraphQL deprecation and only
  print a warning. Use REST `gh api -X PATCH repos/{owner}/{repo}/pulls/{n} -F
  body=@file`, then re-read the body with `gh pr view --json body`.
- Canonical full check: `bun run check` from the repo root. Focused iteration:
  `bun typecheck` in the package. `typecheck:tsc` is the CI source of truth.

## Who reviews and how

- 52 reviews across 30 PRs: 48 by `opencodejr[bot]`, 3 human approvals, 1
  human comment. Every bot review has a body; 47 of 48 end in a re-review on
  push (`:push:N` marker). Human approvals are empty twice; the third is a
  one-paragraph summary.
- Median open-to-merge 0.2h (mean 1.5h, max 20.6h). The bot reviews in
  minutes and the author merges.
- The bot runs targeted tests and typechecks, reads the code, and states the
  result. It records what it could not verify: from #64462, "I didn't render
  the web UI myself and relied on the before/after screenshots in the
  description." From #64456, "I couldn't run the Projects sidebar here (no
  browser)".
- It always reports API impact, e.g. "Public API is unchanged (styling only)."
  Expect that line in the review, not in our PR body.
- It blocks on measured regressions, not style. #64341: raising a tool-summary
  cap hid a whole 30-tool namespace (30/30 → 21/30 rendered) and grew the
  catalog from 5,848 to 8,743 characters. The author added a 500-character
  cap; the bot re-ran, got 3/3 tools back, and cleared it. The inline comment
  carried the mechanism, the review body carried the measurements.
- Bot concerns resolve by new commits or by a bounded fix. It re-reviews on
  every push; do not argue in prose.

## Claim protocol

- CONTRIBUTING: "Want to take on an issue? Leave a comment and a maintainer
  may assign it unless it is already being worked on." A claim is a short
  factual comment, drafted by us and posted by the owner.
- UI and core product features need design review before implementation. Bug
  fixes and docs are the outsider lane: 1–3 files, under about 50 lines.
- Before implementing a feature, open a feature request and wait for design
  approval.
- Our target is #63541, pending the owner's claim comment.

## Raw evidence — 30 most recent merged community PRs

`b`/`h` = bot reviews / human reviews. `merged by` is `mergedBy.login`.

| PR | author | title | diff | files | merged by | reviews | body |
|---|---|---|---|---|---|---|---|
| #64456 | usrnk1 | feat(app): pin and mute sessions in the Projects sidebar | +700/-39 | 9 | usrnk1 | 1b/0h | partial |
| #64462 | usrnk1 | fix(session-ui): use flat muted dividers for timeline notices | +4/-8 | 2 | usrnk1 | 1b/0h | full |
| #64453 | usrnk1 | fix(session-ui): restore fading notice dividers in the new timeline | +5/-3 | 1 | usrnk1 | 1b/0h | full |
| #64452 | usrnk1 | fix(app): keep long prompts folded during session creation | +35/-10 | 3 | usrnk1 | 1b/0h | full |
| #64450 | usrnk1 | fix(app): keep Use main checkout on one line in the branch picker | +3/-1 | 1 | usrnk1 | 1b/0h | partial |
| #64443 | usrnk1 | fix(app): keep the browser pane live while resizing panels on macOS | +42/-6 | 2 | usrnk1 | 1b/0h | full |
| #64446 | usrnk1 | fix(session-ui): improve spacing for wrapped question descriptions | +2/-2 | 1 | usrnk1 | 1b/0h | full |
| #64440 | usrnk1 | fix(app): open settings on the first sidebar item by listing preferences first | +48/-31 | 2 | usrnk1 | 1b/0h | partial |
| #64441 | usrnk1 | feat(app): move long message folding to Timeline preferences | +203/-197 | 68 | usrnk1 | 1b/0h | full |
| #64435 | MrMushrooooom | docs(console): list Google as a ZDR exception | +3/-1 | 2 | MrMushrooooom | 1b/0h | partial |
| #64391 | MrMushrooooom | fix(site): feature the most-used Go models in the Go chart | +9/-12 | 1 | MrMushrooooom | 2b/0h | full |
| #64382 | app/opencode-agent | docs(go): raise GLM-5.3 limits to $100 / $200 / $105 | +3/-3 | 1 | MrMushrooooom | 1b/0h | partial |
| #64380 | app/opencode-agent | feat(app): render latex and math code fences as display math | +60/-3 | 4 | Brendonovich | 2b/1h | full |
| #64377 | MrMushrooooom | docs: MiMo-V2.6-Flash Free is no longer a privacy exception | +1/-2 | 1 | MrMushrooooom | 1b/0h | partial |
| #64373 | MrMushrooooom | fix(site): use the gateway id for DeepSeek V4.1 Flash in the Go chart | +3/-3 | 1 | MrMushrooooom | 1b/0h | partial |
| #64371 | MrMushrooooom | fix(site): drop deprecated MiMo V2.5 models from the Go chart | +0/-6 | 1 | MrMushrooooom | 1b/0h | partial |
| #64370 | MrMushrooooom | docs: drop deprecated MiMo V2.5 rows from Go retention table | +0/-2 | 1 | MrMushrooooom | 1b/0h | partial |
| #64346 | app/opencode-agent | test(cli): wait out Windows EBUSY when removing the ACP fixture root | +14/-3 | 1 | jlongster | 1b/0h | full |
| #64341 | jlongster | fix(core): raise the Code Mode tool summary limit to 500 characters | +4/-4 | 2 | jlongster | 2b/0h | full |
| #64251 | jlongster | fix(core): pin @opencode/pty 0.6.0 and use protocol 9 | +23/-43 | 10 | jlongster | 4b/1h | full |
| #64342 | app/opencode-agent | docs(console): move MiniMax M3.1 Flash Free to deprecated models | +24/-26 | 1 | MrMushrooooom | 1b/0h | partial |
| #64160 | kitlangton | feat(core): turn experimental schedules into automations | +7221/-5647 | 64 | kitlangton | 8b/0h | partial |
| #64310 | jlongster | fix(process-daemon): synchronize the controller-switch test with PTY input | +5/-5 | 1 | jlongster | 1b/0h | full |
| #64266 | jlongster | fix(process-daemon): reap shell commands at exit (protocol 9, release 0.6.0) | +296/-213 | 16 | jlongster | 1b/0h | full |
| #64285 | jlongster | ci(process-daemon): pin MSVC 14.51 and cache/prefetch Ghostty dependencies | +109/-4 | 3 | jlongster | 3b/1h | full |
| #64284 | jlongster | feat(core): move shell into Code Mode behind full_codemode | +43/-27 | 3 | jlongster | 2b/0h | full |
| #64281 | jlongster | feat(core): add the full_codemode feature flag, off unless opted in | +66/-41 | 9 | jlongster | 2b/0h | partial |
| #64288 | vaprdev | docs(go): explain how models share the usage allowance | +11/-8 | 1 | vaprdev | 1b/0h | full |
| #64243 | app/opencode-agent | fix(ai): drop reasoning details when the model declares another field | +97/-20 | 3 | MrMushrooooom | 1b/1h | partial |
| #64221 | app/opencodejr | test(app): use the locale's labels in the background activity alignment e2e | +20/-8 | 1 | jlongster | 2b/0h | partial |

Re-mine when this is older than 14 days, when a bot review contradicts it, or
when the gate workflows change.
