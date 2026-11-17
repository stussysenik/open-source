# Scenarios — Storybook issue #37373

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Preview config key survives the upgrade

**Setup:** `.storybook/preview.ts` holds `parameters.viewport.defaultViewport`
next to an unrelated `parameters.docs` object.

**Steps**

1. Run `npx storybook upgrade` with the PR build on a Storybook 10 project.
2. The automigrate registry at `fixes/index.ts:37-68` is walked; no entry matches
   `defaultViewport` before the fix.
3. The preview config is parsed and written back by unrelated fixes.
4. Inspect `.storybook/preview.ts` and the upgrade report.

**Before:** The key remains in the preview config. The report has no entry for
it, so the dead parameter looks supported.

**After:** `remove-default-viewport` deletes only
`parameters.viewport.defaultViewport`. `parameters.docs` and every sibling stay
byte-identical.

**Evidence:** `issues/storybook/storybook-37373-pr-body.md:27-30`; red stub test failed
3/3 before the fix, green 3/3 after.

## S2 — CSF meta and story parameters

**Setup:** A story file sets `defaultViewport` on the meta object and on one
story object.

**Steps**

1. Run `npx storybook upgrade` with the PR build.
2. The fix walks the story file's CSF meta node.
3. The fix walks each story node.
4. Inspect the file and the stub test result.

**Before:** Both keys survive. Two story definitions carry a parameter the
runtime no longer reads.

**After:** Both keys are removed; sibling meta and story parameters remain.

**Evidence:** stub test in `remove-default-viewport.test.ts` covers preview,
meta and story removal; 3 pass after the fix.

## S3 — Upgrade report points to the guide

**Setup:** `MIGRATION.md:968-980` already documents the removal and the
`globals` API replacement. The upgrade output needs to reach it.

**Steps**

1. Run the upgrade on a project that still has the parameter.
2. Read the fix output for a replacement path.

**Before:** No fix exists, so no output mentions the removal. The user has no
pointer to the documented replacement.

**After:** The fix emits the link to the `MIGRATION.md` globals API section.
MIGRATION.md is unchanged by this branch; the checklist item is already checked
in the PR body.

**Evidence:** `MIGRATION.md:968-980`; `issues/storybook/storybook-37373-pr-body.md:36`.

## S4 — Unsafe edit is reported, not applied

**Setup:** A preview config builds `viewport` from a spread, so deleting a key
from the object cannot be proven safe.

**Steps**

1. Run the upgrade on that project.
2. The fix detects a spread inside `viewport` and declines the edit.
3. Read the failure entry in the upgrade report.
4. Re-open the file on disk.

**Before:** The upgrade ignores the file. No failure, no pointer, no change.

**After:** The file is listed as a failure with the reason; its bytes are
unchanged. A human decides the edit.

**Evidence:** `issues/storybook/storybook-37373-pr-body.md:31`; manual testing step 4.

## Boundaries

- Scope: preview configs and CSF meta/story objects. Other parameter shapes are
  not targeted.
- Files with a spread inside `viewport` are reported, not rewritten.
- No fork, push or PR. Publishing needs an explicit owner yes; the owner writes
  the PR message.
- No live consumer-project upgrade was run. Evidence is stub tests, gates and
  drafted manual steps.
- AI assistance disclosed: Claude (via OpenCode) wrote fix and tests; a human
  reviewed the diff and gates.
