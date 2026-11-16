# Technical trace — does the #9481 fix stop the freeze?

Date: 2026-11-16. Question from owner: "did we fix it?"

Scope: read-only trace in `~/Desktop/open-design` at `fdc80b8`. No code changed.

## What our change actually does

- `apps/web/src/components/FileWorkspace.tsx:3488-3490` — `designFilesTabActive`
  is now false when `tabsState.designFilesTabHidden` is true.
- `apps/web/src/components/FileWorkspace.tsx:4494` — `DesignFilesPanel` renders
  only inside that branch. A hidden tab therefore unmounts the panel.
- `apps/web/src/components/FileWorkspace.tsx:4177-4195` — the root tab becomes
  a closable `Tab`, or a reopen tab when hidden.
- `apps/web/src/components/FileWorkspace.tsx:1919-1937` — close sets the flag;
  activating Design Files clears it.
- `apps/web/src/state/projects.ts`, `apps/daemon/src/db.ts` — the flag survives
  save/load, so the choice is per project.

That fixes "cannot be closed" and "does not remember". It also avoids the
panel's render cost after the user closes the tab.

## What still happens on every project open

- `apps/web/src/components/ProjectView.tsx:5455-5463` — first-mount effect calls
  `refreshWorkspaceItems()` unconditionally, with no check of tab visibility.
- `apps/web/src/components/ProjectView.tsx:4964-4974` — that helper calls
  `refreshProjectFiles()` and `refreshLiveArtifacts()` in parallel.
- `apps/web/src/components/ProjectView.tsx:4888-4923` — `refreshProjectFiles`
  calls `fetchProjectFiles(project.id, { requireAuthoritative: true })`.
- `apps/web/src/providers/registry.ts:2228-2272` — `fetchProjectFiles` does one
  `GET /api/projects/:id/files` and returns the whole `ProjectFile[]`. There is
  no pagination, range, or lazy branch.
- `apps/web/src/components/ProjectView.tsx:5505-5517` — a second forced fresh
  fetch runs after the project event stream handshake.

Neither fetch consults `designFilesTabHidden`. The full file list is still
read on project open even for a project where the tab was closed.

## Verdict

1 PASS for the dismissability half of #9481; 1 FAIL for the freeze half.

We did not fix the reported large-project load cost. The user still pays the
full file listing on first open, and the panel still renders until they close
it. What we added is a persistent opt-out that stops the panel rendering on
subsequent opens — a mitigation, not the performance fix the title promises.

## Consequence for the PR

The description must say this in plain terms, or a maintainer can reject it as
incomplete: "This makes the Design Files tab dismissable and remembers the
choice per project. It does not change the file listing; lazy loading remains
open." If the maintainer wants the freeze fixed in the same PR, the scope has
to grow before publishing.

## Evidence boundary

This is a static trace of the local diff plus the surrounding load path. It was
not reproduced on a project with thousands of files. The claim is about what
the code does, not a measured performance number.
