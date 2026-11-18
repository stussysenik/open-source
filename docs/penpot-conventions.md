# penpot/penpot — outside-contributor PR conventions

Mined 2026-11-19 from live GitHub state (UTC). Research window: merged community PRs `2026-11-17T08:24:23Z` → `2026-11-18T22:18:29Z` (top 30 by `merged_at`).
Method: read-only `gh api` / `gh` CLI, authenticated as `stussysenik` (scopes `repo`, `workflow`, `read:org`, `gist`). No repo was cloned or modified; no PR, issue or comment opened; no install run. Source gaps are named where a file or check could not be read.

---

## 1. Exact written requirements

### 1.1 `CONTRIBUTING.md` (root; contents API)

- PR title format: `:emoji: Subject line` — imperative, capitalized, no trailing period, **≤ 80 chars**. Penpot squash-merges by default, so the PR title becomes the landed commit subject.
- Commit format: `:emoji: <subject>`, blank line, then a body wrapped at 80 chars. `Merge`, `Revert` and `Reapply` are exempt from the 80-char subject limit.
- Run `./scripts/check-commit` on every commit. CI runs the same script on every commit; it validates subject/body shape and rejects `Co-authored-by` lines whose name is an AI/bot.
- Allowed emojis documented in `CONTRIBUTING.md`: `:bug:`, `:sparkles:`, `:tada:`, `:recycle:`, `:lipstick:`, `:ambulance:`, `:books:`, `:construction:`, `:boom:`, `:wrench:`, `:zap:`, `:whale:`, `:paperclip:`, `:arrow_up:`, `:arrow_down:`, `:fire:`, `:globe_with_meridians:`, `:rocket:`. The workflow regex additionally permits `:rewind:` and `:construction_worker:`.
- Branch naming: recommended `issue-NNNN` or a short dash-separated name with **no slashes**. Not enforced, and the branch name does not survive squash.
- DCO is mandatory for code (docs are exempt): `Signed-off-by: Your Real Name <your.email@example.com>`, real name, must match the commit author. Use `git commit -s`. **No automated DCO check was found** — not in check-runs on sampled merged heads, not in `scripts/check-commit`. It is a written rule only (see §4.4).
- AI policy: _"We support the responsible use of AI tools"_ but human review is required. _"Submit AI-generated code without human review"_ is listed under **"What we won't accept."** Disclosure trailer: `AI-assisted-by: <bare-model-name>`. `Co-authored-by:` is for humans only.

### 1.2 `.github/PULL_REQUEST_TEMPLATE.md` (exact structure)

- `### Related Ticket` with the comment _"Reference the related GitHub/Taiga ticket."_
- `### Summary`
- `### Steps to reproduce ` (note the trailing space in the source heading)
- `### Checklist` — 7 boxes: correct target branch (`develop` by default); brief summary; detailed repro/verify steps; screenshots/videos if applicable; integration tests for bug fixes/features; refactor any modified SCSS; CI passes.
- Footer links `https://github.com/penpot/penpot/blob/develop/CONTRIBUTING.md`.
- There is a separate first-line convention for a regular merge request (no squash): `> **Merge:** do not squash; each commit is self-contained.` (from `.serena/memories/workflow/creating-prs.md`).

### 1.3 Serena workflow memories (`.serena/memories/workflow/`)

- `creating-prs.md`: default branch is `develop` but many PRs target `staging`; confirm the target. Link the issue explicitly with `python3 scripts/gh.py link-issue <ISSUE_NUMBER> <PR_NUMBER>` — **do not rely on a body keyword** for the link. Use `Closes #NNNN`, `Relates to #NNNN`, `Taiga #NNNN` in the body.
- `creating-commits.md`: follow the `:emoji:` commit format above; run `./scripts/check-commit` before pushing.

### 1.4 Target-branch detection and gating workflows (`.github/`)

- `scripts/detect-target-branch` outputs either `staging` or `develop`.
- `.github/workflows/commit-checker.yml` — runs `./scripts/check-commit` on every commit.
- `.github/workflows/require-milestone.yml` — a non-draft PR must carry a milestone.
- `.github/workflows/require-milestone-linked-issues.yml` — every issue a PR closes must carry a milestone.
- `.github/workflows/auto-label.yml` — applies `needs triage` to **new issues and PRs**, then removes/replaces on triage. Its presence on a merged PR is not a rejection signal.
- `.github/config.yml` + `scripts/check-commit` — enforce the AI/bot attribution rules in §1.1.
- `GET /repos/penpot/penpot/branches/develop/protection` returned **404** — no classic branch protection on `develop`. Enforcement is milestone + commit-check + maintainer review, not a configured required-check list.

### 1.5 Code of conduct

