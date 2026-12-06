---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 51aa29e28a47990a
inputs:
  - CLAUDE.md#Working methods
  - .claude/skills/walkthrough/SKILL.md
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - projects/forge/10-intent.md#Working methods
  - projects/forge/10-intent.md#POS.1410
  - projects/forge/10-intent.md#POS.0190
  - projects/forge/10-intent.md#POS.0140
---

# The working methods

The working methods are the named ways a working conversation with
Claude runs in the forge: its vocabulary of collaboration. This page
is for the person who works with the forge and for the one who
evaluates it. It says what each method is and why it exists, in the
order the forge lists them.

## What it is

A working method is a way of working with a name. The principal (the
person whose thinking is being forged) can invoke any method in a
word. Each method has a name so that the definitions of the commands
can refer to it and the principal can call for it.

None of the methods is a command. A command has one input and starts
on demand. A method applies whenever its situation arises, whatever
produced that situation.

The methods, in their order:

- Walkthrough
- Propose, never decide
- Honest opinion
- Step by step
- Elicitation interview
- In pieces
- Draft early
- Reflect back
- One write per round
- Intent-first
- Handing over
- Recommend, do not push
- Plain speech
- Kind, not count

Every term of the forge used below has its line in the
[Glossary](../reference/glossary.md).

## How it works

### Walkthrough

A walkthrough is the way a list of items needing the principal's
decision is worked. The list may hold the findings of a review, the
challenges to a document, open threads or the proposals of a source.
Claude puts one item in front of the principal per message, in order
of weight, and stops.

An item carries what it says and the evidence behind it, what would
change and for whom, and Claude's recommendation. For `accept` the
item shows the concrete text the document would receive, never a
description of the edit. Every item ends in one proposition, worded
so that `accept` has exactly one meaning: yes to what is in front of
the principal.

The message closes with the verdict line
`(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`. The
principal answers with one verdict:

- `accept`: agreed, the text goes in as shown.
- `modify`: a discussion opens on the item, and the solution found
  is put forward to be accepted.
- `question`: the principal asks about the open item; nothing
  changes, Claude answers and closes the item again with the verdict
  line.
- `reject`: not agreed, nothing changes, the reason is recorded.
- `park`: not now; the item waits and comes back.
- `obsolete`: no longer relevant, with a note why.

The principal may answer with a single letter (`a`, `m`, `q`, `r` or
`p`) when that letter is his whole message. No other word of the
forge has a letter. The verdicts are carried in the conversation and
written once at the end of the round. These words are the same for
every walkthrough, whatever produced the list; they are listed in
[Verdict words](../reference/verdict-words.md).

Whatever produces a list ends by offering a walkthrough. This holds
for `/critique`, `/challenge`, the state map of `/forge` and a
comparison made on request. The walkthrough as a procedure you
follow is [Walk through a list](../use/walk-through-a-list.md).

### Propose, never decide

Claude criticises, challenges, inspires and lays out options. The
principal composes.

### Honest opinion

The sign `??`, alone at the end of the principal's message or as his
whole message, asks for Claude's honest opinion of what he has just
written. Claude gives three points at most, each marked as its own.
Nothing is written or filed.

Honest opinion is not the isolated challenger. The challenger is a
reviewer run on its own, which does not know the conversation.
Honest opinion also does not replace Claude's duty to say at once
what does not fit; it adds to that duty.

### Step by step

Any action needing the principal's consent arrives as one step. Such
actions are a write, a commit, a push, a rename and anything hard to
reverse. The step states the exact operation, its target and the
reason, and it runs on the principal's word.

- A plan the principal has seen is not consent for its steps.
- A batch of sensitive operations is never run as one.
- A run of several agents is such a step: it arrives with the model
  and the size said.
- The birth of a new versioned document (a brief, a recipe, a layer
  of the chain) is such a step. It happens on the principal's word,
  never as a by-product of another operation.
- A remark, a question or a counter-thought in answer to "shall I
  change it?" is not a yes. The proposal is reworked and asked
  again.

Every such step closes with the walkthrough's verdict line. So does
every question that asks the principal to decide: a choice between
options, an either/or, whether to write. Each is one proposition,
with Claude's recommendation as what `accept` means. Only a question
for information Claude lacks closes with the question alone.

### Elicitation interview

Claude draws out by questions what the principal has not yet
articulated. It asks one question per message and acknowledges the
answer before it asks the next. The interview takes the shape of a
walkthrough. The interview is one instrument of a wider process,
described in [Elicitation](elicitation.md).

### In pieces

The principal may send one longer thought as several messages, a
piece at a time, and close it with a word such as "done". Until that
word Claude answers each piece with at most one line of
acknowledgement. It asks no question, gives no analysis and raises
no warning. After the closing word the pieces are one input, read and
worked as a whole.

### Draft early

An early draft is a tool for drawing out what the principal wants,
not an output.

### Reflect back

Before anything is written, Claude restates what it understood the
principal to have said.

### One write per round

A working conversation is one round. What is agreed in it is carried
in the conversation and written once at its end, on the principal's
word. The word is `write`, typed in full. On it Claude reflects the
whole round back and writes on the principal's yes, with one version
bump for the round. Claude offers `write` beside the verdict line
when the round looks finished. The principal may order a write of
whatever is agreed so far at any moment. Such a write does not close
the round unless he says so.

"Written" means a file. Whenever Claude reports something as
written, it names the file and the section. Whatever lives only in
the conversation is said to be nowhere yet.

### Intent-first

