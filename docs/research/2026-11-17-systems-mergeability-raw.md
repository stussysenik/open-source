# 2026-11-17 — Systems / compilers / creative-tools mergeability (raw)

Cluster: "LLVM and such" — compilers, languages, systems, creative/simulation tools.
Read-only GitHub research. `gh` authenticated as `stussysenik`
(scopes gist, read:org, repo, workflow). No clones, posts, or campaign-file edits.

## Method

Identical for every repo. Run date 2026-11-17.

Repo facts:

```sh
gh api repos/OWNER/REPO --jq '{full_name,stargazers_count,open_issues_count,archived,pushed_at,default_branch,license:.license.spdx_id}'
```

Merge latency (REST `author_association` only — `gh pr list --json authorAssociation`
fails in this environment):

```sh
gh api "repos/OWNER/REPO/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=$p" \
  --jq '.[] | select(.merged_at != null) | {n:.number,login:.user.login,aa:.author_association,c:.created_at,m:.merged_at}'
# p = 1,2,3
# keep ONLY aa == "CONTRIBUTOR"; exclude BOT/MEMBER/OWNER/COLLABORATOR/MANNEQUIN
# median hours, pct_under_24h via python3 statistics.median + (merged-created)/3600
```

Policy: `gh api repos/OWNER/REPO/contents/CONTRIBUTING.md --jq .content | base64 -d`,
plus PR templates under `.github/`, plus primary vendor docs via webfetch for LLVM.

### Method gaps (read before using the numbers)

- Sorting is by `updated desc`, not `merged desc`; recent update churn can pull in
  older PRs. Sample is "recently-updated closed PRs," not strictly "recently merged."
