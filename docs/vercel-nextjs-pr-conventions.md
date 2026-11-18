# vercel/next.js PR conventions

What `vercel/next.js` expects for a small community PR. Derived from primary
sources only: `contributing.md` @ `canary`, the `contributing/repository/*.md`
guides, `.github/pull_request_template.md`, `REVIEW.md`, `review/OWNERS`, and
the 28 merged outsider PRs plus 9 closed-unmerged PRs sampled in the raw file.
Read this before a clone, code change, or PR in `vercel/next.js`. Our own rules
live in `docs/process.md`; raw evidence lives in
`docs/research/2026-11-17-vercel-nextjs-merged-prs-raw.md`.

Shape and depth mirror `docs/vercel-ai-pr-conventions.md` and
`docs/typegpu-pr-conventions.md`; every fact below is next.js evidence.
`[F]` = verified via the cited source or command, `[I]` = our inference.

Structural facts:

1. Default branch is `canary`, not `main`. [F] 143,702 stars, 4,026 open issues,
   MIT, pushed 2026-11-17T22:09:47Z, not archived.
2. No CLA workflow and no CODEOWNERS entries (`.github/CODEOWNERS` is empty).
   [F] The playbook's "verify CLA" item resolves to "none" here. Absence of a
   workflow is not proof no external CLA service exists.
3. `review/OWNERS` names 17 maintainers. `vercel[bot]`, `nextjs-bot` and
   `github-actions[bot]` assist; `REVIEW.md` says bots comment, humans approve.
   [F]
4. Median open-to-merge is 231 h (~9.6 d) over the 28 merges; 8/28 under 24 h,
   13/28 under 7 d, 10/28 over 30 d, max 6969 h (~290 d). [F]
5. 17/28 touch ≤2 files. The two largest are #100357 (+307/−11, 12 files) and
   #100759 (+167/−10, 8 files). [F]

## Hard gates (checked by the repo, not by taste)

1. **Every commit must be signed** — GPG, SSH or S/MIME, GitHub-verified.
   `Signed-off-by` is not enough; unsigned commits are rejected by branch
   rules. [F] `sokra` blocked #99769 with "Commits must have verified
   signatures." Configure signing locally before the first commit. Enforcement
   was read from docs and observed blocks, not push-tested by us.
2. **Never rebase via GitHub's UI.** [F] #99906's UI rebase broke signatures;
   the maintainer could not push a local fix and re-landed it as #101147. If
   signatures break during review, expect the fix to land in a separate PR.
3. **No permission needed to work an issue**, but **new features need an
   accepted discussion first** (`contributing.md`). [F]
4. **Trivial PRs are likely closed** — typo, formatting, code style. The repo
   is more open to such changes under `docs/`. [F] #80507 and #89635 were
   closed as stale/already-corrected docs changes.
5. **Bug fix**: link "Related issues linked using `fixes #number`", add tests,
   add a helpful error link. **Feature**: accepted RFC/discussion, e2e tests,
   docs, telemetry. **Docs PRs**: run `pnpm prettier-fix`. [F]
