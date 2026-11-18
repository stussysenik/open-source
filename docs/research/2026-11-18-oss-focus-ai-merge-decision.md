# OSS focus decision — AI-agent merge probability (2026-11-18)

Verdict: OpenCV is the best focus for AI-assisted contribution with the highest
observed merge probability. Expo is second, with explicit rules and a stronger
fit to this machine's stack. Flutter is third. google/heir is a hard no.

No PR was opened, no fork created, and no target repo was cloned in this
session. All data came from the GitHub API and the repos' own contribution
docs. Snapshot date: 2026-11-18.

## Measured comparison

| Repo | Clone size (API KB) | Open issues | AI policy in docs | Observed AI-merge signal | External one-offs |
|---|---|---|---|---|---|
| opencv/opencv | 572,335 (~559 MB) | 2,987 | none in CONTRIBUTING.md | 15/100 merged PRs self-mark `🤖🤖🤖`, 9 distinct authors | — |
| expo/expo | 3,890,378 (~3.7 GB) | 1,075 | explicit, in CONTRIBUTING.md + AGENTS.md | 7/100 AI-titled, mostly docs *about* agent prompts, not AI-authored code | 9/60 merged |
| angular/angular | 674,640 (~659 MB) | 959 | AGENTS.md `trigger: always_on`, no restriction | 0/100 AI-titled | 5/40 merged |
| flutter/flutter | 470,178 (~459 MB) | 13,613 | dedicated CONTRIBUTING.ai.md, strict | 0/100 AI-titled | 5/60 merged |
| google/heir | — | — | rejects AI work from new contributors on good first issues | — | — |

Evidence for the automation share in Flutter: of the last 60 merged PRs,
25 were `engine-flutter-autoroll`, 5 `flutteractionsbot`, 2
`flutter-pub-roller-bot` — 32/60 = 53%. The remaining recurring authors are
team handles. Expo's last 60 had 4 `expo-bot` merges (7%).

Expo's documented on-ramp is the `Issue accepted` label: 12 open at snapshot.
The labels `good first task`, `help wanted` and `hacktoberfest-accepted` all
had zero open issues. OpenCV, Flutter and Angular had zero `good first issue`
issues open.

## AI policy — exact rules

### Flutter — `CONTRIBUTING.ai.md`

- CLA: all submissions to Google Open Source projects need Google's CLA.
  Coding assistance is allowed; the submission must be the contributor's
  original creation.
- Philosophy: focus on behaviors, not tools. "Do not use AI to substitute for
  human discussion."
- Issues: no unsupervised agent posting triage comments; needs advance team
  approval. Edit AI-generated issue text down to readable, focused facts.
- PRs, three requirements: (1) review all AI-generated code before opening a
  non-draft PR and before requesting re-review; (2) understand and be able to
  discuss the code; (3) verify accuracy of AI-generated text in the PR
  description and review comments.
- Reviewer guidance: consider immediately closing PRs with red flags —
  template replaced by AI output with a missing checklist item, description
  that does not match the changes, claiming feedback was addressed when it
  was not.

### Expo — `CONTRIBUTING.md` § AI-assisted contributions and `AGENTS.md`

- "You can use AI tools and coding agents. The rules above do not change, and
  you are the author and responsible for the PR's accuracy."
- Understand every line. If you cannot explain the change in review without
  the tool, do not open the PR.
- Verify it yourself. Run the test plan. Confirm the repro fails before and
  passes after.
- One line in `How` naming the tool and what it did. No tool trailers, no
  `Co-Authored-By` for an agent or tool.
- Write issues and replies yourself. Edit an agent's draft down to the facts
  before posting.
- "Do not let an agent open issues or pull requests on its own. Do not point
  an agent at the whole repository to look for things to change."
- Keep only a few PRs open at a time.
- Human-reviewed before submission; do not open a PR if the human operator is
  unsure of the problem.
- Agent reads `CONTRIBUTING.md` then `AGENTS.md`; a closer `AGENTS.md` wins.
- External contributor forks the repo. `et` is the repo CLI (`direnv allow`
  once). Run `et check-packages <package>`. Write `.changeset/*.md` directly;
  never edit `CHANGELOG.md`.
- PR body headings: `Why`, `How`, `Test Plan`, `Screenshots`, `Checklist`.
- PR commit subject `[platform][api] Title`; PR title uses `[package]`.
- No Windows (use WSL). Do not bump native dependency versions.
- If nothing visible changes, `Screenshots` says `No UI change.`

