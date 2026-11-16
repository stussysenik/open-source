# Mock treatments — index

One folder per open issue. Each folder is self-contained and read top to bottom:

1. `README.md` — problem, root cause, solution, scenario table, verification, named gaps, links.
2. `scenarios.md` — four full scenarios: setup, steps, before, after, evidence.
3. `mock.html` — zero-setup browser replay of those scenarios, with a before/after control.
4. `shot.png` — captured render of the mock in its default before-fix state.

Folder name is `<YYYY-MM-DD>-<repo>-<issue>`. The full contract is in
`docs/structure.md` under "Mock treatments". The exemplar is
`2026-11-16-paradev-9683/`.

| Repo / issue | Problem | Solution | State | Folder |
|---|---|---|---|---|
| Paradev #9271 | Collapsing Projects also unmounts Pinned | Render Pinned unconditionally; keep both Projects gates | Local, no PR | [9271](2026-11-16-paradev-9271/) |
| Paradev #6698 | Replayed PTY queries type junk into the shell | NUL-pad query bytes on the two catch-up paths | Local, no PR | [6698](2026-11-16-paradev-6698/) |
| Paradev #8930 | Markdown preview loses scroll on tab switch | Restore/reassert/save scroll in a dedicated hook | Local, no PR | [8930](2026-11-16-paradev-8930/) |
| Paradev #9039 | Changes file click ignores "open in tab" setting | Pure helper: setting wins over click policy | Local, no PR | [9039](2026-11-16-paradev-9039/) |
| Paradev #9683 | Close all ports kills chat sessions | Filter agent-owned listeners; recheck live tree | Local, no PR | [9683](2026-11-16-paradev-9683/) |
| Open Design #9481 | Design Files tab cannot close; freezes on large lists | Closable tab, row cap, deferred load, folder exclusion | Local, no PR | [9481](2026-11-16-open-design-9481/) |
| Argent #1969 | Cache-path artifact buffers whole response | Reuse `readCapped` with declared-size / 2 GiB cap | PR #2001 open | [1969](2026-11-16-argent-1969/) |
| Argent #1971 | Failed upload leaks archive read-stream fd | Destroy the stream in a catch around `fetch` | Local, no PR | [1971](2026-11-16-argent-1971/) |
| Storybook #37355 | ESLint plugin installed in the wrong package | Pass nearest `package.json` as `packageJsonInfo` | Local, no PR | [37355](2026-11-16-storybook-37355/) |
| Storybook #37373 | `defaultViewport` removed with no automigration | New fix removes it from preview and CSF objects | Local, no PR | [37373](2026-11-16-storybook-37373/) |
| Storybook #37377 | False TypeScript 7 warning from installed copy | Resolve the declared range with `preferDeclared` | PR #37488 open | [37377](2026-11-16-storybook-37377/) |
| Storybook #37381 | storySort error names `main.ts`, not the preview | Name `previewConfigPath` and link the guide | PR #37487 open | [37381](2026-11-16-storybook-37381/) |
| Storybook #37382 | Angular skills requirement undocumented | Add MIGRATION.md section and link the warning | Local, no PR | [37382](2026-11-16-storybook-37382/) |

Verification pass 2026-11-16: 13/13 mocks opened in a browser, 4 scenarios each,
every before and after verdict populated, zero `undefined`/`NaN`, clean console
on every page, 13 screenshots captured. No target-repo source was changed and
no PR, push or issue comment was made by this pass.