- `CONTRIBUTOR` is a GitHub association, not a first-timer flag. Established
  committers who lack write access to a given area are still `CONTRIBUTOR`.
  Verified on LLVM: several fast merges are self-merged reverts / NFC / typo
  fixes by regular committers (e.g. #243559, #243554, #243306, #143912,
  #243618 — `merged_by` equals the author in 4 of those 5). [I] The LLVM median
  therefore measures established-commiter trivial-land time, not a newcomer's
  first substantive review.
- One `forking-google-bazel-bot[bot]` PR carried `aa == "CONTRIBUTOR"` in the
  LLVM sample; the association filter, not a login filter, was used as specified.
- No distinction between reviewed and self-merged PRs; review *quality* is out of scope.
- late-2026 caveat: `3b1b/manim` last push 2026-09-09 (oldest in cluster); [I] likely
  lower maintainer attention irrespective of the latency number.

## Compact results

| repo | stars | n | median_h | pct_under_24h |
|---|---:|---:|---:|---:|
| llvm/llvm-project | 41,488 | 166 | 23.7 | 50% |
| ocaml/ocaml | 6,641 | 153 | 146.9 | 25% |
| go-gitea/gitea | 59,140 | 103 | 26.7 | 46% |
| django/django | 92,003 | 92 | 197.6 | 25% |
| 3b1b/manim | 96,625 | 107 | 358.1 | 21% |
| immich-app/immich | 119,468 | 85 | 6.8 | 80% |

All six are `archived: false`. Default branches: `main` (llvm, gitea, django, immich),
`trunk` (ocaml), `master` (manim). Licenses from API: LLVM `NOASSERTION` (docs say
Apache-2.0 WITH LLVM-exception), ocaml `NOASSERTION`, gitea MIT, django BSD-3-Clause,
manim MIT, immich AGPL-3.0. `open_issues_count`: llvm 42,701 / ocaml 739 /
gitea 2,169 / django 531 / manim 519 / immich 704. `pushed_at` (UTC): llvm,
ocaml, gitea, django, immich all 2026-11-17; manim 2026-09-09.

---

## llvm/llvm-project — headline repo of this cluster

Facts row: 41,488 stars | n=166 | median 23.7h | 50% under 24h.
AA distribution across 3 pages: CONTRIBUTOR 166, MEMBER 116, NONE 1.

**Merge latency — honest reading.** [I] LLVM has *fully migrated* code review to
GitHub PRs; the Phabricator era is over and RFCs now live on Discourse. So the
REST sample is real, but the headline speed is misleading for a newcomer: sampled
fast merges are reverts, `[bazel]` fixes, typo docs and NFC test additions,
frequently self-merged by people with commit access. Slow tail is real
(#210768 2844h clang-tidy check, #191506 5303h AMDGPU patch). A genuine
first-timer's substantive patch should be budgeted in **days-to-weeks**, not
hours. The 42,701 open issues are a huge but very noisy pool.

**Policy facts (cited).**
- `CONTRIBUTING.md` (root) is a 15-line pointer:
  `gh api repos/llvm/llvm-project/contents/CONTRIBUTING.md --jq .content | base64 -d`
  → "Contributing to LLVM" at https://llvm.org/docs/Contributing.html, LLVM
  Discourse forums, Discord, code of conduct. No CLA text in-repo.
- **No CLA / no copyright assignment.** https://llvm.org/docs/DeveloperPolicy.html
  §Copyright, License, and Patents: "The LLVM project does not collect copyright
  assignments"; contributions are licensed under Apache-2.0 with LLVM-exception,
  including a patent grant. [I] The "LLVM has a CLA/certification" premise is
  **false as of 2026-11-17**; the old Phabricator-era certification is gone.
  Same page requires a *public email* on GitHub commits (buildbot contact).
- **Review flow:** same page, "Communication Channels" — "We accept code
  contributions as GitHub Pull Requests"; Discourse is "successor to our former
  mailing lists" and is where RFCs are proposed. Big work → https://llvm.org/docs/RFCProcess.html
  and Discourse first. https://llvm.org/docs/Contributing.html "How to Submit a
  Patch": single commit on `origin/main`, include a small unit test, no merges,
  `git clang-format HEAD~1`, select 2-3 reviewers from `Maintainers.md`, ping after
  1 week, "Squash and merge".
- **Starter issues explicitly invited:** `good first issue` label on GitHub issues;
  comment on the issue to claim it; "MyFirstTypoFix" tutorial page exists.
  Automated greeting posted to PRs from new contributors (AI policy, below).
- **AI policy — strict human-in-the-loop.** https://llvm.org/docs/AIToolPolicy.html:
  contributors may use any tools but must read/review all generated code or text;
  label substantial tool use (e.g. `Assisted-by:` commit trailer); write PR
  descriptions themselves; **bans `@claude`-style autonomous agents and unattended
  review bots**; **AI tools forbidden on `good first issue`**; non-compliant PRs get
  an `extractive` label and can be locked. Violations get a canned change request.
- No PR template in `.github/` (listing: CODEOWNERS, actions, instructions,
  new-issues-labeler.yml, new-prs-labeler.yml, renovate.json, workflows).
- Toolchain: CMake build, `-DCMAKE_BUILD_TYPE=Debug` / `-DLLVM_ENABLE_ASSERTIONS=On`,
  LIT + FileCheck tests under `llvm/test`, `llvm-reduce` for repros, Buildkite
  premerge CI. Commit access path: 3 merged PRs then request with 2 supporters.

**Learning value.** Pure deep-systems/compiler skill. A small first PR — a libc++
doc typo or an InstCombine regression test — teaches the LIT/FileCheck harness,
`git clang-format`, `Maintainers.md`-driven reviewer selection, squash/linear
history and the buildbot feedback loop. [I] Almost zero FDE transfer; ML/AI only
if you aim at MLGO.

**Gaps.** Median dominated by established-committer trivial self-merges (see
Method gaps). No per-PR review-duration data; only created→merged.

---

## ocaml/ocaml

Facts row: 6,641 stars | n=153 | median 146.9h | 25% under 24h.
AA distribution: CONTRIBUTOR 153, MEMBER 89.

**Merge latency.** Slow but not hostile. Tail includes a 42,710h (~4.9 year)
PR — long-lived proposals do land here. [I] Explicit core-maintainer approval
requirement plus the RFC route explains the median.

**Policy facts (cited).**
- `CONTRIBUTING.md` at repo root (two-part guide) via
  `gh api repos/ocaml/ocaml/contents/CONTRIBUTING.md --jq .content | base64 -d`.
- **All changes must go through GitHub PRs**; fork, branch, PR. "A PR needs to
  get an explicit approval from one of the core maintainers in order to be merged."
  26 named maintainers listed. Check "Allow edits from maintainers" — failure
  "might significantly delay" an otherwise fine contribution.
- **RFC vs PR fork in the road:** open RFC at https://github.com/ocaml/RFCs for
  prototypes, under-discussed designs, or ecosystem-wide changes; PR route for
  mature/implementation-only changes. OCaml Language Committee can be invoked via
  the chair (@Octachron).
- **Tests mandatory:** "Whenever applicable, merge requests must come with tests
  exercising the affected features"; `testsuite/HACKING.adoc`.
- Style: no trailing whitespace, ≤80 cols, spaces only, ASCII only; check with
  `tools/check-typo`. Docs: `.mli` doc comments, `make html_doc`, manual under `manual/`.
- **Changelog is heavily ritualised:** `Changes` entry with `*`/`-` breakage label,
  issue/PR numbers sorted ascending, credits for code/review/reporter.
- Clean patch series: rebase on `trunk`, bisectable, self-contained commits,
  ≤80-col commit messages. No CLA/DCO/signed-commit requirement found. No in-repo
  PR template (`.github/` has only ISSUE_TEMPLATE and workflows). No AI policy found.

**Learning value.** Deep compiler/language-design skill. A small regression test or
doc fix teaches the OCaml testsuite harness, `.mli` documentation discipline, the
`Changes` changelog format, and — uniquely — the RFC-vs-PR scoping decision that
governs language evolution. [I] No FDE; no ML/AI.

**Gaps.** No DCO/CLA/AI statement found in the sources read; absence is an
observation, not a guarantee. No starter-issue invitation comparable to LLVM's.

---

## go-gitea/gitea

Facts row: 59,140 stars | n=103 | median 26.7h | 46% under 24h.
AA distribution: CONTRIBUTOR 103, MEMBER 119, COLLABORATOR 43, NONE 1.

**Merge latency.** Second-fastest "real" surface in the cluster and the best
balance of speed and a large contributor stream (103 sampled community PRs).

**Policy facts (cited).**
- `CONTRIBUTING.md` at root, split into `docs/*` topic files, via
  `gh api repos/go-gitea/gitea/contents/CONTRIBUTING.md --jq .content | base64 -d`.
- **AI policy — allowed with disclosure.** §AI Contribution Policy: AI assistance
  "welcome" but must be disclosed; review generated code closely; manually test
  and add tests; only use AI on work you can "explain, defend, and revise yourself";
  do not let AI write discussion replies. Maintainers may close PRs that hide AI use,
  look low-quality, or whose author cannot defend the change. "We welcome new
  contributors, but cannot sustain the effort of supporting contributors who
  primarily defer to AI."
- **DCO via PR act, not sign-off.** §Developer Certificate of Origin: "We consider
  the act of contributing to the code by submitting a Pull Request as the 'Sign off'
  or agreement to the certifications and terms of the DCO and MIT license. No
  further action is required." Optional `Signed-off-by:` via `git commit -s`.
- **Discuss before implementing.** §Discuss your design before the implementation:
  file/comment on an issue first; significant changes must go through a change
  proposal; "Pull requests should not be the place for architecture discussions."
- **Toolchain/commands:** `make fmt` before committing; `make lint` (or
  `make lint-backend` / `make lint-frontend`); `docs/testing.md` for unit,
  integration, e2e, migration tests; standard copyright header with SPDX MIT.
- **PR format is strict.** `.github/pull_request_template.md`: target `main`,
  Conventional Commits title `type(scope)!: subject` (types build/ci/chore/docs/
  feat/enhance/fix/perf/refactor/revert/style/test), link issues with
  `Fixes/Closes/Resolves #N` one per line, **before AND after screenshots for UI
  changes**, feature PRs need usage + testing description or they won't merge.
  PR title describes the *problem*, first comment summarises. `make fmt`, allow
  edits by maintainers. Every PR is squash-merged; don't rebase after review starts.
  Docs for features go to https://gitea.com/gitea/docs in a separate PR.

**Learning value.** Systems with a real FDE slice. A small `enhance(web):` UI fix
teaches the Go backend + frontend split, Conventional Commits, `make fmt`/lint,
before/after screenshot discipline and the merge-queue governance model. [I] Best
"systems repo with transferable design-engineering habits" in this cluster.

**Gaps.** No explicit `good first issue` invitation found in CONTRIBUTING.md.

---

## django/django

Facts row: 92,003 stars | n=92 | median 197.6h | 25% under 24h.
AA distribution: CONTRIBUTOR 92, MEMBER 49, NONE 3.

**User-linked PR:** #22300 — `Fixed #33682 -- Added example of matching order_by()
and distinct() on a relation.` by KhadeerBasha1232, **open**, created 2026-11-17.
Read-only check via `gh api repos/django/django/pulls/22300 --jq ...`. It is a
textbook Django-style PR: Trac ticket in the title and the `Fixed #NNNNN --`
convention. Not individually scored; general measurement used.

**Merge latency.** Slow by design; maintainer review plus mandatory Trac ticket
front-loads work. [I] Tail includes a 9,133h PR.

**Policy facts (cited).**
- `CONTRIBUTING.rst` at root (NOT `.md`) via
  `gh api repos/django/django/contents/CONTRIBUTING.rst --jq .content | base64 -d`:
  "**Warning: non-trivial pull requests (anything more than fixing a typo) without
  Trac tickets will be closed!**" Full guide at
  https://docs.djangoproject.com/en/dev/internals/contributing/. Django uses Trac
  (https://code.djangoproject.com/newticket) because GitHub lacks adequate tooling;
  without a ticket "it's unlikely that we'll notice your contribution."
- **PR template is the strictest AI gate in the cluster.**
  `.github/pull_request_template.md`: `ticket-XXXXX` (or `N/A - typo`);
  **"#### AI Assistance Disclosure (REQUIRED)"** with exactly one checkbox —
  "No AI tools were used" OR "If AI tools were used, I have disclosed which ones,
  and fully reviewed and verified their output"; "I have not requested, and will
  not request, an automated AI review for this PR." Also: commit message in past
  tense, mentions ticket, ends with a period; target `main`; tests, docs, release
  notes; UI changes need light *and* dark screenshots; "Has patch" flag in Trac.
- `.github/copilot-instructions.md` exists (read only; not fetched).
- Toolchain (from link targets): `docs/internals/contributing/writing-code/submitting-patches/`.
  No CLA/DCO/signed-off requirement found.

**Learning value.** Systems (web-framework internals) plus rigorous contribution
hygiene. A ticket-backed doc fix like #22300 teaches the Trac→PR bridge, the
past-tense commit convention, mandatory AI disclosure, and the tests/docs/release
notes checklist. [I] Great for learning *process discipline*; weak FDE (dark-mode
screenshots only) and no ML/AI.

**Gaps.** Only the root CONTRIBUTING.rst and PR template were read; the linked
`/en/dev/internals/contributing/` guide was not fetched, so build commands aren't
cited here.

---

## 3b1b/manim

Facts row: 96,625 stars | n=107 | median 358.1h | 21% under 24h.
AA distribution: CONTRIBUTOR 107, OWNER 107, NONE 9, COLLABORATOR 6.

**Merge latency.** Slowest in cluster; [I] consistent with the contributing guide's
own "reviews can take some time" and the 2026-09-09 last push. Note the OWNER count
equals CONTRIBUTOR count — 3b1b merges a large share himself, so throughput is
single-maintainer-bound.

**Policy facts (cited).**
- No root `CONTRIBUTING.md` (API 404). Guide is
  `docs/source/development/contributing.rst`: "Accept any contribution you make :)".
  Fork → PR → fill in the template; "We will check your pull request in detail
  (this usually takes a while, please be patient)". Bugs → issue with environment.
- **This is ManimGL**, the OpenGL/interactive fork used for 3Blue1Brown videos,
  not `ManimCommunity/manim`; the guide explicitly redirects broad community
  features, packaging and beginner docs to the community fork, which has "a larger
  contributor workflow and more active community review." [I] For advice on where
  an engineer should spend time, the community fork is the better engagement
  target; this repo is upstream-for-3b1b-needs.
- `.github/PULL_REQUEST_TEMPLATE.md`: Motivation, Proposed changes (bullet list),
  Test (code + result). No linked-issue requirement, no CLA, no DCO, no sign-off,
  no AI policy found.
- Docs build: `pip install -r docs/requirements.txt`, `cd docs && make html`.

**Learning value.** Creative/simulation (programmatic OpenGL animation for
explanatory math video), not FDE or ML/AI. A small scene or docs PR teaches the
ManimGL rendering pipeline and scene authoring. [I] High inspirational value, low
career-transfer value outside creative coding, and the slowest merge loop here.

**Gaps.** No CLA/AI/DCO statement anywhere read; absence observed, not proven global.
No starter-issue invitation in the guide.

---

## immich-app/immich

Facts row: 119,468 stars | n=85 | median 6.8h | 80% under 24h.
AA distribution: CONTRIBUTOR 85, MEMBER 141, COLLABORATOR 6.

**Merge latency.** Fastest and highest proportion under 24h in the cluster by a
wide margin. [I] Caveat: 141 MEMBER-authored PRs vs 85 CONTRIBUTOR — a large
core-team throughput may be keeping the queue hot, but community PRs still move
quickly with a large sample (85).

**Policy facts (cited).**
- `CONTRIBUTING.md` at root via
  `gh api repos/immich-app/immich/contents/CONTRIBUTING.md --jq .content | base64 -d`.
- **Starter issues explicit:** "discussions and issues with a `good-first-issue`
  label ... are always a good starting point." No assignment to new contributors
  ("we usually do not assign issues to new contributors"); reach out in Discord
  `#contributing` to avoid duplicate PRs.
- **LLM policy — strongest ban in cluster.** "We ask you not to open PRs generated
  with an LLM"; "Communication should be between humans"; LLM-written descriptions
  or comments "may be grounds for us to close a thread"; **LLMs must not be used to
  fix `good first issue` issues — "Using LLMs to fix issues labelled as 'good first
  issue' is forbidden, and those PRs will be closed automatically."** LLM translation
  of a PR description/title is allowed. Misrepresentation / contribution farming /
  repeated auto-close → maintainer block.
- **Feature freezes:** Sharing/Asset ownership and (external) libraries; feature PRs
  there get closed even if requested. Simple bug fixes exempt.
- **PR template** `.github/pull_request_template.md`: `Fixes #`, "How Has This Been
  Tested?", screenshots, checklist including "no unrelated changes", tests for new
  code, **"All code in `src/services/` uses repositories implementations for
  database calls, filesystem operations, etc."** and "All code in `src/repositories/`
  is pretty basic/simple and does not have any immich specific logic"; a final field
  "Please describe to which degree, if any, an LLM was used in creating this pull
  request."
- Focus rule: "A PR should do exactly one thing"; larger PRs → Discord first.
  Dev setup at https://docs.immich.app/developer/setup, devcontainers available.
- Non-code paths: Weblate translations, Immich Datasets, community support.

**Learning value.** FDE / full-stack TypeScript with unusually explicit architecture
guardrails. A small `good-first-issue` bug fix teaches the NestJS-style
services/repositories boundary that the PR template enforces, the test/screenshot
expectations, and a modern monorepo devcontainer setup. [I] Fastest feedback loop
here; the LLM ban means the work must be genuinely understood, which is exactly
why the learning value is high.

**Gaps.** No DCO/CLA/signed-commit requirement found. The 6.8h median is measured
on recently-updated PRs and may include fast trivial fixes; no per-PR classification.

---

## Cluster verdict (raw)

- Deterministic merge speed rank: immich 6.8h → llvm 23.7h → gitea 26.7h →
  ocaml 146.9h → django 197.6h → manim 358.1h.
- [I] Adjusted for *realistic newcomer throughput*: immich and gitea are the
  practical front-runners (fast, explicit starter paths, but immich bans LLM-written
  PRs and gitea demands disclosure + screenshots). Django and ocaml are slow but
  highly instructional process-wise. Manim is the weakest use of time: slowest,
  single-maintainer-bound, and the more active community surface lives in a fork.
- **LLVM approachability — direct answer:** yes for a *tiny* first PR, no for a
  substantive one on a first attempt. No CLA, a real `good first issue` pipeline,
  a new-contributor greeting bot, and 50% of sampled contributor PRs under 24h make
  the door open. But the fast median is dominated by regular committers self-merging
  reverts/NFC/typo changes; a newcomer's real patch faces 2-3 reviewer selection,
  mandatory tests, buildbot fallout and possible RFC/Discourse scoping. [I] Treat
  LLVM as a long-horizon systems investment, not a quick merge; use immich or gitea
  for the first PR and return to LLVM with a LIT/FileCheck regression test in hand.
