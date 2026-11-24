# robotics / simulation — hardware-engineering target triage (2026-11-24)

READ-ONLY triage with `gh` CLI / `gh api`, authed as `stussysenik` (`gh auth status`: `repo`, `read:org`, `workflow`). No clone, fork, push, PR, issue comment, review reply, or edit to any other research file. Sources: authenticated GitHub REST only; no web search. Protocol: `docs/oss-playbook.md` §2, `docs/process.md` § "Pre-contribution conventions gate", and `AGENTS.md` § "Upstream PR gate". Prior sibling report `docs/research/2026-11-24-software-mansion-high-merge-triage.md` was read as a style template, not edited.

Scope filter: MacBook Air arm64, no physical hardware, no GPU, no Qt6/nasm/Java/Android toolchain. Credit must come from sensor, kinematics, firmware, simulation, or control work — not middleware or UI.

## Verdict

Two candidates survive the collision, cadence, toolchain and competence gates. **Pick: `ArduPilot/ardupilot#35276`** — MicroStrain MIP GNSS fixed-offset out-of-bounds read in a host-compiled sensor driver; unclaimed, zero comments, no linked PR, no keyword collision, and a bounded-patch shape that leaves real engineering to do. **Runner-up: `ArduPilot/ardupilot#35275`** — Nooploop beacon `valid_nodes` out-of-bounds read in the same repo, same strengths, nearly identical fix shape. The wider field is thin: PX4's best simulation issue has two competing PRs, LeRobot issues are PR-covered within one to three numbers, gz-sim's best sensor bug has a reporter-owned branch, SimpleFOC is dormant, and rclcpp is middleware.

## Repo activity

Window 2026-09-25 → 2026-11-24; counts from the 100 most recently updated closed PRs per repo (`gh api "repos/<repo>/pulls?state=closed&per_page=100&sort=updated&direction=desc"`, filter `merged_at >= "2026-09-25"`). "Community" = `author_association` in `CONTRIBUTOR` / `NONE` / `FIRST_TIME_CONTRIBUTOR`. Push dates and open-issue counts from `gh api repos/<repo>`.

| Repo | Pushed | Open issues | Merged in window | Community | Last community merge | Verdict |
|---|---|---|---|---|---|---|
| `ArduPilot/ardupilot` | 2026-11-24 | 3476 | 58 | 56 (97%) | 2026-11-24 #35301 | **Primary target** |
| `PX4/PX4-Autopilot` | 2026-11-24 | 504 | 85 | 72 (85%) | 2026-11-24 #29952 | Active, but top simulation issue is double-claimed; best unclaimed bug ships a reporter-written patch for a release branch |
| `gazebosim/gz-sim` | 2026-11-24 | 693 | 85 | 85 (100%) | 2026-11-24 #4230 | High cadence and real sensor work, but the DVL bug's reporter already has a branch and states intent to open the PR |
| `huggingface/lerobot` | 2026-11-24 | 1015 | 50 | 24 (48%) | 2026-11-24 #5191 | Fastest-moving, but fresh issues are PR-covered almost immediately and community review is a prerequisite |
| `ros2/rclcpp` | 2026-11-24 | 341 | 68 | 51 (75%) | 2026-11-24 #3400 | Middleware, not hardware competence; DCO sign-off adds a gate |
| `simplefoc/Arduino-FOC` | 2026-10-07 | 109 | 5 | 5 (100%) | 2026-10-07 #567 | Dormant for 7 weeks and the fresh driver bugs are hardware-bound |

Community share is unusually high in ArduPilot (56/58), PX4 (72/85) and gz-sim (85/85) — these repos merge outside work, not just insider work. LeRobot's 24/48% is the lowest of the active set.

## Ranked shortlist

### 1. `ArduPilot/ardupilot#35276` — MicroStrain MIP GNSS: fixed-offset OOB read in LLH_POSITION decode

- **State**: open, created/updated 2026-11-19, **0 comments**, no labels, no cross-referenced PR (`gh api repos/ArduPilot/ardupilot/issues/35276`; timeline returns no `cross-referenced` event).
- **Ask**: `libraries/AP_ExternalAHRS/MicroStrain_common.cpp` reads fixed offsets (`be64todouble_ptr(packet.payload, i+2 … i+26)`, `be32tofloat_ptr(…, i+38)`) using a per-field length taken from the packet, without checking the remaining payload. A crafted MIP packet drives `i` past the 255-byte payload → stack OOB read. Reporter suggests bounding each offset before the read.
- **Why it merges**: sensor-driver firmware work in a library that compiles on the host; a one-line class of fix with an existing in-tree parser to patch; ArduPilot merged 56 community PRs since 09-25, most recently on 11-24.
- **Why it fits the machine**: `AP_ExternalAHRS` is host-side C++ in `libraries/`, not STM32 board code. Verification can be a focused C++ harness that feeds a crafted MIP frame to the parser — clang on arm64, no board, no GPU, no Qt6. The Mac bootstrap script `Tools/environment_install/install-prereqs-mac.sh` explicitly branches on Apple Silicon (`HOMEBREW_PREFIX="$(brew --prefix)"` with the comment "Detect Homebrew prefix (different on Apple Silicon vs Intel)").
- **Risk**: the reporter's honesty note says ArduPilot's public AI-scan inventory already lists this class (`round-09_candidate_inventory.md`, candidate W03-007). That cuts both ways: maintainers already accept the finding as real, but may consider it queued. Confirm no in-flight fix before opening a PR.
- URL: https://github.com/ArduPilot/ardupilot/issues/35276

