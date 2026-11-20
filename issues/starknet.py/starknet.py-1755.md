# software-mansion/starknet.py #1755 — Enable Dependabot for GitHub Actions

Status: fix pushed 2026-11-20 to PR https://github.com/software-mansion/starknet.py/pull/1755
against `development`, head `stussysenik:ci/dependabot-github-actions`, commit
`53953f6607239a3c92ef34e686bd9b37d8923bb1`. PR open, un-merged.
Clone: `/Users/senik/Desktop/starknet.py` (shallow, fork as `origin`).

## Maintainer request

`snickerdoodle2`, review on #1755, verbatim:

> Hi, thanks for another patch! Don't worry about CI.
>
> Let's create a group, so that we won't get flooded with prs:
>
> Something like this will be enough:
>
> ```yaml
> groups:
>   actions:
>     patterns:
>       - "*"
> ```

The maintainer explicitly waved off the failing CI checks. Scope was the group
block only; no other changes requested.

## Change

`.github/dependabot.yml`, +4 lines, on the existing `github-actions` entry:

```yaml
    groups:
      actions:
        patterns:
          - "*"
```

## Evidence

- RED→GREEN: `dependabot-actions-group-check.rb` parses the YAML and asserts
  `updates[github-actions].groups.actions.patterns == ["*"]`.
  RED `exit 1` before the edit, GREEN `exit 0` after.
- `git diff --check`: exit 0. Diff is the four lines above, nothing else.
- Repo pre-commit hook: all five checks passed, commit message format valid.
- Local commit `53953f6` as `stussysenik` /
  `35629779+stussysenik@users.noreply.github.com`.
- Pushed to `origin ci/dependabot-github-actions`; `git ls-remote` read back
  `53953f6607239a3c92ef34e686bd9b37d8923bb1`.
- PR head via `gh api repos/software-mansion/starknet.py/pulls/1755` matches
  the pushed commit.

## Not run

Poetry is not on PATH, so the repo's `poe` test/lint tasks could not run.
The change is YAML-only inside a Dependabot config; the assertion above is the
exact contract the maintainer named.

## Publishing

Owner yes covered this PR this turn. No PR body edit, no review reply, no
comment on any other PR. No screenshots (no visual change).