### OpenCV — no written AI policy

No AI language in `CONTRIBUTING.md`. PR #30941 "Initial AGENTS.md for OpenCV"
(maintainer asmorkalov) was still OPEN at snapshot — formalizing agent work,
not banning it. The `AI-generated` label exists and the `🤖🤖🤖` title suffix
is a self-mark convention used by 9 distinct authors.

### Angular — `AGENTS.md`

`trigger: always_on`. Environment: pnpm, Bazel. Says "Use the `gh` CLI for
creating and managing pull requests." No stated AI restriction. Permissive by
silence; no measured evidence of AI-authored PRs merging.

### google/heir — hard no

`CONTRIBUTING.md`: unrecognized contributors' PRs, issues and comments that
appear AI-generated are forwarded to its AI policy. "We do not accept
AI-based solutions from new contributors on good first issues."

## Human intervention required — the division of labor

### Flutter

1. Human signs Google's CLA.
2. Human reviews every AI-written line before the PR leaves draft, and again
   before requesting re-review.
3. Human understands the code well enough to discuss it in review. Relaying
   the agent's words without understanding is explicitly called out as a
   failure mode.
4. Human verifies AI-written PR text and review comments.
5. Human keeps the PR template and fills every checklist item.
6. Human makes sure the description matches the diff.
7. Human answers the reviewer from their own understanding.
8. House rule: the agent never pushes or opens a PR without explicit owner
   authorization in that turn; the owner writes the PR message, agent drafts.

Net: agent researches, drafts and runs checks. Human reviews before,
understands, authorizes, posts, and answers review.

### Expo

1. Human opens the PR from a fork. Agent must not open it.
2. Human is sure of the problem themselves.
3. Human reproduces the bug first, then runs the same steps after the fix.
   Both command results go in `Test Plan`.
4. Human runs `et check-packages <package>`.
5. Human writes the `.changeset/*.md` file.
6. Human fills `Why`, `How`, `Test Plan`, `Screenshots`, `Checklist`, with
   `Fix #<n>` in `Why` and one tool-disclosure line in `How`.
7. Human writes review replies, edited down to facts.
8. Same house owner gate as above.

Net: same split as Flutter, plus a changeset and a stricter, written PR body.
Expo has the most paperwork but the rules are explicit.

## Candidate first tasks (unclaimed at snapshot)

- OpenCV #25904 — SimpleBlobDetector lacks documentation. `community help
  requested`, no open PR. Docs-only, no native build.
- Expo #52690 — exported API routes fail with `"type": "module"`. Labels:
  `Issue accepted`, `CLI`, `contributor: external`, `sdk-58`, `severity: low`,
  `expo-server`. Public repro, four commands, HTTP 200 expected vs 500 actual.
  No open PR. Pure JS, no simulator, `Screenshots` = `No UI change.`

Already claimed, not candidates: Expo #48024 (PR #48026), #44479 (PR #47992),
#43508 (unrelated PR #50526 match), Flutter #23423 (OpenCV side: PR #30845).

## Corrections recorded from this session

1. Label counts were the first filter. They were a weak proxy; both projects
   welcome contributions. Re-anchored on observed merge behavior.
2. OpenCV's `🤖` PR flood was first read as noise. It is the merge path for
   AI work — 15/100 with 9 distinct authors.
3. A first regex counted any "ai" substring (matching "maintain", "domain"),
   reporting Angular 26, Expo 12, Flutter 4. Word boundaries corrected these
   to 0, 7, 0.
4. "0/100 AI-titled merges" is not comparable to OpenCV's 15/100: only OpenCV
   uses a self-mark convention. Flutter and Expo do allow AI with rules; an
   earlier phrasing implied otherwise and was corrected.

## Commands used

`gh api repos/<repo>` for size/issues/default branch; `gh api repos/<repo>/labels`;
`gh api repos/<repo>/issues?labels=<encoded>`; `gh pr list -R <repo> --state merged
--limit 100 --json ...`; `gh pr view <n>`; `gh api repos/<repo>/contents/<file>`
piped to `base64 -d` for CONTRIBUTING.md, AGENTS.md, CONTRIBUTING.ai.md;
`gh pr list --state open --search <issue number>` for claim checks.
