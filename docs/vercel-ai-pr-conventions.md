# vercel/ai PR conventions

What `vercel/ai` expects for a small community PR. Derived from primary
sources only: `CONTRIBUTING.md` @ `main`, `.github/pull_request_template.md`,
`.kodiak.toml`, `ci.yml`, and the 30 merged community PRs cited below. Read this
before a clone, code change, or PR in `vercel/ai`. Our own rules live in
`docs/process.md`; raw evidence lives in
`docs/research/2026-11-17-vercel-ai-merged-prs-raw.md`.

Shape and depth mirror `docs/typegpu-pr-conventions.md` and
`docs/storybook-pr-conventions.md`; every fact below is vercel/ai evidence.

Structural facts:

1. PR template sections: Background, Summary, Contributor Credit, End-to-End
   Verification, Checklist, Future Work, Related Issues
   (`.github/pull_request_template.md`). `## Contributor Credit` is used in
   only 7/30 merged bodies; `## Future Work` rarely.
2. No CLA/DCO check found. Neither `check-runs` on #24752 (57 checks) nor
   #24924 (50) carries a CLA/DCO job; code search found no `Signed-off-by`.
   The enforceable rule is the commit-signature gate below, not a DCO trailer.
   Absence of evidence is not proof no external CLA service exists.
