# LadybirdBrowser/ladybird — high-merge-issue triage (2026-11-24)

Read-only research. No clone, fork, push, PR, issue comment, or review reply; the
software-mansion triage was not touched. Primary sources only: authenticated
`gh api repos/LadybirdBrowser/ladybird/...`. Protocol: `docs/oss-playbook.md` §2
and `docs/process.md` § "Pre-contribution conventions gate". All numbers below
were re-verified against the live API on 2026-11-24 before writing.

## Verdict — NO-GO

There is no external contribution route, so issue merge probability is moot.
`CONTRIBUTING.md` states verbatim: "Ladybird is developed by a group of project
maintainers, who introduce all changes to the codebase. We do not accept pull
requests from non-maintainers and do not allow code change proposals through
any other route." A 287-PR merge mine found **zero non-bot external merges** —
every one of the 80 `NONE`-association merges was `ladybird-backport[bot]`.
Current open PRs: 60, of which the only three `NONE` authors are the same bot.
The policy is current, not stale: commit `168ecb2e` (2026-06-05,
"Everywhere: Update contribution guidelines") deleted the maintainer list and
the prior "You can contribute" wording, with body "We've closed down the public
PR route".

This machine also cannot build the product: `nasm`, Qt6 and `ninja` are all
absent on macOS arm64, against docs requiring Xcode 26+, Qt6.10+, C++23, Rust,
CMake 3.30+. Even with an owner-waived route, local verification is impossible.

Do not target Ladybird to "close a few more" issues. The shortlist below is
recorded only in case the policy is reversed or an owner explicitly waives it.

## Activity and community-merge table

| Signal | Value | Source |
|---|---|---|
| Default branch | `master` | repo meta |
| License | BSD-2-Clause | repo meta |
| `pushed_at` | `2026-11-24T00:48:16Z` | repo meta |
| Stars | 67,773 | repo meta |
| Open issues + PRs | 427 (60 PRs at re-check) | repo meta / PR list |
| Merged PRs mined | 287 across 3×100 closed-PR pages | merge mine |
| Last merge | `2026-11-24T00:42:54Z` | merge mine |
| Merges targeting `master` | 207 of 287 | merge mine |
| Daily merges 2026-11-18 → 23 | 35, 43, 53, 46, 43, 41 (+6 on Nov 24) | merge mine |

Merge cadence is high and genuine; access, not inactivity, is the blocker.

| Author association | Merged PRs | Reading |
|---|---|---|
| `MEMBER` | 167 | maintainers |
| `NONE` | 80 | **100% `ladybird-backport[bot]`** |
| `CONTRIBUTOR` | 27 | ex-maintainers with write access |
| `COLLABORATOR` | 13 | ex-maintainers with write access |

