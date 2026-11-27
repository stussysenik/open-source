# agentic-engineering #48 → PR (planned)

Issue: https://github.com/software-mansion/agentic-engineering/issues/48
Repo: https://github.com/software-mansion/agentic-engineering (7.5 MB, default `main`)
State 2026-11-18: issue OPEN, 0 comments, no assignee, 0 open PRs.
Target file: `src/content/docs/expanding-horizons/model-pricing.mdx`, section
"Language choice and token cost" — still shows only OpenAI-derived counts
(38 / 27, "roughly 40% more") with Tiktokenizer, no model-dependence note.

## Context

The fastest, cleanest verified software-mansion lane: a docs-only factual
correction in a 34-star repo where a +2/−1 outside PR merged in 27.8 h and all
15 sampled merges were made by the same maintainer. No CLA, no bot reviewers,
no competing PR. The org's own guide requires human ownership of external PR
prose, so the owner writes the PR description and the agent drafts it.

Rejected pick recorded here: `react-native-executorch#1581` looked faster and
more valuable, but merged PR #1586 (2026-11-02) already implements its first
three checkboxes. Do not reopen that lane.

## Plan diagram

```mermaid
mindmap
  root((agentic #48))
    Repro
      Recheck claim live
      Mine 30 merged PRs
      Clone and baseline build
      Write RED check
    Fix
      Add factual sentence
      GREEN check and full gates
    Publish
      Owner writes PR prose
      Signed commit and fork push
      Open PR and watch checks
    Record
      Ledger journal README
```

## Tasks

### Phase 1 — Prove the lane and the bug

- [ ] **Task 1 — Recheck the claim (XS).** Confirm issue open, unassigned,
  0 comments, 0 open PRs, and the target line still has no model-dependence
  note. Verification: `gh api repos/software-mansion/agentic-engineering/issues/48`
  and `gh api .../contents/src/content/docs/expanding-horizons/model-pricing.mdx`.
  Dependencies: none.

- [ ] **Task 2 — Mine conventions (S).** Read the 30 most recent merged
  community PRs and 5–10 review threads verbatim. Extract title shape, body
  sections, label usage, merge method, and what got rejected. Required by the
  external-repo gate before any commit or PR. Verification: dated evidence
  section in this record with source links. Dependencies: Task 1.

- [ ] **Task 3 — Clone and baseline (S).** Clone upstream into
  `~/Desktop/agentic-engineering`, add `fork` remote, create
  `stussysenik/agentic-engineering` (remote action — owner yes), branch
  `docs/claude-token-count-caveat` off `main`. Run `bun install`,
  `bun run check`, `bun run build` on the clean tree. Verification: all three
  exit 0, output captured. Dependencies: Task 2.

- [ ] **Task 4 — RED repro (XS).** In the opencode temp dir, write a deterministic
  check that asserts the page states the counts are OpenAI-tokenizer-specific
  and gives the Claude figures. Run it on the clean tree. Verification: exit 1,
  output captured. Scratch only — nothing added to the PR. Dependencies: Task 3.

**Checkpoint A:** claim rechecked, conventions mined, baseline green, RED
captured. Stop if any item fails.

### Phase 2 — Smallest fix

- [ ] **Task 5 — One-sentence docs fix (XS).** Add the issue's suggested
  sentence after the table: counts are for OpenAI's tokenizer and on Claude the
  two sentences are about 65 and 42 tokens. Do not add the reporter's
  calculator link. One file, no generated artifacts. Verification: diff is
  one file, ≤4 added lines. Dependencies: Task 4.

- [ ] **Task 6 — GREEN and full gates (S).** Re-run the Task 4 check → exit 0.
  Re-run `bun run check` and `bun run build` on the exact tree to be pushed.
  Verification: captured exit codes and output for all three. Dependencies:
  Task 5.

**Checkpoint B:** RED → GREEN proven and both repo gates green on the exact
commit. No green claim without watched output.

### Phase 3 — Publish and close

- [ ] **Task 7 — Body and commit (XS).** Draft the body in the repo's own
  convention using BEFORE / FIX / AFTER bullets, no trailing periods, and the
  factual caveat about the estimate. Owner writes the final prose. Sign the
  commit; verify `%G?` = G. Dependencies: Task 6.

- [ ] **Task 8 — Push and open PR (XS).** Push the branch to the fork and open
  the PR against `main`, maintainer edits on, `Fixes #48`. Publishing needs a
  fresh owner yes in that turn. Verification: PR OPEN, correct head and base,
  issue cross-referenced. Dependencies: Task 7.

- [ ] **Task 9 — Land it (S).** Watch checks and review. Reply only with owner
  authorization. Record the merge and the closed issue. Dependencies: Task 8.

**Checkpoint C:** PR open and green; merge is the maintainer's call.

### Phase 4 — Record

- [ ] **Task 10 — Close the loop (XS).** Update this record, `DOCS.md`,
  `JOURNAL.md` and `issues/README.md` with the dated verdict and PR link.
  Dependencies: Task 9.

## Risks

| Risk | Mitigation |
|---|---|
| Reporter offered to open his own PR | Recheck immediately before Task 5; if a PR exists, stop and pick another lane |
| Single sentence reads as low-value slop | Keep it factual, no self-promotional link; owner writes the prose |
| Token figures are an estimate (no public Claude tokenizer) | State the estimate plainly in the PR body |
| Owner gate on fork, push, PR and replies | Tasks 3, 8 and 9 stop for explicit owner yes |

## Open questions

- None blocking. The org guide's "consider writing PR descriptions yourself"
  is handled by the owner-writes-prose rule; no maintainer question needed.

## Lifecycle checklist

Pointer: `issues/CHECKLIST.md`. Current step: PR open, awaiting maintainer review.

## Outcome 2026-11-18

PR https://github.com/software-mansion/agentic-engineering/pull/49 — OPEN,
not draft, MERGEABLE, `REVIEW_REQUIRED`, maintainer edits on, head `b94321e6cf`,
base `main`. Issue #48 cross-referenced. No CI workflows run on the fork branch,
so local gates are the evidence.

Evidence on the exact commit `b94321e6cf`:

- Scratch repro: exit 1 on base with "does not state the Claude token counts",
  exit 0 after the change.
- `bun run check` exit 0 (Prettier, astro check, links, mailmap).
- `bun run build` exit 0, 27 pages.
- Rendered before/after screenshots: `agentic-48-before.png`,
  `agentic-48-after.png` in this folder. The two sentences appear only after.
- 30 merged community PRs mined; closest precedent #46 merged in 27.8 h with
  the same problem → cause → fix → testing body shape and a `.mailmap` entry.

Commit is unsigned: the SSH signing key needs a passphrase unavailable here,
and unsigned commits merge routinely in this repo (#35, #19, #41).
No reviewer replies or merge actions without owner authorization.