3. No formal contributor AI-use policy found in `CONTRIBUTING.md`, the PR
   template, `.github/`, or repo root. `contributing/workflow-agent-compatibility.md`
   is SDK API design, not a contribution rule. One merged body (#24323)
   disclosed AI use voluntarily; nothing gates on it.
4. Merge is squash via Kodiak. `.kodiak.toml`: `method = "squash"`,
   `delete_branch_on_merge = true`, `[merge.message] include_pr_number = true`,
   `title = "pull_request_title"`, `body = "pull_request_body"`. Merged subjects
   are single-parent and end `(#NNNN)` (e.g. #24117 →
   `fix(xai): emit each streamed citation once (#24117)`). No merge or rebase
   merges seen in the sample.

## Hard gates (checked by the repo, not by taste)

1. **Every commit must be signed** — "Pull requests with unsigned commits
   cannot be merged" (`CONTRIBUTING.md`, repeated in the PR template checklist).
   This is the one gate that blocks us today: `commit.gpgsign` and
   `user.signingkey` are unset and `ssh-add -l` reports no identities. Configure
   SSH signing before any commit destined for `vercel/ai` (signing key
   `~/.ssh/id_ed25519.pub` is present). Not push-tested — enforcement was read
   from docs, not exercised.
2. **Patch changesets only** — "Please do not use minor or major changesets"
   (`CONTRIBUTING.md`). Add a patch changeset for code changes; `verify-changesets.yml`
   workflow exists.
3. **Toolchain**: pnpm v11, Node v22.13/v24/v26; Husky hooks. `pnpm changeset`
   to add a changeset; `ARTISANAL_MODE=1` skips hooks (`CONTRIBUTING.md`).
4. **Title format** `fix(package-name): description`, or `feat(...)`,
   `chore(...)` (`CONTRIBUTING.md`). The package name is the scope.
5. **CI checks** observed on merged #24752: `Test (22|24|26)`,
   `Test AI (22|24|26, 1/4–4/4)`, `Test Codemod`, `Test MCP (Windows)`,
   `Test Node Versions`, `Test RSC e2e`, `TypeScript`, `Lint & Format`,
   `Code Consistency`, `Build Packages`, `Bundle Size Check`, `Load Time Check`,
   `Docs Site`, `Socket Security: Project Report`, `Vercel Security Review`,
   `Release`. #24924 adds `Vercel Agent Review`, `Vercel Internal Security
   Review`, `Vercel Preview Comments`.
6. **Fork CI is degraded but not fatal.** `ci.yml` disables the remote Turborepo
   cache for forks (`head.repo.full_name != github.repository`). Fork preview
   deploys fail with `Authorization required to deploy.` (the `vercel[bot]`
   comment on #24752), yet the PR merged after a team member authorized.
   `assign-team-pull-request.yml` skips forks and bots. Expect noisy preview
   checks; they do not by themselves block merge.

## Title convention

1. Conventional-commit prefix + `(package-name)` scope + colon + lowercase
   description — `fix(package-name): description` (`CONTRIBUTING.md`).
   Prefixes across the 30: `fix` 19, `docs` 7, `feat` 4; no `chore`/`refactor`
   in the merged sample. Examples: `fix(xai): emit each streamed citation once`,
   `fix(provider/gateway): restore deprecated free_rows …`,
   `docs: describe the agent_step telemetry span` (no scope).
2. **No issue number in the title.** Kodiak appends `(#NNNN)` from the PR
   number. A hand-written `Fixes #N` belongs in the body, not the subject.
3. Description is lowercase sentence case, not Title Case.

## Body convention

1. Section presence across the 30 merged bodies (REST `body`):
   `## Background` 28/30, `## Summary` 29/30, `## End-to-End Verification`
   24/30, `## Checklist` 29/30, `## Contributor Credit` 7/30. A
   `Fixes|Closes|Resolves #N` closer appears in 17/30.
2. Accepted bodies are root-cause-first: what the code does wrong, with a
   concrete snippet, then what changed, then verification. Small examples:
   #24866 (+9/−1, root cause = TS2339 regression from #24539, merged 0.51 h),
   #24117 (+89/−178, duplicate citation events, 0.68 h),
   #24157 (+13/−1, repro with token deltas and before/after values, 26.3 h),
   #24309 (+13/−4, cites #14614 and the exact telemetry span shape).
3. Registrations and provider additions add a self-verification paragraph
   (#24353, #24323); maintainers re-run checks and list exact counts in
   approvals (#24924).
4. **Our house shape — brief and targeted.** Keep the body inside four
   sections, in this order, and drop nothing from them:
   `## Background`, `## Summary`, `## End-to-End Verification`, `## Checklist`.
   Do not expand into Contributor Credit / Future Work / Related Issues unless
   an owner asks. Keep each section short: Background = the root cause plus a
   `Fixes #N` closer; Summary = what changed; End-to-End Verification = the
   exact commands and pass counts, with red-first proof where possible;
   Checklist = the repo's required boxes (signed commits, tests, docs, patch
   changeset, self-review). This mirrors the accepted `## Background` /
   `## Summary` / `## End-to-End Verification` / `## Checklist` core and skips
   only the rarely used template sections.
5. A house rule to keep every PR body this short is proposed for `RULES.md`
   but not yet written — `RULES.md` is owner-edited and hands-off; add it only
   on an owner yes.

## Review dynamics and the AI reviewer

1. Merged-by over the 30: gr2m 9, aayush-kapoor 7, felixarntz 5, mrpdaemon 3,
   n1ckoates 3, dancer 2, bensabic 1. Three accounts (gr2m, aayush-kapoor,
   felixarntz) click merge on 21/30; the rest are area maintainers.
2. Human reviews are detailed and edge-focused. #24752: `mangeshraut712`
   COMMENTED with two uncovered edges, then `felixarntz` "LGTM!" APPROVED.
   #24630: `felixarntz` left three inline `suggestion` blocks on an `.mdx` file.
   #24924: `gr2m` APPROVED with the exact checks and test counts re-run.
3. `vercel[bot]` is the AI reviewer. Findings carry `VADE-*` and
   `OMNIAGENT-*` markers, a "Fix on Vercel" agent-task link,
   `VADE-RECOMMENDATION: FIX`, and `VADE-OUTCOME: ISSUE_RESOLVED`. It reviews
   community and Vercel-authored PRs alike (#24304). Authors answer in-thread
   with "Fixed in <sha>" and the bot posts an `OMNIAGENT-REVIEW-RESOLUTION`
   reply when the fix lands.
4. The bot catches real defects, not style. #24494: a docs example imported
   `instructions` from the uninstalled package name; resolved in `f1758d3`.
   #24352: omitted medium reasoning effort on Large 4 aliases; author split
   the capability set, bot resolved in `eeeb9a70`. Treat every finding as
   blocking until answered with a fix SHA.
5. **Turnaround median 32.8 h** over the 30; 2 PRs <1 h, 9 <24 h, none ≥7 d
   as a single duration. Slow tail is 100–140 h (#24195, #24151, #24555,
   #24539). Speed is real but review-driven, not automatic.

## Contribution scope — read before picking an issue

1. `CONTRIBUTING.md` discourages fixing others' issues verbatim: "We discourage
   opening pull requests to fix bug reports or implement feature requests
   authored by someone else." Exception: "a minimal reproduction, a failing
   test, or a focused example … adds useful context best expressed with code".
2. Welcomed without that caveat: docs/examples/typos, a failing test or
   reproduction, a small focused change clarifying an issue, and
   community-maintained examples, integrations, or provider implementations.
3. Only 4 open issues carry `pull request welcome`: #9613, #10006, #12680,
   #10257. All four already have open PRs (#9613 → #21616/#23512/#20773;
   #10006 → #21619/#14761; #12680 → #21621/#19913/#12703/#16958;
   #10257 → #10854). **Zero are unclaimed.** Their last real maintainer
   activity is 2025-10-17 / 2025-11-22; automated triage last touched them
   2026-07-02. ADR-001 lesson: the on-ramp label is not a reliable entry point,
   even in an active repo (12,713 merged PRs, `pushed_at` 2026-11-17).
4. Our recommended lane: a docs/example/typo fix or a failing test /
   reproduction that we author — both explicitly welcomed and free of the
   competing-PR problem. A literal issue-fix PR needs an owner scope decision
   first.

## What separates accepted from churn-prone

Accepted unchanged (inference from the 30):

1. Root cause first with a concrete bad snippet (#24866, #24117, #24157).
2. Title `fix(package): description`, no issue number in the subject.
3. The four-section body above, with a closer and exact verification counts.
4. Every `vercel[bot]` finding answered in-thread with a fix SHA (#24352,
   #24494, #24924).
5. Signed commits and a patch changeset. Size is not the gate: #25025 merged
   at +183/−174 across 152 files, #24555 at +685/−30.

Churn-prone / fatal:

1. Unsigned commits — the only explicitly non-mergeable state.
2. Fixing someone else's issue without the "useful context expressed in code"
   exception — discouraged by `CONTRIBUTING.md`.
3. Competing with an existing open PR on an on-ramp issue.
4. Ignoring an AI finding — they are defect reports, not style nits.
5. Minor/major changesets, or a missing changeset on a code change.

## Checklist for OUR first PR

1. Scope: owner-approved lane — docs/example/typo or our own failing test /
   reproduction; not an issue with an existing open PR.
2. Signing configured and verified locally before the first commit; commit
   subject `fix(package-name): description`, no `(#N)`.
3. Body inside exactly `## Background`, `## Summary`, `## End-to-End
   Verification`, `## Checklist`; `Fixes #N` closer in Background; exact
   commands and pass counts in End-to-End Verification.
4. Patch changeset added; pnpm v11 + Node 22.13/24/26; Husky hooks on.
5. Reproduce red first where possible, then green; report counts.
6. Run the relevant CI gates locally: `Test (22|24|26)`, `TypeScript`,
   `Lint & Format`, `Code Consistency`, `Build Packages`, `Bundle Size Check`,
   `verify-changesets`. Expect fork preview checks to fail on deploy
   authorization — not a blocker.
7. Enable "Allow edits from maintainers". Answer every `vercel[bot]` finding
   in-thread with a fix SHA.
8. Owner writes the PR message and authorizes push/PR. No push without that.

## Evidence and gaps

Mined 2026-11-17: 600 merged PRs in window, 73 non-bot `CONTRIBUTOR` PRs,
30 community PRs after excluding Vercel-affiliated accounts and the `ZYPX`
janitor. Full table, verbatim quotes, and per-source commands in
`docs/research/2026-11-17-vercel-ai-merged-prs-raw.md`. Judgment calls:
`mrpdaemon` has apparent write access (merged its own PRs, each approved by
another account first) and `ZYPX` is an automation account; both are flagged
in the raw file. Gaps: signing enforcement not push-tested, fork CI from one
workflow + one bot comment only, no closed-unmerged PRs or time-to-first-review
measured, no formal AI policy found. Author association was taken from REST
`author_association` — `gh pr list --json authorAssociation` fails here.
