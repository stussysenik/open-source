# Issues — lifecycle checklist

The one home of the issue-record checklist. Every record under `issues/<repo>/`
carries a `## Checklist` section pointing here with its current step; this file
holds the contract, not the copies (one fact, one home).

Check a box only when you watched it; an unticked box means the step did not
happen, not that it sort of did.

## 0 — Triage

- [ ] Issue open; collision sweep done (`gh pr list --search "<n>"`, open PRs)
- [ ] Reproduction confirmed, or the record says `unverified`
- [ ] Merge-probability read against the repo's conventions doc (age, labels,
      live competing PRs, maintainer hints, queue state)
- [ ] One concern only; split or defer the rest into new records
- [ ] Record opened; `issues/README.md` table updated

## 1 — Environment

- [ ] Repo at fetched `origin/main`; topic branch cut from it
- [ ] Toolchain ready; stale `dist/` rebuilt (stale builds flip green/red)
- [ ] Fork/branch exists; if the base moved, rebase and re-run all gates

## 2 — Fix

- [ ] Red first: failing repro/test watched fail
- [ ] Smallest fix; for wire/artifact/auth diffs: producer read, callers
      enumerated, invariant stated (Leg B)
- [ ] Boundary/Docker/device repro for runtime behavior (Leg C), or explicit
      `unverified`; local gates alone are never the proof
- [ ] Docs in the same commit when behavior changes; invalidation sweep run

## 3 — Local gates

- [ ] Repo gate list green, counts watched (typecheck / tests / lint / knip)
- [ ] Wire repro artifact or byte evidence recorded in the record
- [ ] Record log appended; checkboxes reflect reality

## 4 — Publish

- [ ] PR body matches the repo template; sections filled or explicit not-run
- [ ] `Fixes #n` wording per repo; repo title format
- [ ] Fork pushed; first-fork `action_required` acknowledged
- [ ] "Allow edits from maintainers" on; CLA signed if the repo gates it
- [ ] Publishing gate: owner yes for push/PR creation, every time

## 5 — Review

- [ ] Additive commits only; never force-push mid-review
- [ ] Reply day-of with receipts: regression named, fix SHA, counts, one
      shortest re-check path
- [ ] Any push touching the constraining logic re-runs the three legs
- [ ] Label ask (where applicable, e.g. `bug` + `qa:skip|needed`) made once,
      in-thread, never self-applied

## 6 — Close

- [ ] Merged, withdrawn, or closed — reason recorded either way
- [ ] `issues/README.md` table state updated; record's activity log appended
- [ ] `DOCS.md` §Tasks ticked; one dated `LEARNING.md` line
- [ ] Scope that grew gets new records, not a bigger PR

## Per-repo gate quick reference

- **argent** — `npm test -w @argent/tools-client`; `npm run build`;
  `npm run knip` (`--max-issues 0`); `npm run typecheck:tests -w @argent/tools-client`;
  `NODE_OPTIONS=--max-old-space-size=8192 npm run lint` (default heap OOMs);
  Docker/loopback wire repro or `unverified`. Stale `@argent/archive` dist must
  be rebuilt first.
- **paradev** — `bun run lint:fix && bun run typecheck && bun run test`;
  CLA sign-once comment (owner does it); `Fixes #n` (not "Fix for");
  per-bot replies as `Addressed in <sha>`; red CI at review request is fatal.
- **storybook** — title `Area: Capitalized summary`; body `Closes #n`;
  `### Testing` + `#### Manual testing`; labels asked once in-thread;
  three-stage review bot; merge-commit method; never force-push.
- **typegpu** — `pnpm vitest run --project='!browser'`; `test:types`;
  `test:style`; `test:circular-deps`; maintainer ruling quoted in body;
  never self-close on bot-only silence.
- **open-design** — every template section incl. red→green verification;
  `pnpm guard` + `pnpm typecheck` + package tests; competing-fix sweep;
  pre-written QA script for the validator; approval ≠ merge (QA merge-party).

## Record rules

- Issue records append-only in their activity log; checklists point here,
  they do not restate here.
- One track per commit in this repo; stage by explicit path.
- A closed record is never edited out; supersession is a new dated line.
- Every record keeps its own `## Learning` section: one dated ELI19 line per
  thing the work taught (owner, 2026-11-17) — the global `LEARNING.md` carries
  cross-case lines only.
