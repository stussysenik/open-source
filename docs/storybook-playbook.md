# Storybook attack playbook

Runbook for the next Storybook issue. One page, ordered. Details live in the
canonical files linked here; do not copy them into this one.

```mermaid
flowchart TD
    A[Pick issue] --> B[Check open PRs by body/title map]
    B --> C[Pinned repro and red test]
    C --> D[Smallest fix and gates]
    D --> E[Commit and push with owner yes]
    E --> F[PR body from conventions guide]
    F --> G[Bots: Greptile, Danger, agent-scan]
    G --> H[Human reply and maintainer labels]
```

## 1. Pick the issue

- Prefer maintainer-written `[SB 11 QA]` issues: exact repro, expected output,
  low severity. Example: #37377 and #37381.
- Check open PRs with the body/title reference map over all open PRs. Issue
  timeline `cross-referenced` events miss body-only links. Record:
  `issues/paradev/paradev-4987-blocked.md`.
- Write `issues/storybook/storybook-<n>.md` before touching code, with issue URL, signal,
  repro commit, and the target branch (`next` for bugfixes).

## 2. Red first

- Check out the pinned repro commit from the issue when one exists.
- Flip the assertion or add the new case, then run the targeted test. Capture
  the failure. No green claim without watching it print.
- Use real manifests for package-manager cases. Greptile flagged our mocked
  `getAllDependencies()` tests as a P1 on #37488. Prefer real fixtures.

## 3. Fix and gates

- Smallest diff that makes the red test green. One concern per PR.
- Gates, from the repo root: `yarn test <target files>`, broad affected suites,
  `yarn fmt:check`, `yarn lint`, and
  `./node_modules/.bin/tsc --noEmit -p code/lib/cli-storybook/tsconfig.json`.
- Core tsc has 16 pre-existing errors in untouched files. Compare the count and
  the file list; do not chase them.

## 4. Commit and PR

- Title shape `CLI: Capitalized summary` — Danger enforces `^[A-Z].+:\s[A-Z].+$`.
- Storybook uses merge commits. A review-driven second commit is normal; do not
  force-push to reach one commit. See `LEARNING.md`.
- Push, PR, and reviewer replies need explicit owner yes in that turn. The owner
  writes the PR message.
- Body shape: shortest accepted form in `docs/storybook-pr-conventions.md`.
  Keep `Closes #n`, the four test boxes, filled `#### Manual testing`, both
  documentation boxes, and the maintainer checklist verbatim.

## 5. Bots and follow-up

- Greptile scores the commit, not the body. A P1 needs a code change, a push,
  then a retrigger; body rewrites cannot raise the score. The retrigger link is
  in the bot summary; `@greptileai review` also works here. Old inline comments
  stay visible until the new run posts.
- Danger's two label failures are maintainer-only. Contributors cannot apply
  `bug` or `qa:skip`. Body text cannot clear them. On #37443 a bot applied `bug`
  and a human applied `qa:skip`.
- `agent-scan:automated` needs a real person to reply in-thread within 3 days.
  Ask for the two labels in that same reply.
- Close the loop: update `issues/storybook/storybook-<n>.md`, add one journal line, and
  put durable new knowledge in `LEARNING.md`, not in the journal.