- `CODE_OF_CONDUCT.md` in the repo is only a pointer to `https://help.penpot.app/contributing-guide/coc/`.
- **Source gap:** the full CoC text lives off-repo and was not fetched; no CoC claims are made beyond the pointer.

---

## 2. Evidence from the 30 most recently merged community PRs

Filter: `author_association == "CONTRIBUTOR"` (all 30), `user.type == "User"`, not a bot. Across the first 100 closed PRs, 69 were merged community PRs (68 `CONTRIBUTOR` + 1 `NONE`); bots, `MEMBER`/`COLLABORATOR` staff and `NONE` non-contributors were excluded from the 30.

### 2.1 Title shapes

- `:emoji:` prefix on **30/30**. Emoji mix: `:bug:` 12, `:wrench:` 7, `:sparkles:` 6, `:recycle:` 2, `:zap:` 1, `:arrow_up:` 1, `:fire:` 1.
- Subject line is imperative and capitalized, no trailing period, well under 80 chars. Representative: _":zap: Stop resending deleted component objects on every touch"_, _":bug: Fix shared files 500 on shapes with invalid child ids"_, _":wrench: Require milestone in PRs"_.
- Squash is the default merge method; the PR title becomes the commit subject.

### 2.2 Body shapes

| Feature | Count / 30 |
|---|---|
| `## What` | 20 |
| `## Why` | 20 |
| `## How` | 19 |
| Template header `### Related Ticket` | 5 |
| `Closes #N` | 16 |
| Any `#` issue ref | 25 |
| AI disclosure (note/`AI-assisted-by`) | 19 |
| Explicit `AI-assisted-by:` trailer | 12 |