### 2. `ArduPilot/ardupilot#35275` — AP_Beacon_Nooploop: `valid_nodes` OOB read in `parse_node_frame2()`

- **State**: open, created/updated 2026-11-19, **0 comments**, no labels, no cross-referenced PR.
- **Ask**: `libraries/AP_Beacon/AP_Beacon_Nooploop.cpp` takes `valid_nodes` straight from the UART frame and loops on it without clamping to the 256-byte `_msgbuf`; `valid_nodes >= 12` reads past the buffer. Reporter suggests `valid_nodes = MIN(valid_nodes, (sizeof(_msgbuf) - base) / stride)`.
- **Why it merges**: same repo, same host-compiled C++ verification path, same clean collision record, and ranging-beacon sensor work — a direct fit for the competence requirement.
- **Risk**: same AI-scan prior-art note (`round-09_candidate_inventory.md`, W04-005). Live open-item search returns one other Nooploop item, #29666 ("ToFSense CAN only 2 sensors working", unrelated and old).
- URL: https://github.com/ArduPilot/ardupilot/issues/35275

## Pick and runner-up

**Pick — #35276.** Best ratio of merge probability to verification cost under the machine constraints. The defect is in a serial sensor parser that can be exercised by a standalone harness, so no hardware, GPU, or Android/Java toolchain is needed. The issue is fresh, silent, unclaimed and has no PR collision: live `search/issues` for `MicroStrain` in title returns exactly one open item (the issue itself), and for `LLH_POSITION` likewise one. The suggested fix is a hint, not a developed patch, so the engineering credit is real. First move before any PR: confirm no in-flight fix given the AI-scan inventory note.

**Runner-up — #35275.** Take it if #35276 turns out to be queued internally. Identical repo, cadence and verification story; only the specific sensor and clamp differ. Both patches could be prepared together, but ship them as two PRs — one concern per PR.

## Contribution gates and Mac feasibility

