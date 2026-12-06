---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: dab5db990acfcd35
inputs:
  - .claude/skills/walkthrough/SKILL.md
  - CLAUDE.md#Working methods
---

# Verdict words

The verdict words are the words and letters the principal (the person whose thinking is forged) types in a walkthrough, or at a step that needs his word. This page lists them as they are typed.

## The verdict line

Claude closes every proposition with this line:

`(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`

| Word | Letter | What it does |
|---|---|---|
| `accept` | `a` | Agreed. The text goes in as shown. |
| `modify` | `m` | A discussion opens on the item. The solution found is put forward to be accepted. |
| `question` | `q` | You ask about the open item. Nothing changes and nothing is written. Claude answers and closes the item again with the verdict line. |
| `reject` | `r` | Not agreed. Nothing changes and the reason is recorded. |
| `park` | `p` | Not now. The item waits and comes back. |

## The single letters

- A letter is a verdict only when it is your whole message.
- After `m` alone, Claude asks what you want changed.
- After `q` alone, Claude asks what you want to ask.
- Claude's acknowledgement names the verdict in full and says what it does.

## Where the line closes a message

- Every step that needs your consent closes with the same line. That covers a write, a run, a commit and a change of a setting.
- Every question of Claude's that asks you to decide closes with the same line. That covers a choice between options, an either/or and whether to write.
- Claude's recommendation is what `accept` means.
- A message that says yes and carries a question is `question`, never consent.
- A question for information Claude lacks closes with the question alone, without the line.
- The same words serve every walkthrough, whatever produced the list. No command has words of its own.

## Other words

| Word | What it does |
|---|---|
| `obsolete` | The item is no longer relevant. It is recorded with a note why. It is not on the verdict line and is typed in full. |
| `write` | Orders a write of what is agreed. Claude reflects the round back and writes on your yes. It is added to the verdict line when the round looks finished. It is typed in full. |
| `??` | Alone at the end of your message, or as your whole message, it asks for Claude's honest opinion of what you have just written. Claude gives three points at most, marked as its own. Nothing is written or filed. |
| a closing word such as "done" | Ends a thought you sent in several pieces. Until it comes, Claude answers each piece with at most one line of acknowledgement. After it, the pieces are one input. |

## Letters and full words

No other word of the forge has a letter. `write`, `obsolete` and every command are typed in full.

## See also

- [Walk through a list](../use/walk-through-a-list.md): the procedure the words belong to.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