6. **CI is gated for outsiders.** `nextjs-bot` posts "Allow CI Workflow Run"
   checkboxes that only a maintainer can enable (#88849, #80507, #89635).
   [F] A failing CI job can close the PR with no human comment (#101385).
7. **The description must be written by a human.** AI assistance is allowed,
   but an LLM-written description must end with `<!-- NEXT_JS_LLM -->`.
   [F] `contributing/repository/pull-request-descriptions.md`.

## Title convention

1. No title-format rule was found in the mined sources. Do not invent one.
   [F] The mine captured body shapes, review data and merge metadata, not a
   title pattern.
2. The hand-written issue link belongs in the body as `fixes #N`, not in the
   subject. [F] `contributing.md` lists it under bug-fix requirements.

## Body convention

1. Observed across the 28 bodies: `Fixes #n` 10/28, `Closes` 1/28, What/Why/How
   13/28, bullet lists 14/28, "test" mentioned 13/28, empty 1/28, screenshot
   0/28, repro link 1/28. `<!-- NEXT_JS_LLM -->` appears in #99769. [F]
2. No single body shape is mandatory in practice. The common denominator is a
   linked issue, a short explanation, and tests. [I] Screenshots are irrelevant
   here — no UI surface in the sample.
3. **Our house shape — brief and targeted.** Write the description by hand as
   What / Why / How, one line each. Put `fixes #<issue>` on its own line. Add
   one test note: what the added test covers. Omit screenshots. Append
   `<!-- NEXT_JS_LLM -->` only if an LLM wrote the description text. Stop
   there; do not expand into extra sections.
4. This body shape stays in this repo-specific doc. It does not go in
   `RULES.md`, which already carries brevity, clarity and one-sentence prose;
   the shape here is evidence a re-mine keeps current. [I]

## Review dynamics and the bots

1. Three bots, distinct roles. [F] `vercel[bot]` posts inline VADE suggestions
   (`<!-- VADE-CATEGORY: ... -->`, `<!-- VADE-RECOMMENDATION: FIX -->`) and later
   confirms when a commit applies them (#100357: production test must set
   `skipDeployment: true`; #95062: guard `res` before `'staleness' in res`).
   `nextjs-bot` posts CI-approval checkboxes. `github-actions[bot]` posts
   `## Tests Passed` / `## Stats skipped` with commit SHA and workflow link.
2. Humans approve. [F] APPROVEs in the sample come from `unstubbable`, `sokra`,
   `aurorascharff`, `eps1lon`, `timneutkens`. `REVIEW.md`: "Only approve PRs
   whose author is on the Next.js team ... For anyone else, comment but don't
   approve." The bot cannot be the approval path for an outsider PR.
3. Reviews are substantive, not rubber stamps. [F] On #100357 the reviewer
   asked to replace clock unit tests with a tagged-`fetch` e2e fixture covering
   both the memory cache and `cacheMaxMemorySize: 0`; the author revised and
   was approved next day. On #95062 `eps1lon` ran 5 APPROVED / 3
   CHANGES_REQUESTED over ~5 months, pushing toward root-cause fixes.
4. CI failure blocks progress. [F] #101385 closed with a `## Failing CI jobs`
   report and no human comment.
5. Budget 2–5 review rounds plus a signature check. [I] Fast merges (≤24 h)
   cluster around small, obviously-correct fixes merged by `icyJoseph`,
   `unstubbable` and `aurorascharff`; slow ones involve long CI/review loops or
   signature repair.

## Contribution scope — read before picking an issue

1. Labeled starter issues are stale. [F] `good first issue` has 11 open issues,
   all created 2020–2023; `help wanted` has 0. Do not treat labels as an
   on-ramp.
2. Repro-less issues are auto-closed. [F] `triaging.md`: missing or insufficient
   reproduction is auto-closed with an `invalid link` label; `please add a
   complete reproduction` closes after 2 days, `please verify canary` and
   `please simplify reproduction` after 14 days. The author of #100357 noted
   two earlier reports of the same bug were closed and locked for no repro
   link.
3. Closed PRs lock after 2 weeks of inactivity; several closed-unmerged PRs
   (#101004, #98573, #100841) had 0 comments and a `locked` label. [F]
4. Candidate issues as of 2026-11-17 — open, unclaimed, zero open PRs, public
   repro: [F]

   | Issue | Title (short) | Labels | Repro |
   |---|---|---|---|
   | #101970 | Partial prefetching adds a copy of the page for HTML-limited bots | Metadata, Performance | `n1ckoates/next-bot-runtime-prefetch-repro` |
   | #101955 | GoogleTagManager: `dataLayer` pushed after `gtm.js` | Script (next/script) | `Oskii2311/next-gtm-datalayer-order` |
   | #101100 | next/og leaves extra space after kerned words (satori 0.29 → 0.33) | Metadata | `ceolinwill/next-og-kerning-word-gap-repro` |
   | #101333 | Turbopack runs a module before an earlier sibling import with `import()` | Turbopack | `trackoor/nextjs-scope-hoisting-import-order` |
   | #101267 | Pages Router page in two bundles read during temporal dead zone | Pages Router | `timaMehro/nextjs-pages-async-module-tdz-repro` |
   | #101045 | Turbopack build 10–15× slower with an `export *` barrel | Turbopack | `miedzikd/next-16-4-turbopack-slow-build-note` |

5. Recommended first picks: #101955 and #101970 — contained component
   behavior, fresh issues, clear repros, no maintainer claim. [I] #101333 and
   #101267 are deeper runtime work. #101100 is the weakest: likely a satori
   dependency bump, and dependency changes are a `REVIEW.md` escalation
   trigger. [I]

## What separates accepted from churn-prone

Accepted (inference from the 28):

1. Small, obviously-correct diff — 17/28 touch ≤2 files. [F]
2. Every commit signed, with no UI rebase. [F]
3. A linked issue with a working public repro, plus tests. [F]
4. Human-written short description with `fixes #N`. [F]
5. Substantive answers to review requests — #100357 and #95062 were revised,
   not argued. [F]

Churn-prone / fatal:

1. Unsigned commits or a signature broken by GitHub-UI rebase — #99769,
   #99906 → #101147. [F]
2. Typo/format-only PRs, or features without an accepted discussion. [F]
3. An issue with no working repro, or an existing open PR already claiming it.
   [F]
4. Ignoring CI failure or going silent for two weeks — locked closure. [F]

## Checklist for OUR first PR

1. Scope: #101955, or an owner-named alternative. Re-verify open, unclaimed,
   zero open PRs and a live repro at pick time.
2. Signing configured and verified locally before the first commit; sign every
   commit; never rebase via GitHub's UI.
3. Body hand-written: What / Why / How, one line each; `fixes #<issue>` on its
   own line; one test note; no screenshots; `<!-- NEXT_JS_LLM -->` only if an
   LLM wrote the text.
4. Add a test; run the relevant local gate; confirm the issue's repro is live.
5. Enable "Allow edits from maintainers". Answer VADE findings with fix SHAs.
   Budget 2–5 review rounds and a maintainer enabling CI. A human owner must
   APPROVE.
6. No push, PR or issue post without the owner's explicit yes. Owner writes the
   PR message.

## Evidence and gaps

Mined 2026-11-17: 28 genuine outsider merges from a 700-PR window
(2026-09-30 → 2026-11-17) plus 9 closed-unmerged PRs; association
`CONTRIBUTOR`/`COLLABORATOR`, excluding bots, team handles and `review/OWNERS`.
Full table, verbatim quotes and per-source commands are in
`docs/research/2026-11-17-vercel-nextjs-merged-prs-raw.md`. Judgment call:
#99394 is a self-merge by `gnoff` (association CONTRIBUTOR, likely staff
despite the label) and is not a template. Gaps: signature gate not push-tested
by us; no title-format rule found in the mined sources; time-to-first-review
not measured; no CLA workflow found but that is not proof no external service
exists; author association taken from REST `author_association`.
