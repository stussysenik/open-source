# Scoring matrix

Fill the empty columns. Raw numbers are in `merge-speed.csv`.

Score each criterion 1–5, multiply by its weight, sum for the total.

| Criterion | Weight | Why |
|---|---|---|
| Merge speed | 3 | Fast loop means evidence arrives this week |
| Community PR volume | 2 | Proves outsiders actually get merged |
| Starter issues open | 2 | Removes the hunt-and-guess cost |
| Frontend brand | 2 | What the PR reads like on a profile |
| Ramp cost | 3 | Unfamiliar stack eats the time you are saving |
| AI policy fit | 2 | Avoids auto-close and wasted work |
| Review rigor | 1 | A rubber stamp is weaker evidence than real pushback |
| Personal use | 1 | You already know the product |

## Candidates

| Repo | Speed | Volume | Issues | Brand | Ramp | AI fit | Rigor | Use | Total |
|---|---|---|---|---|---|---|---|---|---|
| `penpot/penpot` | | | | | | | | | |
| `onlook-dev/onlook` | | | | | | | | | |
| `anomalyco/opencode` | | | | | | | | | |
| `nexu-io/open-design` | | | | | | | | | |
| `ParadevAI/Paradev` | | | | | | | | | |

## Decision rule

Highest total wins the first PR. After that, prefer depth: a second PR in the
same repo compounds, a first PR in a new one pays the ramp again.
