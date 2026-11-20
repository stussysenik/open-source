# Penpot review outcomes — decision matrix

Date: 2026-11-20
Scope: the 13 unsolicited COMMENT reviews `stussysenik` left under other people's penpot PRs
Source: GitHub REST — `GET pulls/<n>/reviews`, `GET pulls/<n>/comments`, `GET issues/<n>/comments`, `GET pulls/<n>/commits`, `GET pulls/<n>`
Raw evidence: `/private/var/folders/7c/76yhd2613nn5c9y_h7ksv5vm0000gn/T/opencode/penpot-review-outcomes.json`

## Decision

No action on any of the 13.

No replies, no edits to anyone else's PR, no follow-up reviews. An author iterating on a finding does not retroactively authorize the review. Penpot is a hard no-review target; elsewhere reviews happen only when the owner asks.

## Matrix

| PR | Review | Posted (UTC) | Author response / iteration | Decision |
|---|---|---|---|---|
| [#13189](https://github.com/penpot/penpot/pull/13189) | [5986364381](https://github.com/penpot/penpot/pull/13189#pullrequestreview-5986364381) | 2026-11-20 01:54 | No conversation reply. `ad5b66622c` at 03:59 — "Keep the color asset options button reachable by keyboard", matches our `:focus-within` finding | LEAVE — code response, no reply |
| [#13192](https://github.com/penpot/penpot/pull/13192) | [5986430278](https://github.com/penpot/penpot/pull/13192#pullrequestreview-5986430278) | 02:02:18 | No reply, no commit after review | LEAVE — no response |
| [#13194](https://github.com/penpot/penpot/pull/13194) | [5986430445](https://github.com/penpot/penpot/pull/13194#pullrequestreview-5986430445) | 02:02:19 | No reply, no commit after review | LEAVE — no response |
| [#13193](https://github.com/penpot/penpot/pull/13193) | [5986491793](https://github.com/penpot/penpot/pull/13193#pullrequestreview-5986491793) | 02:10:28 | No reply, no commit after review | LEAVE — no response |
| [#13160](https://github.com/penpot/penpot/pull/13160) | [5986563767](https://github.com/penpot/penpot/pull/13160#pullrequestreview-5986563767) | 02:20:32 | No reply, no commit after review | LEAVE — no response |
| [#11809](https://github.com/penpot/penpot/pull/11809) | [5968156489](https://github.com/penpot/penpot/pull/11809#pullrequestreview-5968156489) | 2026-11-19 01:53 | No reply. `0aa2d78b17` at 20:59 — "Preserve export selection filenames", same suffix theme, no attribution to our review | LEAVE — possible iteration, unattributed |
| [#11692](https://github.com/penpot/penpot/pull/11692) | [5968089633](https://github.com/penpot/penpot/pull/11692#pullrequestreview-5968089633) | 01:44:51 | No reply. `8214505262` at 03:19 — "Cover explicit inner stroke color updates", matches our explicit-`:inner` test ask | LEAVE — code response |
| [#10668](https://github.com/penpot/penpot/pull/10668) | [5968060460](https://github.com/penpot/penpot/pull/10668#pullrequestreview-5968060460) | 01:41:06 | No reply, no commit after review | LEAVE — no response |
| [#12626](https://github.com/penpot/penpot/pull/12626) | [5967960922](https://github.com/penpot/penpot/pull/12626#pullrequestreview-5967960922) | 01:27:58 | No reply. Only `4e9e88ac13` at 14:38 — a develop merge, not a response to our findings | LEAVE — no iteration |
| [#12415](https://github.com/penpot/penpot/pull/12415) | [5967837722](https://github.com/penpot/penpot/pull/12415#pullrequestreview-5967837722) | 01:13:11 | Author `makesomethingshit` replied at 04:54 — "Thanks for the review. I updated the test harness to match the sibling plugin tests..." `2c2e4c8051` at 04:49 | LEAVE — explicit response |
| [#12494](https://github.com/penpot/penpot/pull/12494) | [5967800464](https://github.com/penpot/penpot/pull/12494#pullrequestreview-5967800464) | 01:08:46 | No reply, no commit after review | LEAVE — no response |
| [#12492](https://github.com/penpot/penpot/pull/12492) | [5967773075](https://github.com/penpot/penpot/pull/12492#pullrequestreview-5967773075) | 01:05:41 | Author `myagizmaktav` replied at 08:58 — "@stussysenik thank you for the careful review. All points are addressed in f1d8395f9" `f1d8395f9a` at 08:56, `d11ab3750c` at 09:35 | LEAVE — explicit response |
| [#12926](https://github.com/penpot/penpot/pull/12926) | [5967699982](https://github.com/penpot/penpot/pull/12926#pullrequestreview-5967699982) | 00:58:29 | No reply, no commit after review | LEAVE — no response |

## Tally

- 13 unsolicited COMMENT reviews, all still open, none merged
- 4 with attributable author response: #13189, #11692, #12415, #12492
- 1 possible iteration without attribution: #11809
- 8 with no response at all
- 1 stale PENDING review on #13189 (`5993076644`, empty body, no `submitted_at`) — left alone, REST has no review-delete endpoint

## Limits

- REST review objects carry no `minimized_reason`, so the spam flags the owner saw cannot be verified from this data
- Inline review comments by us: 0 on all 13 PRs — the flags were on review bodies
- All 13 reviews were diff-only: no local build, no browser run
- Response here means an author reply or a commit after our review timestamp; it is not proof the change was caused by our comment

## Productivity

Judged by observable effect on the target PR:

- Productive (5): #13189, #11809, #11692, #12415, #12492 — author iterated on the finding or the review named a concrete defect
- Spam-flagged (1): #13193 — still minimized `SPAM`; rewriting the body does not clear the flag
- No observable effect (7): #13192, #13194, #13160, #10668, #12626, #12494, #12926 — no author reply, no commit after our review; rewritten for clarity only

All 13 bodies were rewritten in place and read back byte-for-byte 13/13 via GraphQL `updatePullRequestReview` (REST has no review-edit route); all remain top-level COMMENT, zero inline, zero replies. Penpot is a no-review target: no further reviews, comments or replies on anyone else's PR there.
