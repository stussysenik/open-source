# vercel/next.js first-contact conventions — raw evidence (2026-11-17)

Research only. Read-only `gh` calls against `vercel/next.js`; no GitHub state,
code, or other repo files changed. Active account `stussysenik`.
Local inputs read: `docs/research/2026-11-17-opencode-high-mergeability.md`,
`docs/research/2026-11-17-storybook-merged-prs-raw.md`, `AGENTS.md` (project delta).

**Facts are tagged [F] (verified via the cited command/URL); inferences [I].**

## Verdicts

1 PASS — `gh` authenticated, read-only calls work — `gh auth status`:
   `stussysenik`, active, scopes `gist, read:org, repo, workflow`.
2 PASS — repo is live and enormous — [F] 143,702 stars, 4,026 open issues,
   default branch `canary`, MIT, pushed 2026-11-17T22:09:47Z, not archived
   (`gh api repos/vercel/next.js --jq '{full_name,default_branch,stargazers_count,open_issues_count,license:.license.spdx_id,pushed_at,archived}'`).
3 PASS — first-time contributor gate identified — [F] signed commits required,
   no permission needed to work an issue, features need an accepted discussion
   first, human-written PR description, `fixes #number` link, tests
   (`contributing.md`, `.github/pull_request_template.md`).
4 FAIL — no CLA gate exists to clear — [F] no CLA workflow in `.github/workflows`;
   `gh search code 'CLA' --repo vercel/next.js` hits are all "class"/"CLAIM"
   substrings. The playbook's "verify CLA" item resolves to "none".
5 PASS — community lane is open and active — [F] 28 genuine outsider PRs merged
   in a 700-PR window (2026-09-30 → 2026-11-17); all 28 carry GitHub
   `authorAssociation=CONTRIBUTOR` and none is on the 17-handle `review/OWNERS`
   roster (details below).
6 PASS — review culture is human-approval + bot-assist — [F] `vercel[bot]` posts
   VADE inline `FIX` suggestions and `nextjs-bot` posts maintainer-only CI
   checkboxes, but the APPROVEs in the sample come from team members
   (`unstubbable`, `sokra`, `aurorascharff`, `eps1lon`, `timneutkens`).
7 FAIL — labeled starter issues are stale — [F] `good first issue` has 11 open
   issues, all created 2020–2023; `help wanted` has 0 open issues
   (`gh search issues --repo vercel/next.js --state open --label ...`).
8 PASS — viable candidate issues exist — [F] 6 recent open issues have a public
   reproduction link and no open PR referencing them (§5).
