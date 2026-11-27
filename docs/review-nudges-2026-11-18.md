# Owner-postable review nudges — 2026-11-18

The agent does not post these. The owner pastes them if and when wanted.
Keep each to one comment; do not follow up again without a new signal.

## software-mansion/agentic-engineering #49 — to @mkaput

> PR #49 adds the tokenizer caveat to the Model pricing page that issue #48
> asks for. `bun run check` and `bun run build` both pass on the pushed commit,
> and I rendered the page before and after to confirm the two sentences appear.
> Happy to adjust the wording if you prefer a shorter note.

## software-mansion/starknet-jvm #658 — to @franciszekjob

> PR #658 puts the five JVM/Android dependency versions in
> `gradle/libs.versions.toml` so the JAR and AAR cannot drift. `gradlew help` and
> `:lib:compileKotlin` pass; the test run matches the clean base exactly
> (309 tests, 5 environment-dependent failures, 43 skipped). The pre-existing
> `gradlew.bat` edit is not part of the change.

## software-mansion/starknet.py #1755 — to @franciszekjob

> PR #1755 enables Dependabot for GitHub Actions, as requested in #1736. No
> workflow or `actions.lock` entry changes; `gh actions-lock --verify` passes
> with all 6 workflows valid.

## software-mansion/cairols #1452 — to @Arcticae

> PR #1452 removes the separate `cargo-machete` install and run steps from
> `ci.yml`, as #1427 asks, and regenerates `actions.lock` so the pin is not
> stale. `gh actions-lock --verify` passes on all 6 workflows and
> `cargo +1.94 check --locked` passes. This covers cairols only; the other
> repos in the issue are unchanged.

## software-mansion/TypeGPU #3389 — to @iwoplaza

> PR #3389 is ready for a human look. Both pullfrog findings have been answered
> with commits, the latest on `37768ed`: runtime untyped array literals of
> different element types now keep their real snippet type, and the unnamed
> struct diagnostic renders both sides structurally. Source and built suites,
> types, style and circular-deps all pass locally.

## software-mansion/argent #2001 — to @hubgan

> Following up on your review: the archive path now ignores the declared folder
> size and takes only the hard ceiling (`df9b249`). I reproduced the
> `argent link` trace download with a real 8.9 MB Instruments bundle over the
> transport route; the extracted bundle is byte-identical. Could you take
> another look when you have a moment?

Note: this request was already posted inline on 2026-11-17. Only repost if
there has been no response by 2026-11-20.

## software-mansion/argent #2002 — to @hubgan or @latekvo

> PR #2002 is ready for review: failed uploads now destroy the archive read
> stream when `fetch` rejects before reading it. The 20-upload fd repro went
> from +20 to +3; build, knip, typecheck and lint pass. It has had no review yet.

## State at time of drafting

| PR | State | Review | Head |
|---|---|---|---|
| agentic-engineering #49 | OPEN, MERGEABLE | REVIEW_REQUIRED | `b94321e6cf` |
| starknet-jvm #658 | OPEN, MERGEABLE | REVIEW_REQUIRED | `3176b7782c` |
| starknet.py #1755 | OPEN, MERGEABLE | REVIEW_REQUIRED | `19b1385697` |
| cairols #1452 | OPEN, MERGEABLE | REVIEW_REQUIRED | `55e8845f83` |
| TypeGPU #3389 | OPEN, MERGEABLE | no human review | `37768edd4e` |
| argent #2001 | OPEN, MERGEABLE | CHANGES_REQUESTED (fix pushed after) | `df9b24904d` |
| argent #2002 | OPEN, MERGEABLE | REVIEW_REQUIRED | `63858cbbda` |
