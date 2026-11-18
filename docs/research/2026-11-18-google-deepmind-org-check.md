# google-deepmind: target check (2026-11-18)

Scope: read-only org sweep. Answers whether `google-deepmind` belongs on the
target shortlist. No clone, fork, push, PR or issue comment.

Evidence tags: **[F]** fetched primary source or GitHub API; **[I]** inference
from the cited facts.

## Verdict

WATCH — one repo qualifies, `google-deepmind/mujoco_warp`. The rest of the org
either does not merge community PRs or is too slow to pay back the ramp.

## Evidence

1. FAIL — not a tracked target. A grep of this repo finds no deepmind, mujoco,
   optax or open_spiel mention. [F]

2. PASS — the org is active: 420 public repos, 28,021 followers, top repos
   pushed 2026-11-18 (`mujoco`, `mujoco_warp`, `concordia`, `optax`,
   `alphafold3`). [F] `GET https://api.github.com/orgs/google-deepmind`

3. FAIL — starter issues are thin. 16 open `good first issue` issues org-wide,
   mostly `formal-conjectures` Lean problems. `mujoco_warp` has none labeled.
   [F]

4. PASS — `mujoco_warp` merges outsiders: 15 community PRs in the 30d to
   2026-11-18, median 179h, three under 24h (2h, 8h, 19h), 59 open PRs. [F]
   `GET /repos/google-deepmind/mujoco_warp/pulls?state=closed&sort=updated`

5. FAIL — the other big repos are dead ends. In the same window `optax` merged
   6 (median 753h), `mujoco` 15 (median 2545h), and `open_spiel`, `dm_control`,
   `sonnet` and `alphafold3` merged zero. [F]

6. PASS — real unclaimed work exists. #1981 and #1971 are recent, detailed bug
   reports with no open PR. #1961, #1949 and #1909 already have PRs (#1962,
   #1950, #1911). [F]

7. FAIL — gates are strict. Google CLA required. `mujoco_warp/AGENTS.md` bans
   AI co-authors in commits, so the `stussysenik` noreply identity works only
   with no AI trailer. It also wants plain-prose PR bodies with no template or
   section headers. `CONTRIBUTING.md` wants a test that fails on main,
   `uv run pytest -n 8` and pre-commit clean. [F]

8. FAIL — ramp is high. #1981 is a GPU collision-normal bug with a standalone
   reproducer, no label and no maintainer comment. Not a first PR. [I]

## Consequence

Keep the current lanes. If a second lane is wanted, `mujoco_warp` is the only
qualified one here, entered through a small CPU-side fix with a RED test.
Do not start with #1981.
