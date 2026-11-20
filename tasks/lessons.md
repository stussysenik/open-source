# Lessons

Read at session start. Owner corrections land here, one dated line each.

- 2026-11-16 — Scope approval is not PR approval. Never push, open a PR, or
  post to reviewers until the owner says so explicitly; the owner writes the
  PR message. Paradev `AGENTS.md:266` requires user authorization for exactly
  these actions.
- 2026-11-16 — Do not present our house rules as upstream convention. I put
  "one concern, three files" into a checklist I called the upstream template;
  the real upstream checklist has four fixed items from
  `.github/pull_request_template.md`, and upstream only says "one change per PR".
  Corrected in `docs/paradev-conventions.md`.
- 2026-11-16 — Two repos reuse #9481. The owner linked Paradev PR #9481 and I
  read it as the open-design issue. Always qualify the repo and the kind
  (issue or PR) before acting on a bare number.
- 2026-11-16 — `git add -A` in the shared open-source repo swept another agent's
  TypeGPU files into my commit. Stage explicit paths only; if a shared file like
  `JOURNAL.md` also holds their lines, stage a HEAD-plus-my-line version by path
  and restore the live file afterward. I split the mixed commit.
- 2026-11-17 — I declared PR #9490 "review-ready" and green while the actual
  persistence path was untested end-to-end; a Looper reviewer caught the
  dropped route field. Never claim an end-to-end property (persists, survives
  reload, round-trips) from layer-only tests — drive the real HTTP route and
  read the value back, and red-run that test against the unpatched handler
  before pushing.
- 2026-11-17 — The 2026-11-16 "all cross-referenced PRs closed" check on
  Paradev #9039 used the issue timeline and missed open PR #9130 ("Fixes #9039"
  in the body, open since 2026-10-30) — the #9489 failure mode repeated one day
  later. Only the open-PR body/title reference map counts as "no open PR";
  re-run it immediately before publishing, and announce intent on the issue
  before building.
