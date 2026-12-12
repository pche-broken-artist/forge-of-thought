---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 1b682187fcb897f5
inputs:
  - .claude/skills/walkthrough/SKILL.md
  - CLAUDE.md#Working methods
---

# Walk through a list

This page describes the walkthrough, the way Claude works any list
that needs your decision (findings, challenges, threads and the like)
one item at a time. It is for you as the principal, the person whose
thinking is being forged and who has the final word on every item.

## When to use it

You do not start a walkthrough by a command. It runs whenever a list
of items needs your decision, whatever produced the list: a critique,
a challenge, a check, open threads, differences between two sets of
requirements, or the proposals of a source. Whatever produces such a
list ends by offering a walkthrough. The elicitation interview, in
which Claude draws out by questions what you have not yet put into
words, runs the same way.

## What you do

You answer each item with a verdict. The line that closes every item
is:

```
(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

You answer with the word or with its single letter (`a`, `m`, `q`,
`r` or `p`), when that letter is your whole message. When the round
looks finished, Claude adds `write` to the line. When you want
the round written, you type `write`.

## What happens

1. Claude puts one item in front of you and stops.

   An item carries, in this order:
   - what it says and the evidence or situation behind it, in a few
     sentences;
   - what would change and for whom;
   - Claude's recommendation with its reason and, for `accept`, the
     concrete text the artefact would receive.

   The items come in order of weight. A table asking for every
   verdict at once, or a questionnaire of several questions, is never
   put in front of you.

   You should now see one item, one proposition and the verdict
   line.

2. You give your verdict. The proposition is worded so that `accept`
   means one thing: yes to what is in front of you.

   - `accept`: agreed, the text goes in as shown.
   - `modify`: a discussion opens on the item, and the solution found
     is put forward to be accepted.
   - `question`: you ask about the open item. Nothing changes and
     nothing is written. Claude answers and closes the item again
     with the verdict line. A question is never read as a
     modification or a yes.
   - `reject`: not agreed, nothing changes, your reason is recorded.
   - `park`: not now. The item waits and comes back.
   - `obsolete`: no longer relevant, with a note why.

   After `m` alone Claude asks what you want changed. After `q` alone
   it asks what you want to ask. Only these five carry a letter:
   `write`, `obsolete` and every command are typed in full.

   You should now see a one-line acknowledgement that names your
   verdict in full and says what it does.

3. The next message carries that acknowledgement and the next item,
   nothing else. While you have a question open, the item stays open
   until you close it.

   You should now see the next item, or the same item again with the
   verdict line, after your question is answered.

4. At the round's end you type `write`. Claude reflects the whole
   round back to you first and, on your yes, writes everything
   carried as one round.

   You should now see Claude name the files and sections it wrote.

## Questions outside a list

The same line closes every question of Claude's that asks you to
decide, in a walkthrough or outside it. That covers a step that needs
your consent, a choice between options, an either/or and the
question whether to write. Each is one proposition, with Claude's
recommendation as what `accept` means. A yes that carries a question
is `question`, not consent. Only a question for information Claude
lacks ends with the question alone.

## What you have afterwards

Until the write, everything you agreed lives in the conversation only
and is nowhere yet; Claude says so. At the write:

- `accept` writes what the command that produced the list says (the
  fix) and a closing record.
- `reject` writes a decision with your reason and its verdict line.
  A rejected item is not raised again.
- `park` writes a decision with its verdict line, which says what the
  item waits until.
- `obsolete` writes a decision with its verdict line and what made
  the item moot.

A state is changed by a newer record or verdict, never by deleting
one. Afterwards the ledger (the table of every document's state,
made afresh each time it is read) is made again, so that it shows
the new states.

## A worked example

Claude has a list of three findings from a review of a document
`<slug>`. It opens with the heaviest.

```
Finding 1 of 3: the success criteria name no measure.

The Objective says the process should be "faster", and no criterion
says by how much or against what. Recipients could not tell whether
they had met it. If it changes, the recipients get a target they can
check.

Recommendation: add a criterion. Reason: without it "faster" cannot
be reviewed. The text would be: "The median turnaround falls below
two working days."

Shall I add this criterion and record the finding as closed?

(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

You answer `q` and then ask where the two days come from. Claude
answers, changes nothing and closes the item again with the same
line. You answer `r`, because the delegation of measures to the
recipients is deliberate. Claude acknowledges in one line that the
finding is rejected, with your reason carried to the write, and
opens finding 2. When the three are done, you type `write`; Claude
reflects the round back, you say yes, and the decision for the
rejected finding is written with your reason.

## If something goes wrong

- You send a verdict together with a question: Claude reads it as
  `question`, answers, and asks again.
- You change your mind before the write: say so, and the later
  verdict stands, because nothing is written until `write`.
- A rejected item is raised again: it should not be, since the
  rejection is a recorded decision. The reason for any other
  failure is not recorded.

## See also

- [Verdict words](../reference/verdict-words.md): the words and
  letters, exactly.
- [The working methods](../about/working-methods.md): why the
  one-item rule exists and how a hook holds it.
- [Settle a conflict](settle-a-conflict.md): the conflict of a save,
  laid out one conflict per message in the same way.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
