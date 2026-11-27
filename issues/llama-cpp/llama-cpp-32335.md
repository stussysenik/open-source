# llama.cpp #32335 — malformed JSON echoes prompt text into response and log

## Links

- Issue: https://github.com/ggml-org/llama.cpp/issues/32335
- Worktree: `~/Desktop/llama.cpp-json`, branch `fix/json-parse-error-no-echo`
  off `master` `b069e526d`
- Local diff: 2 files. No commit, no push, no PR.

## Root cause

`common_json::parse` in `common/json.cpp` rethrows the backing nlohmann
library's `what()` unchanged. A parse error message includes
`last read: '<excerpt>'`, which is the request text up to the bad byte.
The server's `ex_wrapper` (`tools/server/server.cpp:70-93`) puts that message
into the HTTP 400 body and writes it to the warning log at default verbosity,
so prompt content reaches logs and error responses.

## Fix

In `common_json::parse`, catch `ordered_json::parse_error` before the generic
`std::exception` and throw `common_json_error("parse error at byte " + byte)`.
This removes the excerpt for every consumer of `common_json::parse`, not only
the server, while keeping the parse position. The `parse error` prefix is
required by `tests/test-jinja.cpp:3104`, which asserts that substring in
`tts_dict` errors. Added `<string>` for `std::to_string`. A one-line code
comment records why the position only.

## Regression test

`tests/test-server-component.cpp`: `test_json_parse_error_no_echo` parses a
malformed body containing a marker string, then asserts the thrown message
carries `invalid JSON at byte` and does not contain the marker.

## Verification on Mac (2026-11-18)

- RED on unpatched source: 2 of 3 assertions failed
  (`message has byte position`, `message does not echo input`), exit 1.
- GREEN after fix: 3/3 assertions pass.
- Full `test-server-component`: 58 tests, 260 assertions, 0 failures, exit 0.
- First full `ctest` run failed only `test-jinja`: its `tts_dict` case expects
  the substring `parse error`. The message prefix was corrected and the
  assertion updated; `test-jinja` then passed 535 tests / 1670 assertions /
  0 failures / 6 skipped.
- Final `ctest --test-dir build --output-on-failure -j 8`: 100% passed,
  0 failed out of 74.
- `git diff --check`: clean; diff is 2 files, +24 lines.

## Manual actions for the owner

- Write the PR body yourself: link #32335, describe the leak path
  (`common_json::parse` -> `ex_wrapper` -> 400 body and warning log), the
  RED/GREEN numbers, and an AI disclosure.
- Write the commit message; if the agent commits on explicit request, use
  `Assisted-by: <assistant name>`, never `Co-authored-by:`.
- Approve the commit, push `fix/json-parse-error-no-echo` from the worktree
  and open the PR yourself. Reply to reviewers yourself.