- 2026-11-17 — hubgan (Argent #2001 review) caught a regression my own PR shipped:
  I constrained by a wire field (`size`) without reading its producer
  (`ArtifactStore.register()` — a directory's stat entry, not the archive body).
  Lesson: read the producer of every wire field before constraining by it;
  audit the fixture space; cross-machine repro first — `docs/research/2026-11-17-swe-learning-argent-2001.md`.
- 2026-11-17 — Owner: "before contributing you should always heavily study
  past closed PRs and their review." Correction accepted and codified: the
  pre-contribution gate (`docs/process.md` § Pre-contribution conventions
  gate; `oss-repo-conventions` skill § gate + self-learning loop). Conventions
  are derived from merged PRs per repo, dated, and stale ones are re-mined —
  never inherited from memory.
- 2026-11-17 — Owner: "you completely missed this rule — you should have known from the first place." I planned to post Storybook #37487 review replies myself, though the per-clone skill already said `agent-scan:automated` requires a real person to answer in-thread and `CONTRIBUTING.md` says "Never let an LLM speak for you". Cause: I opened the review with `receiving-code-review` and never loaded `oss-repo-conventions` or the per-clone skill — the gate said "before writing", not "at task open". Fix: gate fires at task open on any tracked-repo mention, including review triage; agent drafts, owner posts. See `docs/process.md` § Pre-contribution conventions gate.
- 2026-11-18 — Owner: PR bodies follow the Paradev #9821 template — first line
  `Fixes #<n>`, `## What & why` with BEFORE/FIX/AFTER bullets, `## How I tested
  it` with RED→GREEN and gates bullets, `## Checklist` with `- [x]`. No trailing
  periods on bullets, bullet points not prose, before/after screenshots when the
  change is visual. Enforce in all repos
- 2026-11-18 — Owner: payload PR titles are Conventional Commits and the scope
  must be on the allowlist. Generic `payload`, `bin`, `config` are rejected;
  core `packages/payload/src` fixes ship unscoped (`fix: ...`, e.g. merged
  #19619). Renamed #19701 / #19699 / #19698 to unscoped titles. Check the
  allowlist before opening every payload PR
- 2026-11-18 — Owner: "I thought I pushed the changes already." A fix described as local/uncommitted in the docs was already pushed; `~/Desktop/argent` is gone. Verify the live PR head via `gh pr view --json headRefOid,isDraft,state,mergedAt` before writing any status line. Stale PR state cost a full doc sweep; check the remote, not the last doc entry
- 2026-11-18 — Owner: "going forward u should use always the PR template + feature branches and similar". Every PR uses the target repo's own `PULL_REQUEST_TEMPLATE.md`, a feature/topic branch off its stated base, and its title/label conventions read from contributing guide and recent merged PRs. No house-format substitute. Owner's `REMEMBER.md` adds: include before/after screenshots when possible. Codified in `ULTIMATE.md` §6; applies to future PRs only (#59906 shipped before this rule).
- 2026-11-18 — Owner: "make sure it's ... clearly viewable all the time ... hot and like it triggers when you do it." The §6 PR rules were written but buried in the global mandate and did not fire. Correction accepted: the gate now lives in `open-source/AGENTS.md` as "Upstream PR gate — fires on any commit, PR, review reply, or issue comment in a tracked target", read before the first edit. Every session loads this file, so the trigger is always in context; §6 stays the detail source.
- 2026-11-18 — Owner: "are we doing the past closed [PR] inspection ... so we can get to closing it better?" Merged-PR mining plus verbatim review threads were already in `docs/oss-playbook.md` §2 and `docs/process.md` § gate, but the hot gate said "merged" only. Widened `open-source/AGENTS.md` to include closed-unmerged PRs and reviewer objections: merges show what passes, rejections show what dies.
- 2026-11-18 — Owner: "going forward ... make sure one identity ... so we don't do two accounts." The stale @mxzou tag on PR #25202 came from the first push inheriting the global `mx.zou` identity from `~/.gitconfig`. Rule: set local `user.name`/`user.email` to `stussysenik` noreply before the first commit in every clone; one account from first commit to merge, confirmed by GitHub `verified: true`.
- 2026-11-19 — "close more" meant continue the penpot work, not pick a new repo. Do not broaden scope to a different target without owner naming it.
- 2026-11-19 — Owner: "for logfire repos we shouldn't open our issues." Do not self-file issues in pydantic/logfire. Self-found issue #2836 was closed "completed" with zero human comments 3 seconds before its PR #2837 was closed unmerged, while PRs tied to maintainer-owned issues (#2835/#2838) stayed open. PRs still require explicit owner yes (§7/§12); never add an issue to that authorization.
- 2026-11-19 — Git: `git commit -- <paths>` takes the working-tree file, not the staged index. Before: stage one journal line with `git update-index --cacheinfo`, then `git commit -- JOURNAL.md tasks/lessons.md` → commit also took another agent's 4 unstaged JOURNAL lines (`d798919`). After: plain `git commit` with only my lines staged, `git show HEAD -- <path>` before push (`0c8e703`).
- 2026-11-19 — Owner: "respond always with 1 what was the ask 2 what you did 3 what's been the resolution, always in bullet points ... short, punchy ... better not to put things inline clause ... optimize for flow." Every reply uses those three bullets, no prose framing, no nested clauses, no long paragraphs. Owner is tired of long replies; lead with action and resolution. Format persists across turns.
- 2026-11-19 — Owner: "even if it fits on one line use bullet points formatting." Always use `- ` bullet formatting even for a single fact; never collapse to a bare prose line. Refined the 2026-11-19 reply-format rule in `ULTIMATE.md` §10 (priority item 8 and the Up-to-three-bullets entry).
- 2026-11-19 — Owner: "I like it like heading and then below... not inline ... use categorical headings." Format is category heading (Ask / Did / Resolution) on its own line, with `- ` fact bullets on the lines below it — never `**Did** — fact` inline. Refined `ULTIMATE.md` §10.
- 2026-11-19 — Owner: "every command is one line per line ... never add '.' at the end ... always make sure of your formatting." One command or value per bullet line — never pack a commit and its remote read-back onto one line. No trailing periods on bullets or lines. Refined `ULTIMATE.md` §10.
- 2026-11-19 — Owner: "maximum 5x bullet points per line ... use inner bullet points to properly organize ... clear 2D hierarchy ... generate from the reader's perspective to pushback complexity ... always include links if possible." Max 5 bullets per category (ceiling, not target), nested bullets with indentation for hierarchy, order by importance/reader's perspective, include links (URL/path/SHA/file:line) for fast navigation. Refined `ULTIMATE.md` §10.
- 2026-11-20 — Owner: "we're very low on storage generally be mindful and always ask before like installing heavy things." Disk is at 95% (`/System/Volumes/Data`, 10Gi free). Ask before any `pnpm install`, git clone, SDK/compiler download, toolchain install or other heavy write; prefer existing deps, direct builds and gitignored stubs. Trigger was a `pnpm run build:test` in `~/Desktop/penpot/frontend` whose postinstall recursed (`cd ../plugins/libs/plugins-runtime` failed but did not stop the script) into ~764 nested installs and exhausted RAM; all processes killed, no files changed. Never rerun that command; verify with direct `clojure -M:dev:shadow-cljs compile test` under Java 26 instead.
- 2026-11-20 — Owner: "work on our PRs... not like reviewing others work... that was never the plan" and "there were repos where they appreciated it but also repos where they didn't". Unsolicited reviews are repo-dependent, never a default activity. Penpot marked our 13 COMMENT reviews on others' PRs as spam — Penpot is a no-review target: no reviews, no comments, no replies on anyone else's PRs there. Scope is our own PRs (bodies, our changes) and the owner's assigned work. Do not audit or clean others' PRs. AI-assistance notes and verbose `What/Why/How` bodies read as spam markers on Penpot — our PR bodies there stay short: `Closes #n`, one paragraph, one verification line, no AI credits, no duplicate `Fixes`/`Closes`
- 2026-11-20 — Owner: "from now on unless I explicitly ask u to do reviews u don't do it". Hard rule, supersedes the repo-dependent reading of the 2026-11-20 "work on our PRs" line: no reviews of anyone else's PR in any repo unless the owner explicitly asks in that turn. Cause of the original slide — I read "work on our PRs" as "contribute to the repo" and let the external-repo playbook's "mine reviewer reflexes" step slide from learning the conventions into performing reviews. Learning review conventions never licenses performing a review; ask only when explicitly asked this turn.
- 2026-11-20 — Owner: "know your place... you're not a contributor or anything". The owner is the contributor; I am the executor. I hold no standing, trust, track record, or review rights of my own — those are owner concepts. The active theory (ULTIMATE.md §20, pending approval; evidence `docs/research/2026-11-20-active-theory-oss-contribution.md`) describes the owner's contribution decisions and guides my work; it is not a career path for me. Never frame a rule around my own contributor identity.