- Mean body length **1,616 chars**, median ~1,270, range 163–9,082. The dominant real body is `## What` → `## Why` → `## How`, with issue refs and an AI note — **not** the template headings.
- Verbatim measured-result style from #12308: _"In a measured swap those repeated maps filled 94% of a 6.3 MB request ... The same swap on that file now sends 382 KB."_ Numbers over adjectives.
- AI disclosure forms observed: `**Note:** This PR was created with AI assistance.` (majority) and the trailer `AI-assisted-by: space-bunny` / `AI-assisted-by: claude-opus-5-5` (#12528, #13120).

### 2.3 Base branch and labels

- Base: `staging` **15**, `develop` **13**, `staging-2.19.x` **1** (`#13144`, a dependency bump), `iop-vc-preview` **1** (`#12939`).
- This confirms the Serena note: `develop` is the documented default, but `staging` is the observed majority for bug-fix/fix work. Confirm the target rather than assuming.
- Labels: `WG adoption` 10, `no issue required` 6, `needs triage` 4 (`auto-label.yml` artifact), `no changelog` 3, `IOP render` 3, plus one-off `IOP variants`, `IOP components`, `IOP plugins`, `IOP nitrate`, `no qa`, `regression`, `team infra`, `community contribution`, `breaking change`.

### 2.4 Sampled PRs (number · login · base · title)

| PR | login | base | title |
|---|---|---|---|
| 12308 | niwinz | develop | :zap: Stop resending deleted component objects on every touch |
| 13153 | sancfc | develop | :sparkles: Route completed issues by QA requirement |
| 12957 | pabloalba | staging | :sparkles: Add migrations to sanitize variant properties and align component names |
| 13152 | yamila-moreno | develop | :wrench: Add PRs to status tech-review |
| 12528 | EvaMarco | staging | :bug: Fix shared files 500 on shapes with invalid child ids |
| 13115 | EvaMarco | develop | :wrench: Test the direction of the move shortcuts |
| 13120 | EvaMarco | staging | :bug: Show the date of a restored autosaved version in the restore notice |
| 13144 | niwinz | staging-2.19.x | :arrow_up: Update the system dependencies of the devenv and the images |
| 13129 | yamila-moreno | develop | :wrench: Require milestone in PRs |
| 13132 | alvorithm | staging | :bug: Stop camelCase svg attributes from breaking files |
| 13126 | yamila-moreno | develop | :wrench: Improve issue templates |
| 13130 | alvorithm | staging | :bug: Drop map-valued svg attrs when migrating legacy files |
| 12708 | EvaMarco | develop | :recycle: Give the team hero and recovery page links a real href |
| 12705 | EvaMarco | develop | :recycle: Give the team page section links a real href |
| 13133 | yamila-moreno | develop | :wrench: Require milestone to issues linked to a PR |
| 13027 | pabloalba | staging | :bug: Make execute_code wait for save before success |
| 12939 | elhombretecla | iop-vc-preview | :sparkles: Add review mode, review comments and tasks to design reviews |
| 13131 | yamila-moreno | develop | :wrench: Manage renovate PRs |
| 13125 | elenatorro | staging | :bug: Fix duplicated suffix on single-file WASM exports |
| 13100 | belen-albeza | staging | :bug: Fix UX error handling (wasm) |
| 13114 | belen-albeza | staging | :wrench: Set as default the flag to enable html paste in v3 |
| 13099 | niwinz | staging | :sparkles: Add pgjdbc prepared statement cache settings |
| 13097 | pabloalba | staging | :bug: Keep text mounted until its measurement settles |
| 12453 | elhombretecla | develop | :sparkles: Add scale options panel to the right sidebar |
| 12969 | rayen-khammar | develop | :bug: Reap zombie Chromium processes in the exporter container |
| 12947 | niwinz | staging | :fire: Remove the unused SQLite-based binfile v2 format |
| 13106 | cocotime | staging | :bug: Fix create team inside organization |
| 13068 | rawsun007 | develop | :bug: Fix swapped Move left and Move right shortcuts |
| 13045 | pabloalba | staging | :bug: Fix duplicate-file crash on nil keys in deleted component objects |
| 13102 | niwinz | staging | :sparkles: Make legacy-db file data read-only |

---

## 3. Verbatim review threads and closed-unmerged PRs

### 3.1 Review threads on merged PRs

- #12308 (1 thread, 1 unresolved at merge) — `hirunatan` on an obsolete annotation; `niwinz`: _"Reworded... Fixed in the first commit of the branch."_
- #12957 (4 threads, all resolved) — `hirunatan`: _"This function should have a docstring explaining its intent. Perhaps it also have unit tests specific for it"_.
- #12528 (2 threads, 1 unresolved) — `niwinz`: _"I'm not clearly understand this change"_ and _"not uuid but string uuid can be fixed by coercing them, maybe it is a better aproach"_ — a request to coerce types, not just rename them.
- #13099 (6 threads, all resolved) — `superaxial`/`alvorithm` findings; `niwinz` replied _"fixed"_ to all six.
- #13102 (1 thread, resolved) — _"Is this accurate? , shouldn't we say the data moved to file_data"_ → _"fixed"_.
- #12939 (**12 threads, all 12 unresolved at merge**) — `alvorithm` left many review comments; reviewer explicitly _"I won't block on it. I'll fix it right after the merge, with a test."_ Unresolved threads **are** acceptable only when the reviewer names them non-blocking and commits to a follow-up.

### 3.2 Closed-unmerged PRs (kills)

- #12846 — `niwinz`: _"This requires an issue and should target `staging-2.19.x`"_. Closed for no owning issue + wrong target branch.
- #12765 — closed _"as a duplicate of #12629"_. Bot (`madalenapmelo-kp`) welcome line: _"we welcome responsible use of AI tools, but please make sure any AI-assisted contributions are carefully reviewed by a human before submitting. PRs that don't meet our quality standards may be closed without detailed review."_
- #9488 — `Alotor` required TS types + schema widen + rename + removal of a `/CHANGES.md` entry + _"squash the commits with the same message"_; only merged after rework as #10503.
- #11536 — replaced by #11913.
- #12994, #13033, #12191 — additional recent closed-unmerged community PRs in the sample.
- **Source gap:** exact close reasons for #12994/#13033/#12191 were not captured verbatim; only their closed-unmerged state is certain.

### 3.3 What kills vs. what passes

**Kills:** no owning issue ("requires an issue"); wrong target branch; duplicate of an existing PR; unreviewed AI output; type/schema shallowness; a body that does not let a reviewer understand the change; unreformed commit history after an explicit request to squash; milestone missing on a non-draft PR or on a closing-linked issue.

**Passes:** a `## What`/`## Why`/`## How` body with measured before/after numbers; concrete issue refs (`Closes #N`) plus an explicit `gh.py link-issue`; honest AI disclosure; replying `fixed` to every thread with a fix commit; coerce types rather than rename them; a named non-blocking follow-up when a reviewer accepts unresolved threads (#12939); squashing commits when asked.

---

## 4. Blocking checks and the claim protocol

### 4.1 Checks observed on a merged head

Head `720b6b7a6d77af90336aab681f3e24805078947e` (#12308) showed **17 green check-runs**. No DCO app check, no `commit-check` failure. `develop` branch protection is 404 (§1.4), so the real gates are the workflows in §1.4 plus human review.

### 4.2 Milestone gates (from workflows, not just observed)

- Non-draft PR → milestone required.
- Every issue a PR closes → milestone required.
- `needs triage` label is auto-applied to new PRs; ignore it as a signal.
- ≥1 maintainer approval is the observed norm; there is no classic required-check list to satisfy mechanically.

### 4.3 Claim / "good first issue" protocol

- **No enforced `/claim` bot was found.** `/take` is used by contributors (#12320), but the grant is human and explicit: _"Ok @mgr-punith ! go ahead! Thank you!"_ (#12812), _"Sure, go ahead and pick it up"_ (#11549), _"please take it :)"_ (#12938), _"Nobody is working on it, so it's yours"_ (#12618), _"Would you like to open a PR for it? If you do, please link it here."_ (#12648), _"Feel free to pick it up."_ (#12500).
- Issues still under `needs triage` or `internal` are **closed to contributions** until a maintainer confirms in the issue. `good first issue` also needs an explicit go-ahead; the label alone is not a grant.
- Bot welcome on #12765: PRs _"may be closed without detailed review"_ if AI-assisted work is not human-reviewed.

### 4.4 DCO written-only caveat

DCO `Signed-off-by` is mandatory per `CONTRIBUTING.md` but no automated check was found on sampled merged heads or in `scripts/check-commit`. Treat it as a required written rule that reviewers may enforce manually, not a gate that will fail in CI.

---

## 5. Rules for our PR

1. Open or find the owning issue and get an explicit maintainer go-ahead before coding; issues under `needs triage`/`internal` are not open for claims.
2. Target `develop` by default, but confirm — `staging` was the observed majority; a wrong target kills (#12846).
3. Title `:emoji: Imperative subject` (≤ 80 chars, no period) from the documented emoji set; it becomes the squash commit subject.
4. Body as `## What` → `## Why` → `## How`, not the bare template; include `Closes #N` and run `python3 scripts/gh.py link-issue <ISSUE> <PR>` so the link is explicit.
5. Measure before/after and print numbers (example: "94% of a 6.3 MB request" → "382 KB"); never claim a performance/safety change without evidence.
6. Commit as `:emoji: <subject>` + blank line + 80-char-wrapped body; run `./scripts/check-commit`; set local identity to `stussysenik` / `35629779+stussysenik@users.noreply.github.com` before the first commit.
7. Add `Signed-off-by: stussysenik <35629779+stussysenik@users.noreply.github.com>` via `git commit -s` (mandatory even though no CI gate enforces it).
8. Disclose AI use honestly: `**Note:** This PR was created with AI assistance.` and/or `AI-assisted-by: <bare-model-name>`; never put an AI name in `Co-authored-by:`; get a human review before submitting.
9. Ensure a milestone on the PR and on every issue it closes; leave the auto-applied `needs triage` label alone.
10. Resolve every review thread before merge with a fix and a `fixed` reply; coerce types when asked rather than renaming; an unresolved thread is acceptable only if the reviewer names it non-blocking and commits to a follow-up (#12939).
11. Squash commits when a reviewer asks (#9488); for a regular no-squash merge, open the body with `> **Merge:** do not squash; each commit is self-contained.`
12. Include screenshots/video for visual changes and screenshots/SCSS refactor for UI work per the template; keep changes small and self-contained.

---

## 6. Exact commands used (all read-only)

```bash
gh auth status
gh api rate_limit --jq '.resources.core'
gh api repos/penpot/penpot --jq '{default_branch, full_name, open_issues_count, license: .license.spdx_id, has_discussions, archived, pushed_at}'
gh api repos/penpot/penpot/contents --jq '.[].name'
gh api repos/penpot/penpot/contents/CONTRIBUTING.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.github/PULL_REQUEST_TEMPLATE.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/CODE_OF_CONDUCT.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/AGENTS.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.serena/memories/workflow/creating-prs.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.serena/memories/workflow/creating-commits.md --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/.github --jq '.[].name'
gh api repos/penpot/penpot/contents/.github/workflows/<NAME>.yml --jq '.content' | base64 -d
gh api repos/penpot/penpot/contents/scripts/check-commit --jq '.content' | base64 -d
gh api repos/penpot/penpot/branches/develop/protection          # 404
gh api "repos/penpot/penpot/pulls?state=closed&sort=updated&direction=desc&per_page=100&page=<1..N>"
gh api repos/penpot/penpot/pulls/<N>
gh api "repos/penpot/penpot/pulls/<N>/labels"
gh api "repos/penpot/penpot/commits/<SHA>/check-runs?per_page=100" --jq '[.check_runs[] | {name, conclusion, app: .app.slug}]'
gh api "repos/penpot/penpot/issues/<N>/comments?per_page=100"
gh api repos/penpot/penpot/issues/<N>
gh api graphql -f query='query($n:Int!){repository(owner:"penpot",name:"penpot"){pullRequest(number:$n){reviewThreads(first:100){nodes{isResolved isOutdated path comments(first:10){nodes{body author{login} createdAt}}}}}}}' -F n=<N>
```

PR lists were collected in Python via `subprocess.check_output(['gh','api',...])`, filtered on `merged_at != null`, `author_association in {CONTRIBUTOR,NONE}`, `user.type == "User"`, `bot == false`, deduplicated by number, then sorted by `merged_at` descending. `webfetch` was not used; all GitHub reads went through the authenticated `gh` CLI. No files other than this report were written in the repo.
