#!/bin/sh
# RED/GREEN check for software-mansion/starknet-jvm #648.
# Usage: verify-starknet-jvm-648.sh <checkout-dir> [<codespell-root>]
# Runs codespell with the same skip and ignore lists as .github/workflows/typos.yml.
set -eu
repo="$1"
codespell_root="${2:-/private/var/folders/3k/srd3hkwx14v758g291s_7_n40000gn/T/opencode/codespell}"
cd "$repo"
PYTHONPATH="$codespell_root" python3 -m codespell_lib \
  --skip='./.git,./crypto,./build,./lib/build,./android/build,./javademo/build,./androiddemo/build' \
  --ignore-words-list='OptIn,AfterAll' \
  .
