---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: f3af468bce8149a8
inputs:
  - .claude/skills/walkthrough/SKILL.md
  - CLAUDE.md#Working methods
---

# Verdict words

This page lists the words and letters the principal (whoever's thinking is being forged) types in a walkthrough (a list worked one item per message) or at a step that needs his word, exactly as Claude reads them. It is for the person who answers Claude's propositions. The procedure the words belong to is in [Walk through a list](../use/walk-through-a-list.md); the terms of the forge are in the [Glossary](glossary.md).

## The verdict line

Every proposition closes with this line, copied exactly:

`(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`

| Word | Letter | What it does |
| --- | --- | --- |
| `accept` | `a` | Agreed. The text goes in as shown. |
| `modify` | `m` | A discussion opens on the item. The solution found is put forward to be accepted. |
| `question` | `q` | The principal asks about the open item. Nothing changes and nothing is written. Claude answers and closes the item again with the verdict line. |
| `reject` | `r` | Not agreed. Nothing changes and the reason is recorded. |
| `park` | `p` | Not now. The item waits and comes back. |
| `obsolete` | none | No longer relevant, with a note why. |

`obsolete` is not on the verdict line. It is typed in full.

## The single letters

- `a`, `m`, `q`, `r` and `p` answer the verdict line when the letter is the whole message.
- After `m` alone, Claude asks what the principal wants changed.
- After `q` alone, Claude asks what he wants to ask.
- Claude's acknowledgement names the verdict in full and says what it does.

## Where the verdict line closes a message

- Every step that needs the principal's consent closes with the verdict line.
- Every question of Claude's that asks the principal to decide closes with the verdict line. Claude's recommendation is what `accept` means.
- A message that says yes and carries a question is `question`.
- A question for information Claude lacks closes with the question alone, without the verdict line.

## Other words

| Word | What it does |
| --- | --- |
| `write` | Orders a write of what is agreed. Claude reflects the whole round back and, on the principal's yes, writes everything carried as one round. |
| `??` | Alone at the end of the principal's message, or as his whole message, asks for Claude's honest opinion of what he has just written: three points at most, marked as Claude's own, nothing written or filed. |
| a closing word such as "done" | Ends a thought sent in pieces. Until it, Claude answers each piece with at most one line of acknowledgement. After it, the pieces are one input. |

## Letters and full words

No other word of the forge has a letter. `write`, `obsolete` and every command are typed in full.

## See also

- [Walk through a list](../use/walk-through-a-list.md): the procedure the words belong to.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