9 FAIL — the signing rule is the sharpest first-contact trap — [F] `sokra` blocked
   #99769 with "Commits must have verified signatures"; a maintainer's GitHub-UI
   rebase on #99906 broke signatures and the fix had to land as a new PR
   (#101147). See §4.

## 1. What a first-time contributor must clear [F]

Sources: `https://github.com/vercel/next.js/blob/canary/contributing.md`,
`.../contributing/repository/triaging.md`,
`.../contributing/repository/pull-request-descriptions.md`,
`.../.github/pull_request_template.md`, `.../REVIEW.md`, `.../review/OWNERS`,
`.../.github/CODEOWNERS` (empty), `.../.github/AGENTS.md`.
Fetched with `gh api 'repos/vercel/next.js/contents/<path>?ref=canary' --jq '.content' | base64 --decode`.

- **No permission to work an issue is needed.** "You do not need permission to
  work on an issue. For new **features**, open a discussion and get the proposal
  accepted first."
- **Trivial changes are likely closed.** "Trivial PRs such as typo fixes,
  formatting, or code style changes are likely to be closed. For the Next.js
  documentation (under `docs/`) we are more open to such changes." Matches the
  rejected-PR evidence in §4.
- **Signed commits are mandatory.** GPG, SSH or S/MIME, GitHub-verified;
  unsigned commits are rejected by branch rules; `Signed-off-by` is not enough.
- **PR description**: What? / Why? / How? "pull request descriptions from
  external contributors must be written by a human." AI assistance is allowed,
  but an LLM-written description must end with the HTML comment
  `<!-- NEXT_JS_LLM -->` (`pull-request-descriptions.md`).
- **Bug fix**: "Related issues linked using `fixes #number`", tests added,
  helpful error link. **Feature**: accepted RFC/discussion, e2e tests, docs,
  telemetry. Docs PRs: run `pnpm prettier-fix`.
- **CI is gated for outsiders**: `nextjs-bot` posts "Allow CI Workflow Run"
  checkboxes — "can only be enabled by a maintainer" (#88849, #80507, #89635).
- **Automated review policy** (`REVIEW.md`): "Only approve PRs whose author is
  on the Next.js team ... For anyone else, comment but don't approve." Default
  to approval; escalation triggers include public API/behavior changes, 600+
  implementation lines, dependency changes, React Flight internals, core data
  structures. "The agent never approves these; a human reviewer must."
  [I] The bot cannot be the approval path for an outsider PR — a human owner
  must approve, so reviewer availability is the real queue.
- **No CLA**, no CODEOWNERS entries. [I] Nothing to sign; the gate is signatures
  + human review, not legal paperwork.

## 2. The 28 merged outsider PRs [F]

Window: `gh search prs --repo vercel/next.js --merged --sort updated --order desc --limit 700 --json number,title,author,authorAssociation,createdAt,closedAt,body,url,labels`
→ 700 results; 50 `CONTRIBUTOR` + 50 `MEMBER` in the top 100. Filter: association
`CONTRIBUTOR`/`COLLABORATOR`, not `[bot]`, not in `review/OWNERS`, no
`created-by: *team` label, excluding known staff handles
(`kassens`, `gaearon`, `huozhi`, `shuding`, `ijjk`, `leerob`, `sokra`, …).
Details: `gh api repos/vercel/next.js/pulls/<n>` (additions, deletions, files,
commits, merged_by, merged_at). `h` = created→merged hours; `Δ` = changed files
and +/− lines.

| PR | author → merger | h | files (+/−) | commits |
|---|---|---|---|---|
| #101919 | 0badran → icyJoseph | 0 | 1 (+2/−2) | 1 |
| #98968 | adityareddy-dev → icyJoseph | 1224 | 2 (+23/−14) | 3 |
| #99769 | ShakilUrRehman21 → sokra | 798 | 2 (+35/−0) | 2 |
| #88849 | codeandcore → aurorascharff | 6969 | 1 (+1/−1) | 1 |
| #97462 | Rezakarimzadeh98 → aurorascharff | 1977 | 1 (+2/−2) | 1 |
| #100753 | robsimmons → aurorascharff | 288 | 1 (+1/−1) | 1 |
| #94327 | fediev → aurorascharff | 3809 | 1 (+1/−1) | 2 |
| #99375 | adityareddy-dev → aurorascharff | 962 | 2 (+2/−2) | 2 |
| #100960 | linyiru → unstubbable | 171 | 7 (+127/−16) | 1 |
| #99678 | shootaroo → mischnic | 705 | 1 (+0/−15) | 3 |
| #98867 | fireairforce → jimmyhmiller | 1092 | 2 (+88/−1) | 1 |
| #95062 | vctqs1 → eps1lon | 3194 | 5 (+33/−23) | 18 |
| #100759 | namtran1812 → unstubbable | 10 | 8 (+167/−10) | 1 |
| #100357 | skrabe → unstubbable | 231 | 12 (+307/−11) | 5 |
| #100673 | arnaud-coral → unstubbable | 64 | 5 (+93/−6) | 1 |
| #100622 | digasic → unstubbable | 8 | 5 (+90/−0) | 1 |
| #100562 | zydo → mischnic | 1 | 1 (+40/−30) | 3 |
| #100495 | koreahghg → unstubbable | 3 | 4 (+16/−1) | 1 |
| #100417 | deveshasawa28 → icyJoseph | 18 | 2 (+9/−8) | 3 |
| #100384 | tobiaslins → timneutkens | 4 | 7 (+98/−7) | 3 |
| #100003 | yousefdawood7 → icyJoseph | 83 | 1 (+12/−0) | 2 |
| #99924 | kxrn-gupta → icyJoseph | 130 | 3 (+3/−3) | 1 |
| #99542 | deveshasawa28 → icyJoseph | 311 | 2 (+4/−4) | 5 |
| #100084 | sabrinaluo → icyJoseph | 19 | 1 (+1/−1) | 1 |
| #96517 | leejpsd → icyJoseph | 1715 | 1 (+15/−5) | 1 |
| #92646 | mugi-uno → lukesandberg | 4437 | 1 (+22/−2) | 5 |
| #99743 | dxdc → sokra | 155 | 5 (+85/−0) | 2 |
| #99394 | gnoff → gnoff (self) | 37 | 6 (+135/−84) | 9 |

[F] Spread: min 0 h, median 231 h (~9.6 d), max 6969 h (~290 d).
8/28 merged within 24 h, 13/28 within 7 d, 10/28 took over 30 d.
17/28 touch ≤2 files; the two largest are #100357 (+307/−11, 12 files) and
#100759 (+167/−10, 8 files). #99394 is the only self-merge (gnoff, association
CONTRIBUTOR — likely staff despite the label; do not treat as a template).

**Description shape** (from the 28 bodies): `Fixes #n` 10/28, `Closes` 1/28,
What/Why/How 13/28, bullet lists 14/28, "test" mentioned 13/28, empty 1/28,
screenshot 0/28, repro link 1/28. `<!-- NEXT_JS_LLM -->` appears in #99769.
[I] No single body shape is mandatory in practice; a linked issue + a short
explanation + tests is the common denominator. Screenshots are irrelevant for
this repo (no UI surface in the sample).

## 3. Review culture [F]

Sources: `gh api repos/vercel/next.js/pulls/<n>/reviews`,
`gh api repos/vercel/next.js/issues/<n>/comments`,
`gh api repos/vercel/next.js/pulls/<n>/comments` for n ∈
{100960, 100357, 99769, 95062, 100753, 88849}.

- **Three bots, distinct roles.** `vercel[bot]` posts inline code suggestions
  tagged `<!-- VADE-CATEGORY: ... -->` / `<!-- VADE-RECOMMENDATION: FIX -->`
  and confirms in a later comment when "Commit X applied the suggested fix" —
  e.g. #100357 (production test must set `skipDeployment: true`) and #95062
  (guard `res` before `'staleness' in res`). `nextjs-bot` posts CI-approval
  checkboxes. `github-actions[bot]` posts `## Tests Passed` / `## Stats skipped`
  with commit SHA and workflow link.
- **Humans approve.** #100960 (unstubbable, APPROVED), #99769 (sokra),
  #100753 and #88849 (aurorascharff: "Thanks for your contribution!! ❤️"),
  #100357 (unstubbable after two COMMENTED rounds). Consistent with `REVIEW.md`:
  the bot comments, the owner approves.
- **Reviews are substantive, not rubber stamps.** On #100357 the reviewer asked
  to replace clock unit tests with a tagged-`fetch` e2e fixture covering both
  memory cache and `cacheMaxMemorySize: 0`; the author revised and the reviewer
  approved next day. On #95062 `eps1lon` ran 5 APPROVED / 3 CHANGES_REQUESTED
  over ~5 months, pushing toward root-cause fixes ("We can't add code for every
  broken 3rd party service. The contract is pretty clear"; prefer a content-type
  check over `try/catch`; make the call `async`).
- **CI failure blocks progress.** #101385 closed with a `## Failing CI jobs`
  report and no human comment. #95062 shows repeated author nudges
  ("anything I can do?", "could you have a look into that CI failure job") while
  the reviewer iterated.
- [I] Expect a first PR to need 2–5 review rounds plus a signed-commit check.
  Fast merges (≤24 h) cluster around small, obviously-correct fixes merged by
  `icyJoseph`, `unstubbable` or `aurorascharff`; slow ones involve long CI/review
  loops or signature repair.

## 4. Rejection signals [F]

Sample: `gh search prs --repo vercel/next.js 'is:unmerged' --state closed --sort updated --order desc --limit 300`,
filtered to `CONTRIBUTOR`, non-bot, non-team; then
`gh api repos/vercel/next.js/issues/<n>` and `/comments` for n ∈
{80507, 89635, 101385, 101004, 99906, 98573, 101484, 100841, 88849}.

- **Docs fixes go stale.** #80507 ("docs: fix typo") — aurorascharff: "The
  Partial Prerendering chapter has since been replaced ... Closing this PR."
  #89635 — "The hostname option spacing and the empty table row have both been
  corrected in the current docs. Closing this as resolved."
- **Signed-commit repair can lose the PR.** #99906 — lubieowoce: "i rebased the
  branch via github's UI but forgot that this breaks commit signatures which
  are required, and i can't push to your fork ... Could you rebase locally ...
  Otherwise I'll land the adopted version in #101147", then "Fix landed in
  #101147". The contributor's PR was closed unmerged despite a valid fix.
- **Silent closures.** #101004, #98573, #100841 closed with 0 comments and a
  `locked` label. [I] Consistent with the triaging doc's automated closures and
  the "all closed PRs/issues locked after 2 weeks of inactivity" rule.
- **No-repro auto-close is real for issues**, not just PRs: triaging.md — "if
  the reproduction is missing or insufficient, the issue is automatically
  closed" with an `invalid link` label; `please add a complete reproduction`
  closes after 2 days, `please verify canary` and `please simplify reproduction`
  after 14 days. #100357's author notes two earlier reports of the same bug
  were "closed and locked for having no repro link".
- **CI checkbox**: PRs from outsiders wait for a maintainer to enable CI
  (#88849, #80507, #89635).
- [I] A first-contact PR should therefore: link an issue with a working repro,
  avoid typo-only changes, sign every commit locally, and expect the fix to be
  re-landed by a maintainer if signatures break during review.

## 5. Candidate open issues [F]

Method: `gh search issues --repo vercel/next.js --state open --sort created --order desc --limit 100 --json number,title,createdAt,updatedAt,labels,url,commentsCount,isPullRequest`,
then per-issue `gh api repos/vercel/next.js/issues/<n> --jq '.body'` for a
reproduction link, and `gh search prs --repo vercel/next.js --state open <n>`
for an existing PR. All six below are open, have a public reproduction, and
have **zero** open PRs referencing them as of 2026-11-17.

| Issue | Title (short) | Labels | Repro | Comments |
|---|---|---|---|---|
| #101970 | Partial prefetching adds a copy of the page for HTML-limited bots | Metadata, Performance | `n1ckoates/next-bot-runtime-prefetch-repro` | 0 |
| #101955 | GoogleTagManager: `dataLayer` pushed after `gtm.js` | Script (next/script) | `Oskii2311/next-gtm-datalayer-order` | 0 |
| #101100 | next/og leaves extra space after kerned words (satori 0.29 → 0.33) | Metadata | `ceolinwill/next-og-kerning-word-gap-repro` | 1 |
| #101333 | Turbopack runs a module before an earlier sibling import with `import()` | Turbopack | `trackoor/nextjs-scope-hoisting-import-order` | 0 |
| #101267 | Pages Router page in two bundles read during temporal dead zone | Pages Router | `timaMehro/nextjs-pages-async-module-tdz-repro` | 1 |
| #101045 | Turbopack build 10–15× slower with an `export *` barrel | Turbopack | `miedzikd/next-16-4-turbopack-slow-build-note` | 2 |

Excluded as already claimed: #101884 (#101892), #101599 (#101600),
#101590 (#101643/#101628/#101703), #101562 (#101563), #101036 (#101041),
#101842, #101812, #101805, #101720, #101491, #101384, #101335, #101331,
#101263. [I] #101100 is likely a dependency bump to satori 0.33 — dependency
changes are an `REVIEW.md` escalation trigger, so it is the weakest first pick.
[I] #101955 and #101970 are the best first-contact shapes: contained component
behavior, fresh issues, clear repros, no maintainer claim.

## Implications for our campaign

- Enter through a recent issue with a working public repro; the repo auto-closes
  repro-less issues and reviewers cite that history (#100357).
- Sign every commit with a GitHub-verified GPG/SSH/S/MIME key before pushing.
  Never rebase via GitHub's UI — #99906 shows the fix being re-landed by a
  maintainer instead.
- Write the PR description by hand (What/Why/How), include `fixes #<issue>`,
  add a test, and append `<!-- NEXT_JS_LLM -->` only if an LLM wrote the text.
- Expect the bot to comment but not approve; a human owner must APPROVE. Budget
  for 2–5 review rounds and a maintainer enabling CI.
- Avoid typo/format-only PRs and features without an accepted discussion.
- Pick #101955 or #101970 for a first PR; #101333/#101267 are deeper runtime
  work and #101100 trades a small diff for a dependency-change escalation.

**Summary**

1. Output: `docs/research/2026-11-17-vercel-nextjs-merged-prs-raw.md`.
2. PRs sampled: 28 outsider merges (from a 700-PR window) + 9 closed-unmerged.
3. Conventions: signed commits, human-written `fixes #n` + tests, bot comments
   but humans approve, small diffs, median ~9.6 days to merge.
4. Biggest risk: signature/CI gating — an invalid signature or bot-only review
   stalls the PR, and a maintainer may re-land the fix in a separate PR.
5. Candidate issues: 6 (best: #101955, #101970).
