# Scenarios — Paradev issue #8930

Read top to bottom. Each scenario states its setup, the exact steps, what the
unfixed build does, what the fixed build does, and the evidence that proves it.
The interactive version is `mock.html`.

## S1 — Scroll a long markdown file

**Setup:** A long markdown file is open in the center area;
`MarkdownPreviewView` is mounted with its own scroll container.

**Steps**

1. User scrolls the preview to `scrollTop = 1840`.
2. `CodeView` would call `savePaneScrollState` at this point.
3. `MarkdownPreviewView` never calls it; no cache write occurs.

**Before:** No cache entry exists for a markdown view. The only copy of
`scrollTop = 1840` lives in the mounted DOM node.

**After:** The wired hook saves on scroll under the `markdown` view key. The
cache now holds `scrollTop = 1840`.

**Evidence:** `useMarkdownPreviewScroll.test.tsx` — save-on-scroll behavior;
`paneScrollStateCache.test.ts` — 3 pass, 0 fail.

## S2 — Switch tab, return

**Setup:** The position from S1 is saved (after build) or unsaved (before
build). The user switches to another center tab and back.

**Steps**

1. Switching tabs unmounts the center-area tabs, destroying the scroll
   container.
2. Returning remounts `MarkdownPreviewView`.
3. The hook restores once per key on mount.
4. The hook reasserts the position after layout settles.

**Before:** Remount starts at `scrollTop = 0`. The position is lost.

**After:** Restore sets `scrollTop = 1840` on mount; the post-layout reassert
corrects any reflow drift. The reader lands where they left.

**Evidence:** Both hook tests failed before the hook existed. After the fix,
`useMarkdownPreviewScroll.test.tsx` 2 pass, 0 fail.

## S3 — Embedded markdown preview opts out

**Setup:** A markdown preview is embedded in a non-pane surface (no pane view
key). It should not participate in pane scroll persistence.

**Steps**

1. The embedded preview mounts without a `markdown` pane view key.
2. The hook checks the opt-out condition.
3. No save and no restore run; no cache entry is created.

**Before:** No hook exists, so no cache write occurs anyway.

**After:** The hook explicitly opts out. No cache entry is created and no
cross-surface position leak is possible.

**Evidence:** `useMarkdownPreviewScroll` opt-out branch; this is a constraint
that holds in both builds, not a behavior change for the reader.

## S4 — Diff-view half stays open

**Setup:** The other half of the issue concerns the diff view: a one-shot
restore fires before content settles, so the position drifts.

**Steps**

1. Switch away from a diff tab and back.
2. The one-shot restore runs before content settles.
3. Content reflows and the stored position no longer matches.

**Before:** Diff-view restore is wrong.

**After:** Unchanged. This fix covers markdown preview only. The upstream
issue stays open until the diff-view half is addressed.

**Evidence:** Scope note in the canonical record `issues/paradev/paradev-8930.md`;
no test or commit in this fix touches the diff-view path.

## Boundaries

- Scope is markdown preview scroll only; the diff-view half of the issue is not
  fixed and the issue remains open.
- No maintainer comment on the upstream issue; bot triage confirmed the gap.
  No PR cross-reference at check time.
- The cache type gains the `markdown` view id; its clear helper is exported for
  tests.
- Gates run from the desktop workspace: hook tests 2 pass / 0 fail, cache
  tests 3 pass / 0 fail, lint exit 0, typecheck 42/42.