- **ArduPilot**: PR template requires a "Checked by a human programmer" box and offers "Automated test(s) verify changes" / "Tested manually (e.g. SITL)". No AI-policy file found in the repo tree. Host-side library tests are the chosen verification route; the Mac prereq script covers Apple Silicon.
- **PX4**: `CONTRIBUTING.md` § "AI-assisted contributions" requires `Assisted-by: NAME:MODEL` on every commit with AI-assisted content, with the author responsible for defending every line. Mac SITL is real (`.github/workflows/compile_macos.yml`, `Tools/setup/macos.sh --sim-tools`, `make px4_sitl`), but the best unclaimed bug (#29987) targets a `release/1.18` backport and ships a reporter-written patch — low original credit, awkward branch.
- **gz-sim**: sensor and simulation work fits the thesis, but #4246's reporter ends with "I'll open a pull request with the DVL changes" and a named branch `jrivero/render_on_demand`. No PR exists on 11-24, yet the fix is already written by someone else. Wait for the PR to resolve before touching it.
- **LeRobot**: `Community Review Policy` asks contributors to review one other open PR before their own receives attention, on top of 11 observed issue→PR collisions.
- **rclcpp**: DCO `Signed-off-by` required; middleware work, weakest fit for hardware credit.
- **SimpleFOC**: last push 2026-10-07; the fresh driver bugs (#589 RP2040 3-PWM, #559 STM32 ADC alternate pins) need boards the owner does not have.

## Explicit rejects

ArduPilot:
- #35277 — rejected: already has a claimant (`Shreyanshsingh23`, 2026-11-23).

PX4:
- #29839 (mecanum rover in SIH) — rejected: two competing open PRs, #29930 and #29939.
- #29898 — rejected: cross-referenced to PR #29943.
- #29798 (takeoff ramp restarts on external-mode landing) — rejected: PR #29799 open by `Saibernard`, plus a maintainer comment.
- #29987 (v1.18.0 forwarded signed MAVLink frames carry a corrupt signature) — considered but not picked: genuinely unclaimed (0 comments, no cross-ref) and SITL-verifiable, but the reporter provides the full patch and reports having run it end to end, and the target is `release/1.18`, not `main`. Use only if original firmware work is preferred over credit for a backport.

gz-sim:
- #4246 (DVL makes Sensors draw a frame every iteration) — rejected on collision risk: reporter-owned branch and stated PR intent, despite strong evidence (1000 frames/s instead of 1; 4.8× RTF gain in a 144-rock scene) and a clean issue state.
- #4273 / #4267 / #4261 / #4258 / #4253 / #4248 / #4236 — rejected: part of a systematic "Refactor … to use EcmScope" campaign with paired PRs already open or merged.
- #4257 / #4242 / #4241 / #4264 / #4200 — already PRs or closed-scope items, not unclaimed issues.

LeRobot — rejected on collisions, with the observed issue→PR pairs: `5486→5487`, `5451→5452`, `5449→5450`, `5435→5436`, `5376→5377`, `5370→5371,5445`, `5362→5363`, `5414→5415`, `5476→5477`, `5474→5492`, `5411→4558,5413,5422`. Eleven fresh issues acquired a PR within one to three PR numbers.

rclcpp — middleware rather than sensor/kinematics/firmware/control; no surviving hardware-credit candidate.

SimpleFOC — #589 and #559 need physical RP2040 / STM32 boards; #563 is stale (09-22) in a repo whose last push is 10-07.

## Evidence / gaps

- All claims come from `gh api` reads on 2026-11-24. No state was mutated anywhere.
- The 100-PR window is sorted by update time and is a sample, not full history. It reaches back to 2021-08-25 for ArduPilot, 2026-09-18 for rclcpp, and 2026-10-07 for LeRobot; the 09-25 cut is applied after fetching.
- ArduPilot has 1738 open PRs. Keyword and cross-reference searches are evidence, not proof: a private or differently titled duplicate could be missed. Reconfirm immediately before opening a PR.
- Neither candidate was reproduced locally (read-only mandate; no clone/build). Verification cost is estimated from API evidence only — specifically that both target files are host-compiled library code in `libraries/`.
- The AI-scan inventory note in both ArduPilot issues was not independently retrieved (it lives on `firmware.ardupilot.org`, outside the `gh api` scope of this task). It is reported as the reporters' own disclosure, not as verified fact.

## Evidence commands

```bash
# identity and repo activity
gh auth status
for repo in ArduPilot/ardupilot PX4/PX4-Autopilot huggingface/lerobot \
            ros2/rclcpp gazebosim/gz-sim simplefoc/Arduino-FOC; do
  gh api "repos/$repo" --jq '[.full_name,.pushed_at[0:10],.open_issues_count] | @tsv'
done

# merge counts in window, community = external author association
for f in *_closed.json; do
  jq -r 'sort_by(.merged_at)
         | map(select(.merged_at != null and .merged_at >= "2026-09-25")) as $m
         | [$m|length|tostring,
            ($m|map(select(.author_association == "CONTRIBUTOR" or
                           .author_association == "NONE" or
                           .author_association == "FIRST_TIME_CONTRIBUTOR"))|length|tostring),
            "\($m[-1].merged_at[0:10]) #\($m[-1].number)"] | @tsv' "$f"
done

# candidate issue state, body, and cross-references
gh api repos/ArduPilot/ardupilot/issues/35276
gh api repos/ArduPilot/ardupilot/issues/35275
gh api "repos/ArduPilot/ardupilot/issues/35276/timeline?per_page=100"
gh api "repos/ArduPilot/ardupilot/issues/35275/timeline?per_page=100"
gh api repos/PX4/PX4-Autopilot/issues/29987
gh api repos/gazebosim/gz-sim/issues/4246

# collision checks
gh api "search/issues?q=repo:ArduPilot/ardupilot+MicroStrain+in:title+state:open"
gh api "search/issues?q=repo:ArduPilot/ardupilot+Nooploop+in:title+state:open"
gh api "search/issues?q=repo:ArduPilot/ardupilot+LLH_POSITION+in:title+state:open"
gh api "search/issues?q=repo:gazebosim/gz-sim+DVL+render+in:title+type:pr+state:open"

# claimant and competing-PR checks
gh api "repos/PX4/PX4-Autopilot/issues/29839/timeline?per_page=100"
gh api "repos/PX4/PX4-Autopilot/issues/29798/timeline?per_page=100"
gh api repos/PX4/PX4-Autopilot/pulls/29799 --jq '[.state,.merged,.title,.user.login]|@tsv'

# contribution gates and Mac toolchain
gh api repos/ArduPilot/ardupilot/contents/.github/PULL_REQUEST_TEMPLATE.md --jq .content
gh api repos/ArduPilot/ardupilot/contents/Tools/environment_install/install-prereqs-mac.sh --jq .content
gh api repos/PX4/PX4-Autopilot/contents/CONTRIBUTING.md --jq .content
```
