---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 27c52bea9dadc1eb
inputs:
  - .claude/skills/walkthrough/SKILL.md
  - CLAUDE.md#Working methods
---

# Walk through a list

A walkthrough is the way Claude works any list that needs your decision, one item per message, and this page tells you, the principal (the person whose thinking is being forged), how to answer and what each answer does. The list may be findings of a review, challenges, open threads or anything else that asks for a verdict.

## When to use it

You do not start a walkthrough with a command. It runs whenever a list of items needs your decision, whatever produced the list. Findings, challenges, open threads, items still to be confirmed and the proposals of a source all run this way. An elicitation interview, where Claude draws out by questions what you have not yet put into words, runs the same way.

A conflict of a save is laid out in the same manner, one conflict per message. It has its own page: [Settle a conflict](settle-a-conflict.md).

## What you do

Answer each item with a single letter, or with the word in full:

```
a
```

The line that closes every item is:

```
(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

The exact words and letters are listed in [Verdict words](../reference/verdict-words.md). A letter counts only when it is your whole message.

## What happens

1. Claude puts one item in front of you and stops. You should now see one item and no other, never a table asking for every verdict at once.
2. The item carries three things, in this order:
   - what it says, with the situation or evidence behind it;
   - what would change, and for whom;
   - Claude's recommendation with its reason and, for `accept`, the concrete text that would be written.

   You should now see enough to decide without asking for an explanation.
3. Items come in order of weight, the heaviest first. You should now see the most important item before the minor ones.
4. The item ends in one proposition. It states what changes, or that nothing changes, and what is recorded. `accept` means yes to exactly that. You should now see the verdict line under it.
5. You answer with a verdict:
   - `accept`: agreed, the text goes in as shown.
   - `modify`: a discussion opens on the item, and the solution found is put forward to be accepted.
   - `question`: you ask about the open item. Nothing changes and nothing is written. Claude answers and closes the item again with the verdict line.
   - `reject`: not agreed, nothing changes, your reason is recorded.
   - `park`: not now. The item waits and comes back.
   - `obsolete`: no longer relevant, with a note on why. It is a further verdict, typed in full, because it has no letter.

   You should now see one line from Claude that names your verdict in full and says what it does.
6. After `m` alone Claude asks what you want changed. After `q` alone it asks what you want to ask. You should now see that one question.
7. The next message opens with that one line and carries the next item. A question from you keeps the current item open until you close it. A question is never taken as a modification or as a yes.

Your answers are carried in the conversation and written once, at the end of the round. Claude may add `write` to the verdict line when the round looks finished. You can also type `write` yourself.

### When Claude asks you to decide outside a list

The same line closes every question of Claude's that asks you to decide, in a walkthrough or outside it. That covers a step that needs your consent, a choice between options, an either/or and whether to write. Each is one proposition, and Claude's recommendation is what `accept` means. A message of yours that says yes and also asks something counts as `question`, not as consent. Only a question for information Claude lacks ends with the question alone.

### The write

On `write` Claude reflects the whole round back to you. On your yes it writes everything carried as one round. What each verdict writes:

- `accept` writes what the command that produced the list says, together with a closing record.
- `reject` writes a decision with your reason and its verdict line. A rejected item is not raised again.
- `park` writes a decision with your reason and its verdict line, naming what the item waits for.
- `obsolete` writes a decision with its verdict line and what made the item moot.

A state is changed by a newer record, never by deleting one. Until the write, everything agreed exists only in the conversation, and Claude says so.

## What you have afterwards

- The files changed by the accepted items, one version step for the whole round.
- A decision for each rejected, parked or obsolete item, with your reason.
- A fresh ledger, the file that holds the state of the project and is made from the documents at read time. It is made afresh after the write.
- No item raised a second time that you rejected.

## A worked example

Claude is working a list of findings from a review of a document in the project `example-project`. It puts the first one forward:

```
Finding 1 of 3: the second section promises "all recipients" but the
third names only the teams. As written, a colleague reading the
second section expects a delivery that the third does not give.

What would change: the second section, for every reader of it.

I recommend narrowing the second section, because the third states
the intended scope. The section would read: "Every team named in the
third section receives the summary."

Change the second section to this text and record the finding as
closed?

(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

You answer `q`. Claude asks what you want to ask. You write "Is a team a colleague?" Claude answers, changes nothing, and puts the same item again with the same line. You answer `a`.

Claude replies with one line, "Accepted: the second section is narrowed as shown; written at the round's end", and carries finding 2. When the three items are done, you type `write`. Claude reflects the round back, you confirm, and the files, the records and the fresh ledger are written.

## See also

- [Verdict words](../reference/verdict-words.md): the words and letters, exactly.
- [The working methods](../about/working-methods.md): why the one-item rule exists and how a hook holds it.
- [Settle a conflict](settle-a-conflict.md): the conflict of a save, laid out one conflict per message in the same way.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
