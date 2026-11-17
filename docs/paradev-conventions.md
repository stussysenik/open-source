# Paradev upstream conventions

Canonical home for facts read from `ParadevAI/Paradev`. Read this before writing
any issue, PR title, PR body, or comment in that repo. Our own rules live in
`docs/process.md`; this file is what upstream expects.

Read order:

1. PR title and body shape.
2. CLA.
3. Checks.
4. Screenshots.
5. Merge authority.

## Issue conventions

1. Bug reports use `Summary`, `Steps to reproduce`, `Expected`, `Actual`,
   `Investigation`, `Suggested fix`, `Environment` — see #9271.
2. Anyone with a GitHub account can open an issue. The repo has 1305 open
   issues and no documented founder-priority rule.
3. `CONTRIBUTING.md`: bug fixes, docs, and small improvements go straight to a
   PR. New features or larger changes need an issue first. Questions go to
   Discord.
4. Maintainer signal is write access, not issue age or bot comments. `Kitenite`
   is the only public org member and authored + merged #6871, the Sessions
   version of our fix.
5. A `github-actions[bot]` triage comment is not maintainer approval.

## PR title

1. It becomes the squash-merge commit subject.
2. Use `type(scope): subject` — `fix(desktop): keep pinned sidebar independent`.
3. One concern per PR. Unrelated fix means a second PR.

## PR body

Two accepted shapes, both seen in merged PRs:

1. Contributor template (#9317): `## What & why`, `## How I tested it`,
   `## Checklist`.
2. Maintainer shape (#9822, #9807, #9815, #6871): `## Summary`,
   `## Why / Context`, `## Testing`, `## Risks / Rollout`.

The upstream checklist has exactly four items, copied from
`.github/pull_request_template.md`:

```
- [ ] PR title follows conventional commits (`type(scope): subject`)
- [ ] `bun run lint` and `bun run typecheck` pass (CI fails on lint warnings too)
- [ ] "Allow edits from maintainers" is checked on fork PRs
- [ ] I have signed the CLA (the bot asks on your first PR)
```

The checklist is not a gate. Paradev PR #9481 leaves the CLA box unticked while
CLA Assistant passes.

`CONTRIBUTING.md` states the real upstream rule: "One change per PR." There is
no upstream "three files" rule. `one concern, three files` is our house ceiling
for #9271, defined in `issues/paradev/paradev-9271.md`; never present it as upstream
format.

Hard rules:

1. Link the issue in line one: `Fixes #9271`.
2. Human text runs 400–1500 chars on small fixes. Whole bodies reach 2k–9k
   because Cubic and CodeRabbit append generated release notes. Do not edit
   those bot blocks.
3. Upload before/after screenshots into the PR box. Do not commit them into a
   three-file fix.
4. Never claim a CLA, a check, or a screenshot you did not personally observe.
   #9821 claimed a signature from #9317 — a different account — and CLA
   Assistant failed.

## CLA

1. Bot asks on every first PR from an account.
2. Exact comment: `I have read the CLA Document and I hereby sign the CLA`.
3. One signature per account covers future PRs. Every commit author must be
   covered.
4. The signature is the owner's act. We draft it; we never post it.

## Checks

1. CLA Assistant — gating. Must be green.
2. CodeRabbit — review notes. Advisory.
3. cubic · AI code reviewer — advisory.
4. Repo CI: `bun run lint`, `bun run typecheck`, `bun run test`, plus
   `bun run check:i18n` only when strings changed.

Observed on #9821 at `240aca093`: CLA Assistant `failure`, CodeRabbit
`cancelled`, cubic `neutral`, zero review comments, zero requested reviewers.
No code finding to fix; the blocker was the missing CLA.

Our local gates: lint exit 0, typecheck 42/42, sidebar suite 218/218, targeted
test 12 pass. Full desktop suite has 51 failures on unmodified `main` too —
git fixtures fail at `git update-ref` status 129.

## Screenshots

1. `CONTRIBUTING.md` requires real clicks and input, not injected DOM state.
2. Launch with `RENDERER_REMOTE_DEBUG_PORT=<unused> bun dev`; confirm the CDP
   target URL matches this worktree's `DESKTOP_VITE_PORT` before attaching.
3. Capture with `Page.captureScreenshot` after driving the real UI.
4. Full workflow: `.agents/skills/cdp-verification/SKILL.md` in the fork.
5. Our pin was seeded in localStorage; the collapse click was real. Named gap
   against the upstream standard.

## Publishing and merge

1. Owner gates every push, PR creation, reopen, body edit, and reviewer reply.
   We draft text; the owner writes and posts it.
2. Auto-merge is maintainer-only and defaults off. It queues a merge after
   checks and approvals; it bypasses nothing.
3. The contributor never merges. A maintainer squash-merges using the PR title.
4. A closed PR cannot be deleted by a contributor. Closed is the clean state;
   it stays searchable. Do not delete the fork branch.
5. Reopening is `PATCH /repos/ParadevAI/Paradev/pulls/<n>` with `state: open`.
   We may set state only; the owner edits the body.
6. Check "Allow edits from maintainers" on fork PRs.

## Follow-up loop (reviewer feedback)

1. Read both streams: issue comments (`/issues/<n>/comments`) and inline review
   comments (`/pulls/<n>/comments`). Bots post in both.
2. Real defect → fix now. Preference → one-line reason, then defer.
3. Edit, run lint + typecheck + targeted test, commit.
4. Push to the PR **head** branch — only after the owner's explicit yes.
   #9821's head is fork `main`, not `fix/sidebar-pinned`. A push to the topic
   branch alone does not update this PR. For #9821, work on `main`.
5. CI reruns on the new commit. The owner posts a short factual reply in the
   thread; the agent drafts but never posts without a yes.
6. If closed, log the stated reason in `JOURNAL.md`. Do not reopen the same
   change without new evidence.

## Sources

1. `CONTRIBUTING.md` and `.github/pull_request_template.md` in upstream `main`.
2. Issues #9271, PRs #6871, #9317, #9821, #9807, #9822, #9815.
3. GitHub REST docs, "Update a pull request" — `state: open` reopens.
4. Read on 2026-11-16. Recheck before relying on anything time-sensitive.

## Evidence from merged community PRs (mined 2026-11-17)

30 most recent merged community PRs (CONTRIBUTOR, span 2026-09-25→2026-11-16;
raw report: `docs/research/2026-11-17-paradev-merged-prs-raw.md`). Merge
volume is high (~2500 in 120 days) but community merges are rare.

- **30/30 squash-merged**; commit subject = PR title + ` (#n)`.
- **23/30 merged with zero human review.** Bots triage (CodeRabbit/cubic/
  greptile-apps); 6/30 had human APPROVED, all from maintainers (Kitenite ×4,
  saddlepaddle ×2). One CHANGES_REQUESTED (saddlepaddle on #9651: "should be
  an API fix, not a CLI fallback") → author split the API fix into #9699,
  stacked, both merged same-day.
- **Median turnaround 13.2h**; approval → merge in minutes. No SLA; slow PRs
  sat with unanswered changes-requested.
- **Size is no blocker**: median +112/4 files; +10186 and +21798 merged.
- **Zero labels on all 30** — labels are not how this repo gates community PRs.
- **CI red is blocking**: saddlepaddle's review starts from CI failures
  ("The first two are why CI is red" — lint + `no-snapshot-fields-for-queries`).
  Fix CI before asking for review.
- **Maintainer reflexes**: Kitenite = verify tests fail-without/pass-with,
  approve. saddlepaddle = architecture fit (API vs CLI fallback), snapshot
  guards (`resolveGithubRepo` over allowlist), UX copy with parameters, exact
  copy implementation.
- **Author style that merges**: "Thanks for the reviews. Addressed in `<sha>`"
  + per-bot point-by-point fixes with file:line. Reasoned pushback does not
  block merge (#9439, #8102) — keep it short and data-backed. Stacked PRs are
  accepted when scope is the problem.
- **Screenshots strongly expected** (CONTRIBUTING: before/after for bug fixes;
  faster review); 9829 included "See difference." images, 9439 included 4.
- **Maintainers amend community branches in place** (8102) — hence
  "Allow edits from maintainers" materially speeds review.
- **CLA**: comment-sign once per account; `CLAAssistant` present on ~20/30
  merges since Oct 26 — 3 merged with it FAILURE (9169, 9502, 9503), cause
  unverified. Stay green anyway; we don't gamble on maintainer override.
- **Local dev** needs a Paradev workspace + `./.paradev/setup.local.sh` +
  `bun run dev`; no Neon/third-party credentials needed.