`CONTRIBUTOR` authors `Zaggy1024` and `trflynn89`, and `COLLABORATOR` `gmta`,
appear in the pre-2026-06 maintainer list removed by `168ecb2e` and self-merge
(e.g. `merged_by` equals author on #15424 and #15473). They are insiders, not a
community funnel. Sample review reflex on #15342 is repeated
`coderabbitai[bot]` inline review plus author replies; merged community-sounding
PRs are bot-reviewed and self-merged.

On-ramp lanes are empty: `help wanted` has **zero** open issues, and
`good first issue` returns HTTP 404. Rich labels exist (`css`, `networking`,
`media`, `ui`, `web compatibility`, `has repro`, `needs reduction`, `macos`,
`qt`) but none is a contributor invitation. `ISSUES.md` requires a reduced repro;
`GettingStartedContributing.md` routes involvement through Discord.
`Documentation/CodePolicy.md` § "On usage of AI and LLMs" permits assistance
only when it meets human standards and is not a substitute for understanding.

## Ranked shortlist — hypothetical, gated on a policy reversal

1. **#15512 — WebDriver Get Element Attribute returns empty string for missing
   attributes** (pick). Open, unassigned, 0 comments, no labels. Spec expects
   `null`. Body carries a full Python repro against bundled WebDriver on macOS
   AArch64 and a before/after table; the reporter claims a patched build on
   `0d6681b`. Self-contained behavior delta with a testable oracle and no design
   decision — the smallest honest fix in the pool.
2. **#15563 — WebSocket protocol always empty, GitLab Action Cable live updates
   disconnect** (runner-up). Open, unassigned, 0 comments, label `networking`.
   Body names the fix site: the `FIXME` at
   `Services/RequestServer/WebSocketImplCurl.cpp:70` and the IPC message at
   `Services/RequestServer/RequestClient.ipc:30` that is never sent. Narrow C++
   change with a concrete mechanism, at the cost of a heavier build/test loop.
3. #15529 — WebDriver Element Send Keys resets the caret in a focused text
   input. Open, unassigned, 0 comments, no labels. Clean WebDriver behavior bug
   but less diagnostic detail than #15512.

## Explicit rejects

- #15527 — already has open PR #15564 (`sideshowbarker`, `MEMBER`),
  "LibWeb: Reject a var() with a malformed name at parse time", `Fixes .../issues/15527`.
- #15516 — Flatpak packaging only; reporter has a workaround and related #15520 is merged.
- #15524 — maintainer `Zaggy1024` already engaged; fix needs a media data file.
- #15504, #15531 — GPU/Skia visual bugs needing a full browser build to verify.
- #15534 — Linux/Wayland hardware-specific; unverifiable on this host.
- #15514 — layout/table behavior needing a spec decision, not a mechanical fix.
- #15510, #15499 — feature/API additions, not issue-closing bug fixes.

## Evidence

```bash
gh auth status
gh api repos/LadybirdBrowser/ladybird/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/LadybirdBrowser/ladybird --jq '{default_branch,pushed_at,open_issues_count,license:.license.spdx_id,stargazers_count,size}'
gh api repos/LadybirdBrowser/ladybird/commits/168ecb2e --jq '{sha:.sha,date:.commit.author.date,msg:.commit.message}'

# merged association counts and NONE authorship (3 pages)
for p in 1 2 3; do gh api "repos/LadybirdBrowser/ladybird/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=$p" --jq '.[] | select(.merged_at != null) | .author_association'; done | sort | uniq -c
for p in 1 2 3; do gh api "repos/LadybirdBrowser/ladybird/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=$p" --jq '.[] | select(.merged_at != null and .author_association == "NONE") | .user.login'; done | sort | uniq -c

# open PRs and external authorship
gh api 'repos/LadybirdBrowser/ladybird/pulls?state=open&sort=created&direction=desc&per_page=100' --jq 'length'
gh api 'repos/LadybirdBrowser/ladybird/pulls?state=open&sort=created&direction=desc&per_page=100' --jq '.[] | select(.author_association=="NONE") | .user.login' | sort | uniq -c

# issue lanes and candidate state
gh api 'repos/LadybirdBrowser/ladybird/issues?state=open&labels=help%20wanted&per_page=100' --jq 'length'
gh api repos/LadybirdBrowser/ladybird/labels/good%20first%20issue       # 404
gh api 'search/issues?q=repo:LadybirdBrowser/ladybird+is:pr+is:open+15527'
for n in 15512 15563 15529; do gh api repos/LadybirdBrowser/ladybird/issues/$n --jq '"\(.state) \(.title) comments=\(.comments) assignee=\(.assignee.login // "none")"'; done

# policy and build gates
gh api repos/LadybirdBrowser/ladybird/contents/ISSUES.md --jq '.content' | base64 -d
gh api repos/LadybirdBrowser/ladybird/contents/Documentation/GettingStartedContributing.md --jq '.content' | base64 -d
gh api repos/LadybirdBrowser/ladybird/contents/Documentation/CodePolicy.md --jq '.content' | base64 -d
gh api repos/LadybirdBrowser/ladybird/contents/Documentation/BuildInstructionsLadybird.md --jq '.content' | base64 -d
command -v nasm || echo 'nasm: MISSING'
command -v ninja || echo 'ninja: MISSING'
command -v qmake6 || echo 'qmake6: MISSING'
```

## Gaps

- Open-PR and activity counts move during the session (60 at re-check vs 61
  earlier); the association conclusion does not, since the only `NONE` author is
  a bot at every observation.
- Branch protection / required checks were not queried; irrelevant given the
  hard no-external-PR policy.
- Candidate bodies were read verbatim, but no build or test run was possible, so
  the shortlist ranks by diagnosis quality and scope, not verified fixability.
- The policy-reversal branch is hypothetical; no owner waiver exists.
