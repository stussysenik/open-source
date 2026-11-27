"""RED/GREEN check for software-mansion/starknet.py #1737.

Usage: verify-starknet-py-1737.py <checkout-dir>
Verifies the stale workflow is present, targets PRs only, and is pinned.
"""

import pathlib
import sys

root = pathlib.Path(sys.argv[1])
workflow = root / ".github/workflows/stale.yml"
lock = root / ".github/workflows/actions.lock"

if not workflow.exists():
    print("FAIL: no stale workflow")
    sys.exit(1)

text = workflow.read_text()
required = [
    "schedule:",
    "actions/stale@",
    "days-before-issue-stale: -1",
    "days-before-issue-close: -1",
    "days-before-pr-stale: 60",
    "days-before-pr-close: 14",
    "stale-pr-label: stale",
    "exempt-pr-labels: pinned",
]
for needle in required:
    if needle not in text:
        print(f"FAIL: stale workflow missing {needle!r}")
        sys.exit(1)

if "actions/stale@" not in lock.read_text():
    print("FAIL: actions.lock has no actions/stale entry")
    sys.exit(1)

print("PASS: PR-only stale workflow present and pinned")
