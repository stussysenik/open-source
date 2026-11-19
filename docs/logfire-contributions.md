# logfire — contribution conventions (mined 2026-11-19)

First-contact convention mine for `pydantic/logfire`, per `docs/oss-playbook.md` §2
and `docs/process.md` § Pre-contribution conventions gate. Evidence: primary
sources only, `gh` CLI, 2026-11-19. This file is the home for upstream format;
`docs/process.md` owns the general doctrine.

## Hard gates (CI, exact tree)

- `pre-commit run --all-files --verbose` (`SKIP=no-commit-to-branch` in CI).
  Runs ruff check, ruff format --check, pyright, no-commit-to-branch.
- `pytest` matrix: Python 3.10 / 3.11 / 3.12 / 3.13 / 3.14; pydantic 2 and 2.4;
  otel 1; Windows/macOS/Linux.
- `minimal-install`, `editor-tooling-install`, `upgrade-install` jobs.
- `check_changelog.yml` fires only on `logfire-sdk/pyproject.toml` or
  `CHANGELOG.md`. **Do not touch either** — no changelog work for code fixes.
- Fork CI runs on PR without approval; maintainers may push to the branch.
  Keep "Allow edits from maintainers" on. Never force-push after review.

Local commands (from CONTRIBUTING.md + Makefile):

```
make install          # uv sync --frozen, uv pip install -e logfire-api, pre-commit
make format           # uv run ruff format; uv run ruff check --fix
make lint             # uv run ruff check; uv run ruff format --check --diff
make typecheck        # uv run pyright
make test             # uv run --no-sync pytest -n logical --dist=loadgroup
uv run pytest tests/<file>.py -k "<test>"   # targeted RED/GREEN
```

## Title shape

Sentence case, descriptive, states the changed behavior. No ticket prefix.
Optional leading `fix:` for bug fixes, `Breaking change:` for intentional breaks.
Evidence: last 30 community PRs, e.g. #2785 "Don't record GeneratorExit as an
error when a generator is closed early", #2767 "fix: preserve exceptions in
instrumented async context managers", #2818 "Breaking change: Reject a trace
sample rate outside 0.0 to 1.0 instead of keeping every trace".

## Body shape (no PR template in the repo)

Self-contained, factual, ~1 screen. Sections observed across merged community
PRs (#2785, #2767, #2703, #2777, #2786, #2757, #2691, #2818):

1. Problem with a short runnable repro and the wrong current output.
2. Root cause in one paragraph, naming the file/function.
3. What changed — file-by-file, no justification essay.
4. Test evidence: name the new test, state it fails on `main` with the exact
   assertion and passes with the fix; then the targeted pytest command and the
   full commands run (ruff / pyright / full suite), plus what could NOT be run.
5. One AI-use disclosure line. Most merged PRs carry one, e.g. #2785 "I used an
   AI assistant while working on this; I reproduced the issue, reviewed the
   change and ran the tests myself." #2767 names the model and the independent
   re-check. Do not hide AI use; this repo expects it named.
6. No cubic.dev link needed — the bot appends its own guided-diff footer.

## Reviewers and review behavior

- `alexmojaki` is the de facto SDK lead (GitHub association `CONTRIBUTOR`, but
  writes the directives and approvals). Reviews are terse and directive:
  "fold into the loop above", a `suggestion` block, "I'd rather raise a known
  formatting error that tells the user to extract to a variable first."
  He sometimes amends the contributor's branch in place and labels the
  follow-up comment `(AI)`.
- Bots on every PR: `cubic-dev-ai[bot]` (auto review, P2/P3 inline findings),
  `veria-ai[bot]` (security/scrubbing). They flag, maintainer decides.
- Recurring review themes from the mined threads:
  - scrubbing/security: never let an error path or diagnostic dump unscrubbed
    arguments (#2703);
  - assertions must check evaluated values, not only a template (#2691);
  - reject over-engineering, double evaluation of user expressions, and
    bytecode inspection where an AST walk suffices (#2691);
  - scope: keep unrelated behavior out of the patch.
- Respond in-thread same day with what changed and the SHA. Pushback with a
  concrete constraint is accepted (#2691 "This fallback isn't new...").

## Issues

- Do not self-file issues in `pydantic/logfire`. Work from an existing
  maintainer-owned issue, or carry a self-found repro inline in the PR body.
- Owner yes for a PR never includes filing an issue.
- Evidence 2026-11-19: self-found issue #2836 was closed "completed" with zero
  human comments 3 seconds before PR #2837 was closed unmerged; PRs tied to
  maintainer-owned issues (#2835/#2838) stayed open.

## Definition of ready / done for this repo

Ready: existing maintainer-owned issue open, zero cross-referenced open PRs
(timeline check), one concern, files counted before coding, RED repro encoded
as a test, no design decision left open in the issue.

Done: targeted RED observed, GREEN observed, `make lint` + `make typecheck` +
`make test` green, rebased on `origin/main`, PR opened with the body shape
above, CI observed, journal entry.

## Sources

```
gh api repos/pydantic/logfire/pulls?state=closed&per_page=100&sort=updated&direction=desc
gh pr view <N> --repo pydantic/logfire --json title,body,author,mergedAt
gh api repos/pydantic/logfire/pulls/<N>/reviews?per_page=100
gh api repos/pydantic/logfire/pulls/<N>/comments?per_page=100
gh api repos/pydantic/logfire/contents/CONTRIBUTING.md
gh api repos/pydantic/logfire/contents/Makefile
gh api repos/pydantic/logfire/contents/.github/workflows/main.yml
gh api repos/pydantic/logfire/contents/.github/workflows/check_changelog.yml
gh api repos/pydantic/logfire/contents/.github  # no PULL_REQUEST_TEMPLATE.md
```
