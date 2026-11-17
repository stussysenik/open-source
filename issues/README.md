# Issues

One file per issue, kept like a Linear ticket: links, context, dated activity,
decision, outcome. This is the record to reopen when you come back later.
Every PR link below is paired with the issue it closes. PR body drafts bind
their issue in the first line with `Closes #n`.

| ID | Repo | Title | Status | Issue | PR | Record |
|---|---|---|---|---|---|---|
| 9271 | `ParadevAI/Paradev` | Pinned section hides when Projects collapses | PR open | [issue](https://github.com/ParadevAI/Paradev/issues/9271) | [#9821](https://github.com/ParadevAI/Paradev/pull/9821) | [paradev-9271.md](paradev-9271.md) |
| 6698 | `ParadevAI/Paradev` | Replayed terminal queries type junk into the shell | local commit | [issue](https://github.com/ParadevAI/Paradev/issues/6698) | — | [paradev-6698.md](paradev-6698.md) |
| 9288 | `ParadevAI/Paradev` | Late identification replies land in tmux as typed input | local commit | [issue](https://github.com/ParadevAI/Paradev/issues/9288) | — | [paradev-9288.md](paradev-9288.md) |
| 9683 | `ParadevAI/Paradev` | Close all ports kills chat sessions | local commit | [issue](https://github.com/ParadevAI/Paradev/issues/9683) | — | [paradev-9683.md](paradev-9683.md) |
| 8930 | `ParadevAI/Paradev` | Markdown preview loses scroll position | local commit | [issue](https://github.com/ParadevAI/Paradev/issues/8930) | — | [paradev-8930.md](paradev-8930.md) |
| 9039 | `ParadevAI/Paradev` | Changes sidebar file click ignores open target | local commit | [issue](https://github.com/ParadevAI/Paradev/issues/9039) | — | [paradev-9039.md](paradev-9039.md) |
| 4987 | `ParadevAI/Paradev` | Agent wrappers resolve themselves as the real binary | blocked | [issue](https://github.com/ParadevAI/Paradev/issues/4987) | [#9489](https://github.com/ParadevAI/Paradev/pull/9489) (upstream, not ours) | [paradev-4987-blocked.md](paradev-4987-blocked.md) |
| 9669 | `ParadevAI/Paradev` | Wrapped or truncated link does not work | deferred | [issue](https://github.com/ParadevAI/Paradev/issues/9669) | — | link only, no record yet |
| 37377 | `storybookjs/storybook` | CLI uses the declared TypeScript version for docgen | PR open | [issue](https://github.com/storybookjs/storybook/issues/37377) | [#37488](https://github.com/storybookjs/storybook/pull/37488) | [storybook-37377.md](storybook-37377.md) |
| 37381 | `storybookjs/storybook` | storySort migration error names the preview file | PR open | [issue](https://github.com/storybookjs/storybook/issues/37381) | [#37487](https://github.com/storybookjs/storybook/pull/37487) | [storybook-37381.md](storybook-37381.md) |
| 37355 | `storybookjs/storybook` | eslintPlugin installs the plugin in the wrong package | local commit | [issue](https://github.com/storybookjs/storybook/issues/37355) | — | [storybook-37355.md](storybook-37355.md) |
| 1969 | `software-mansion/argent` | Cache-path artifact buffers the whole response | PR open | [issue](https://github.com/software-mansion/argent/issues/1969) | [#2001](https://github.com/software-mansion/argent/pull/2001) | [argent-1969.md](argent-1969.md) |
| 1971 | `software-mansion/argent` | Failed upload leaks the archive read stream fd | PR open | [issue](https://github.com/software-mansion/argent/issues/1971) | [#2002](https://github.com/software-mansion/argent/pull/2002) | [argent-1971.md](argent-1971.md) |
| 9481 | `open-design` | Design Files tab cannot be closed | PR open #9490 | [issue](https://github.com/nexu-io/open-design/issues/9481) | [#9490](https://github.com/nexu-io/open-design/pull/9490) | [open-design-9481.md](open-design-9481.md) |
| 3251 | `software-mansion/TypeGPU` | Array to array conversion emits invalid WGSL | local commit | [issue](https://github.com/software-mansion/TypeGPU/issues/3251) | — | [typegpu-3251.md](typegpu-3251.md) |

Related to TypeGPU #3251: [#2521](https://github.com/software-mansion/TypeGPU/issues/2521)
`fix: Array casts` — same root cause, still open. Keep both linked in any PR.

Prior attempts at #3251: [#3302](https://github.com/software-mansion/TypeGPU/pull/3302)
(wrong approach, maintainer-closed) and
[#3323](https://github.com/software-mansion/TypeGPU/pull/3323) (correct
throw-based fix, closed by its own author after bot-only review).

Storybook #37355, #37373 and #37382 have no PR from our fork. Open Design
#9481 is open as #9490. Pushing or replying stays an owner gate.

## PR body drafts

| Issue | Draft | PR |
|---|---|---|
| [#37373](https://github.com/storybookjs/storybook/issues/37373) | [storybook-37373-pr-body.md](storybook-37373-pr-body.md) | local only |
| [#37382](https://github.com/storybookjs/storybook/issues/37382) | [storybook-37382-pr-body.md](storybook-37382-pr-body.md) | local only |
| [#37355](https://github.com/storybookjs/storybook/issues/37355) | [storybook-37355-pr-body.md](storybook-37355-pr-body.md) | local only |
| [#37377](https://github.com/storybookjs/storybook/issues/37377) | [storybook-37377-pr-body.md](storybook-37377-pr-body.md) | [#37488](https://github.com/storybookjs/storybook/pull/37488) |
| [#37381](https://github.com/storybookjs/storybook/issues/37381) | [storybook-37381-pr-body.md](storybook-37381-pr-body.md) | [#37487](https://github.com/storybookjs/storybook/pull/37487) |
| [#3251](https://github.com/software-mansion/TypeGPU/issues/3251) | [typegpu-3251-pr-body.md](typegpu-3251-pr-body.md) | local only — [packet](typegpu-3251-pr.md) |
| [#9481](https://github.com/nexu-io/open-design/issues/9481) | [open-design-9481-pr-body.md](open-design-9481-pr-body.md) | [#9490](https://github.com/nexu-io/open-design/pull/9490) |

Status values: `triaged`, `ready for code`, `local commit`, `in progress`,
`PR open`, `blocked`, `merged`, `closed not merged`.

Issue records are append-only in their activity log. The status field and the
links at the top are mutable views. A changed mind is a new dated activity line
that marks the old one superseded.
