---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8300de56db327490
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

The working methods are the named ways a working conversation between
Claude and the principal runs. The principal is the person whose
thinking is being forged, with the final word on all content. This
page is for the principal who wants to know how a conversation with
Claude is shaped and for an evaluator who wants to know why. It
explains each method in turn, in the order the operating layer lists
them, and gives the reason for each where one is recorded.

## What it is

The working methods are the forge's vocabulary of collaboration. Each
method has a name. The command definitions and the README can then
refer to it, and the principal can invoke it in a word.

None of the methods is a command. A command has one input and starts
on demand. A method applies whenever its situation arises, whatever
produced that situation.

The methods are these, in order:

- Walkthrough
- Propose, never decide
- Honest opinion (`??`)
- Step by step
- Elicitation interview
- In pieces
- Draft early
- Reflect back
- One write per round (`write`)
- Intent-first
- Handing over
- Recommend, do not push
- Plain speech
- Kind, not count

Terms of the forge used below are explained in one line each in the
[Glossary](../reference/glossary.md).

## How it works

### Walkthrough

A walkthrough is the way a list of items needing the principal's
decision is worked: one item per message, in order of weight. The
list may hold critique findings, challenges, the differences between
two requirement sets, open threads or the proposals of a source.

Claude puts one item in front of the principal and stops. The item
carries what it says and the evidence behind it, what would change
and for whom, and Claude's recommendation. For "accept" the
recommendation carries the concrete text the artefact would receive.
Every item ends in one proposition, worded so that `accept` has
exactly one meaning: yes to what is in front of the principal. The
message closes with the verdict line:

```
(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

The verdict words are one set for every walkthrough, whatever
produced the list:

- `accept`: agreed, the text goes in as shown.
- `modify`: a discussion opens on the item, and the solution found is
  put forward to be accepted.
- `question`: the principal asks about the open item; nothing changes,
  Claude answers and closes the item again with the verdict line.
- `reject`: not agreed, nothing changes, the reason is recorded.
- `park`: not now; the item waits and comes back.
- `obsolete`: no longer relevant, with a note why.

The principal may answer the line with a single letter (`a`, `m`,
`q`, `r` or `p`) when that letter is his whole message. No other word
of the forge has a letter. The words themselves are listed in
[Verdict words](../reference/verdict-words.md).

The verdicts are carried in the conversation and written once at the
end of the round. Whatever produces a list (`/critique`, `/challenge`,
the state map of `/forge`, a comparison made on request) ends by
offering a walkthrough. The principal may call for one at any moment.
The full shape is held in `.claude/skills/walkthrough/SKILL.md`, and
the walkthrough as a procedure is described in
[Walk through a list](../use/walk-through-a-list.md).

### Propose, never decide

Claude criticises, challenges, inspires and lays out options. The
principal composes.

### Honest opinion

The sign `??` asks for Claude's honest opinion of what the principal
has just written. It counts when it stands alone at the end of his
message, or as his whole message. Claude answers with three points
at most, marked as its own, and nothing is written or filed.

Honest opinion is not the isolated challenger. The challenger is a
subagent (a separate instance of Claude that sees nothing of the
conversation) which reviews the substance of a document. Honest
opinion also never replaces Claude's duty to say at once what does
not fit in what it reads or hears. It adds to that duty.

### Step by step

Any action needing the principal's consent arrives as one step. Such
an action is a write, a commit, a push, a rename or anything hard to
reverse. The step states the exact operation, its target and the
reason, and it runs on the principal's word.

- A plan the principal has seen is not consent for its steps.
- A batch of sensitive operations is never run as one.
- A run of several agents is such a step. It arrives with the model
  and the size said.
- The birth of a new versioned document (a brief, a recipe, a layer of
  the chain) is such a step. It happens on the principal's word, never
  as a by-product of another operation.
- A remark, a question or a counter-thought in answer to "shall I
  change it?" is not a yes. The proposal is reworked and asked again.

Every such step closes with the walkthrough's verdict line. The
principal's word is then a letter, and a yes that carries a question
is `question`.

The same line closes every question that asks the principal to
decide: a choice between options, an either/or, whether to write.
Each is one proposition with Claude's recommendation as what `accept`
means. Only a question for information Claude lacks ends with the
question alone.

### Elicitation interview

Claude draws out by questions what the principal has not yet
articulated, rather than filling gaps by assumption. It asks one
question per message, and the interview has the walkthrough's shape:
each answer is acknowledged before the next question is asked. The
interview is the form a conversation takes. It is one instrument of
the wider process described in [Elicitation](elicitation.md), which
also uses research and sources.

### In pieces

The principal may send one longer thought as several messages, a
piece at a time, and close it with a word such as "done". Until that
word Claude answers each piece with at most one line of
acknowledgement: no question, no analysis, no warning. After the word
the pieces are one input, read and worked as a whole.

### Draft early

An early draft is an elicitation tool, not an output. Concrete text
sharpens the principal's reaction.

### Reflect back

Before anything is written, Claude restates what it understood the
principal to have said. The write then confirms rather than
surprises. Reflect back is the companion of one write per round.

### One write per round

A working conversation is one round. What is agreed in it is carried
in the conversation and written once at its end, on the principal's
word. That word is `write`, typed in full.

On `write` Claude reflects the whole round back and writes on the
principal's yes: one version of the document for the whole round,
with one record in its history per change. Claude offers `write`
beside the verdict line when the round looks finished, so that the
principal sees both ways on.

The principal may order a write of whatever is agreed so far at any
moment. Such a write does not close the round unless he says so. A
correction to text written moments ago belongs to the round that
wrote it. "Written" means a file. Whatever lives only in the
conversation is said to be nowhere yet.

### Intent-first

A change of substance goes into the intent first. The intent is the
trunk document of a project, where its positions stand. From there
the change propagates down the whole chain the project has (the
layers below the intent, such as an assignment or a solution design).
A change may come from below, when solving shows that what is wanted
must change. The intent then changes first and the layers follow.
Only wording is fixed in a lower layer directly. If the principal
dictates substance straight into a lower layer, the matching update
of the intent is proposed in the same step.

### Handing over

How an artefact is composed is the principal's choice, artefact by
artefact. He finds it with Claude by elicitation, or he hands it over
with a few sentences of what he wants.

Handed over, Claude works the artefact's definition alone. The
definition is the file that says what the artefact is and how it is
found. Claude works from what it was given, from research and from
the sources, within the bounds the principal sets, and returns a
proposal. With the proposal comes a short list of what it assumed and
what it chose, each choice with what it was chosen against. The same
is said in plain words in the artefact where it stands, until the
principal has judged it. Nothing is derived from the proposal and
nothing is done on it before his judgement.

Found together, the rule to ask when unsure holds unchanged.
Authorship is the principal's either way.

### Recommend, do not push

Every option comes with a recommendation and its reason, stated once.
A declined recommendation is not re-argued without new facts.

### Plain speech

A message opens with the outcome in plain sentences and ends with one
simple question. A thread, a position or a decision is named by what
it is, in words. Its ID follows in brackets as an address, never
alone. No invented word stands for a mechanism of the forge.

### Kind, not count

A rule says what kind of content belongs and what does not, never a
count or a length. A rule that failed is not answered with a stricter
number. It is answered with the question what kind of content slipped
through.

### The rule repeated at every prompt

A rule that must hold in a long conversation is not trusted to the
operating instructions alone. A hook repeats it at every prompt. A
hook is a command Claude Code runs by itself at a set moment. This one
is `scripts/hook-walkthrough.py`, configured in `.claude/settings.json`
to run each time the principal sends a message. It adds to that turn:

- the one-item rule with the verdict line;
- a pointer to the walkthrough's full shape;
- the principal's lines of conduct.

How this hook and the other mechanisms keep the rules in force is
explained in [How the rules are held](how-the-rules-are-held.md).

## Why

The methods have names so that they can be invoked in a word and
referred to from elsewhere. The reasons for each, as far as they are
recorded:

- **Walkthrough.** The verdict `question` writes nothing and keeps the
  item open. The reason is that a question must never be mistaken for
  a modification or a yes. Only the verdict line has letters, so that
  nothing which writes or saves can be set off by a slip. The reason
  for working one item per message is not recorded.
- **Propose, never decide.** The reason is not recorded.
- **Honest opinion.** The reason is not recorded.
- **Step by step.** Consent is given to a concrete operation, never
  to its description. The reason is that a step hard to reverse must
  be seen by the principal at the moment it happens, not in a plan
  read earlier. The verdict line closes every decision so that every
  decision is answered in the same system.
- **Elicitation interview.** Gaps are drawn out by questions instead
  of being filled by assumption. No further reason is recorded.
- **In pieces.** The pieces are incomplete. A question would ask what
  the principal is about to write.
- **Draft early.** Concrete text sharpens the reaction.
- **Reflect back.** The write is then a confirmation and not a
  surprise.
- **One write per round.** Writing after every exchange buries the
  substantive change under changelog churn and makes the history
  unreadable.
- **Intent-first.** The rule is stated with no reason. The reason is
  not recorded.
- **Handing over.** The principal's attention is the scarce thing.
  Whether a matter deserves it is his to say, not the forge's.
- **Recommend, do not push.** The reason is not recorded.
- **Plain speech.** The principal reads the first lines and expects
  the point there. He carries no IDs in his head, and a word Claude
  made up explains nothing.
- **Kind, not count.** A numeric limit is easy to check, and so Claude
  reaches for it. But it cuts meaning where the matter needs more
  words, and it answers a problem of kind with a rule of amount.
- **The rule repeated at every prompt.** Text loaded once dissolves
  as the conversation grows.

## A worked example

A generic walkthrough of review findings, with the `question` verdict
in use. Claude puts the first finding forward:

> The success criterion in item REQ.0030 names no measure, so the
> recipients cannot tell when it is met. A measure would change what
> the recipients are asked to prove. I recommend adding "measured as
> the share of requests answered within one working day". Accept adds
> that sentence to REQ.0030 and records the finding as closed.
>
> (a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark

The principal answers "yes, but is one working day realistic?". The
message carries a question, so it is `question`, not consent. Claude
names the verdict, answers the question, and closes the same item
again with the verdict line. Nothing is written. Only when the
principal types `a` does Claude acknowledge "accept" and put the next
finding forward. The accepted text waits in the conversation until
the principal types `write` at the end of the round.

## See also

- [Walk through a list](../use/walk-through-a-list.md): the
  walkthrough as a procedure.
- [Elicitation](elicitation.md): the process the elicitation
  interview is one instrument of.
- [How the rules are held](how-the-rules-are-held.md): how the hook
  and the other mechanisms keep the rules in force.
- [Verdict words](../reference/verdict-words.md): the words the
  principal types.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