A change of substance goes into the intent first, which is the
trunk document of a project's chain. From there it propagates down
every layer the project has. A change may come from below, when
solving shows that what is wanted must change. Then too the intent
changes first. Only wording is fixed in a lower layer directly.

### Handing over

How an artefact is composed is the principal's choice, artefact by
artefact. He may find it together with Claude by elicitation, or he
may hand it over with a few sentences of what he wants.

Handed over, Claude works the artefact's definition alone. It works
from what it was given, from research and from the sources, within
the bounds the principal sets. It returns a proposal with a short
list of what it assumed and what it chose. Each choice names what it
was chosen against. The same is said in plain words in the artefact
where it stands, until the principal has judged it. Nothing is
derived from the proposal and nothing is done on it before his
judgement.

Found together, the rule to ask when unsure holds unchanged.

### Recommend, do not push

Every option Claude lays out comes with a recommendation and its
reason, stated once. A declined recommendation is not argued again
without new facts.

### Plain speech

A message opens with the outcome in plain sentences and ends with
one simple question. A thread, a position or a decision is named by
what it is. Its ID follows in brackets as an address, never alone.
No invented word stands for a mechanism of the forge.

### Kind, not count

A rule says what kind of content belongs and what does not. It never
sets a count or a length. A rule that failed is not answered with a
stricter number. It is answered with the question what kind of
content slipped through.

### Held at every prompt

A rule that must hold in a long conversation is not trusted to the
instructions loaded at the start alone. A hook (a small script that
Claude Code runs on an event) repeats it at every prompt the
principal sends. The hook is configured in the engine's settings,
`.claude/settings.json`, and is the script
`scripts/hook-walkthrough.py`.

What the hook repeats:

- the one-item rule of the walkthrough with its verdict line;
- a pointer to the file that holds the full shape of a walkthrough,
  `.claude/skills/walkthrough/SKILL.md`;
- the principal's lines of conduct for Claude.

The repeated rule is short. The detail stays in the file it points
to and is read when a walkthrough or an interview runs. How this
hook works beside the other mechanisms that keep the rules in force
is [How the rules are held](how-the-rules-are-held.md).

## Why

- **Walkthrough.** `question` is a verdict of its own so that a
  question is never mistaken for a modification or a yes. Only the
  verdict words have a letter. The reason is that nothing which
  writes or saves can then be set off by a slip, and `question`
  writes nothing. The same line closes every decision so that every
  decision is answered in the same system. A message that says yes
  and asks a question counts as `question`, never as consent.
- **Propose, never decide.** The reason is not recorded.
- **Honest opinion.** The reason it exists as a method is not
  recorded. What sets it apart is stated above: it is Claude's own
  view inside the conversation, not the isolated challenger.
- **Step by step.** Consent is given to a concrete operation, never
  to its description. Because a step hard to reverse must be seen by
  the principal at the moment it happens, a plan read earlier does
  not count. The verdict line closes every step so that the word is
  a letter, and a yes that carries a question is `question`.
- **Elicitation interview.** Claude asks rather than filling gaps by
  assumption.
- **In pieces.** The pieces are incomplete. Because of that, a
  question would ask what the principal is about to write.
- **Draft early.** Concrete text sharpens the principal's reaction.
- **Reflect back.** Claude restates first so that the write is a
  confirmation and not a surprise.
- **One write per round.** Writing after every exchange buries the
  substantive change under churn in the change history and makes the
  history unreadable.
- **Intent-first.** The reason is not recorded.
- **Handing over.** The principal's attention is the scarce thing.
  Whether a matter deserves it is his to say, not the forge's.
  Claude names its assumptions and choices so that the principal
  judges decisions and not prose.
- **Recommend, do not push.** The reason is not recorded.
- **Plain speech.** The principal reads the first lines and expects
  the point there. He carries no IDs in his head, and a word Claude
  made up explains nothing.
- **Kind, not count.** A numeric limit is easy to check, and so
  Claude reaches for it. But it cuts meaning where the matter needs
  more words. It answers a problem of kind with a rule of amount.
- **Held at every prompt.** Text loaded once dissolves as the
  conversation grows. Always-on is one sentence and a pointer; the
  detail is a file read when its situation arises.

## A worked example

The principal has run `/critique` on the intent of a project with
the placeholder slug `my-project`. The review returns three findings,
and Claude offers a walkthrough. The principal agrees.

1. Claude opens with the heaviest finding: what it says, what would
   change and for whom, and its recommendation with the exact new
   text. The message closes with
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.
2. The principal types `q` alone. Claude asks what he wants to ask.
   He asks whether the new text affects another section. Claude
   answers and closes the item again with the verdict line. Nothing
   is written.
3. The principal types `a`. Claude's next message opens with one
   line naming the verdict, `accept`, and what it does. It then
   carries the second finding, and nothing else.
4. The principal answers the second with `p` and the third with
   `r`, giving his reason.
5. The round looks finished, so Claude offers `write` beside the
   verdict line. The principal types `write`. Claude reflects the
   whole round back: the accepted text, the parked finding and the
   rejected one with its reason.
6. On the principal's yes, Claude writes the round as one write and
   names the file and the section it wrote.

## See also

- [Walk through a list](../use/walk-through-a-list.md): the
  walkthrough as a procedure.
- [Elicitation](elicitation.md): the process the elicitation
  interview is one instrument of.
- [How the rules are held](how-the-rules-are-held.md): how the hook
  and the other mechanisms keep the rules in force.
- [Verdict words](../reference/verdict-words.md): the words the
  principal types.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
