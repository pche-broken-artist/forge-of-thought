---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 64be1dbde4c65e2b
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

The working methods are the named ways a working conversation
between Claude and the principal runs. The principal is the person
whose thinking is being forged, with the final say on all content.
This page is for the user who works with the forge and for the
evaluator who wants to know how it behaves in a conversation. It
says what each method is and why it exists, in the order the forge
lists them.

## What it is

The working methods are the forge's vocabulary of collaboration.
Each has a name. Because of the name, the command definitions can
refer to a method and the principal can invoke one in a word.

None of the methods is a command. A command has one input and
starts on demand. A method applies whenever its situation arises,
whatever produced that situation.

The methods are these, in the forge's own order:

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

The words the principal types in answer to Claude are listed in
[Verdict words](../reference/verdict-words.md), and every term of
the forge has its line in the [Glossary](../reference/glossary.md).

## How it works

### Walkthrough

A walkthrough is the way any list of items that needs the
principal's decision is worked. The list may hold critique
findings, challenges, the differences between two requirement sets,
open threads or the proposals of a source. The items are worked one
per message, in order of weight.

Claude puts one item in front of the principal and stops. The item
carries, in this order:

1. what the item says and the evidence behind it;
2. what would change and for whom;
3. the recommendation with its reason, and for `accept` the concrete
   text the artefact would receive.

Every item ends in one proposition. It is worded so that `accept`
has exactly one meaning: yes to what is in front of the principal.
The message closes with the verdict line
`(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.

The verdict words are one set for every walkthrough:

- `accept`: agreed, the text goes in as shown.
- `modify`: a discussion opens on the item, and the solution found
  is put forward to be accepted.
- `question`: the principal asks about the open item. Nothing
  changes and nothing is written. Claude answers and closes the item
  again with the verdict line.
- `reject`: not agreed, nothing changes, the reason is recorded.
- `park`: not now. The item waits and comes back.
- `obsolete`: no longer relevant, with a note why.

The principal may answer with a single letter, `a`, `m`, `q`, `r` or
`p`, when that letter is his whole message. No other word of the
forge has a letter. The next message opens with one line naming the
verdict in full and then carries the next item.

The verdicts are carried in the conversation and written once at
the round's end. Whatever produces a list ends by offering a
walkthrough: `/critique`, `/challenge`, the state map of `/forge` and
a comparison made on request. The principal may also call for one at
any moment. The steps of a walkthrough as you run it are on
[Walk through a list](../use/walk-through-a-list.md).

### Propose, never decide

Claude criticises, challenges, inspires and lays out options. The
principal composes.

### Honest opinion

The sign `??` asks for Claude's honest opinion of what the principal
has just written. It works alone at the end of his message or as his
whole message. Claude answers with three points at most, marked as
its own. Nothing is written or filed.

Honest opinion is not the isolated challenger. The challenger is a
reviewer that runs as a subagent (a separate agent that sees nothing
of the conversation). Honest opinion is Claude's own view, from
inside the conversation. It never replaces Claude's duty to say at
once what does not fit. It adds to that duty.

### Step by step

Any action that needs the principal's consent arrives as one step.
Such actions are a write, a commit, a push, a rename and anything
hard to reverse. The step states the exact operation, its target and
the reason, and it runs on the principal's word.

- A plan the principal has seen is not consent for its steps.
- A batch of sensitive operations is never run as one.
- A run of several agents is such a step. It arrives with the model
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
answer before the next. The shape is the walkthrough's. The
interview is one instrument of the process described in
[Elicitation](elicitation.md).

### In pieces

The principal may send one longer thought as several messages, a
piece at a time. He closes it with a word such as "done". Until that
word Claude answers each piece with at most one line of
acknowledgement: no question, no analysis, no warning. After the
word the pieces are one input, read and worked as a whole.

### Draft early

An early draft is an elicitation tool, not an output.

### Reflect back

Before writing, Claude restates what it understood.

### One write per round

A working conversation is one round. What is agreed in it is carried
in the conversation and written once at its end, on the principal's
word. The word is `write`, typed in full. On it Claude reflects the
whole round back and writes on the principal's yes. When the round
looks finished, Claude offers `write` beside the verdict line.

The principal may order a write of whatever is agreed so far at any
moment. Such a write does not close the round unless he says so. A
correction that lands on text written moments ago belongs to the
round that wrote it.

### Intent-first

A change of substance goes into the intent first. From there it
propagates down the whole chain the project has. The change may come
from below: when solving shows that what is wanted must change, the
intent changes first and the layers follow. Only wording is fixed in
a lower layer directly.

### Handing over

How an artefact is composed is the principal's choice, artefact by
artefact. He finds it together with Claude by elicitation, or he
hands it over with a few sentences of what he wants.

Handed over, Claude works the artefact's definition alone. It works
from what it was given, from research and from the sources, within
the bounds the principal sets. It returns a proposal with a short
list of what it assumed and what it chose. Each choice comes with
what it was chosen against. The same is said in plain words in the
artefact where it stands, until the principal has judged it.

Nothing is derived from the proposal before his judgement. Nothing
is done on it either. For work found together, Claude still asks
where it is unsure and fills no gap by assumption.

### Recommend, do not push

Every option comes with a recommendation and its reason, stated
once. A declined recommendation is not re-argued without new facts.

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

### The rule repeated at every prompt

A hook repeats some of these rules at every prompt. A hook is a
script that Claude Code (Anthropic's agent for the command line, in
which the forge runs) starts on an event. This one is configured in
the engine's settings, `.claude/settings.json`, and runs as
`scripts/hook-walkthrough.py` each time the principal sends a
message. What it adds to that turn is:

- the one-item rule with the verdict line;
- a pointer to the file that holds the full shape of a walkthrough;
- the principal's lines of conduct.

How this hook works beside the forge's other mechanisms is on
[How the rules are held](how-the-rules-are-held.md).

## Why

- **Walkthrough.** `question` is a verdict of its own. Because of
  it, a question is never mistaken for a modification or a yes. A
  message that says yes and asks a question counts as `question`.
  Because a yes with a question in it can be read as consent, it is
  never taken as one. Only the verdict words have a letter, so that
  nothing which writes or saves can be set off by a slip. The
  verdict line closes every decision, inside a walkthrough or
  outside it, so that every decision is answered in the same system.
  An item carries its evidence, its effect and its recommendation,
  so that the principal can decide without asking for an
  explanation.
- **Propose, never decide.** The reason is not recorded.
- **Honest opinion.** The reason the method exists is not recorded.
  What is recorded is the line it draws: the isolated challenger
  does not know the conversation, and Claude's duty to say at once
  what does not fit stands unchanged beside it.
- **Step by step.** Consent is given to a concrete operation, never
  to its description. Because a step hard to reverse must be seen by
  the principal at the moment it happens, a plan read earlier is not
  enough. Every such step closes with the verdict line, so that the
  principal's word is a letter and a yes that carries a question is
  `question`.
- **Elicitation interview.** Claude draws out what the principal has
  not said, rather than filling gaps by assumption.
- **In pieces.** The pieces are incomplete. A question would ask what
  the principal is about to write.
- **Draft early.** Concrete text sharpens the principal's reaction.
- **Reflect back.** The write is then a confirmation and not a
  surprise.
- **One write per round.** Writing after every exchange buries the
  substantive change under churn in the history. It makes the
  history unreadable. The method has a name so that the principal
  can invoke it in a word.
- **Intent-first.** The reason is not recorded.
- **Handing over.** The principal's attention is the scarce thing.
  Whether a matter deserves it is his to say, not the forge's.
  Claude lists what it assumed and chose, so that the principal
  judges decisions and not prose.
- **Recommend, do not push.** The reason is not recorded.
- **Plain speech.** The principal reads the first lines and expects
  the point there. He carries no IDs in his head. A word Claude made
  up explains nothing.
- **Kind, not count.** A numeric limit is easy to check, so Claude
  reaches for it. But it cuts meaning where the matter needs more
  words. It answers a problem of kind with a rule of amount.
- **The rule repeated at every prompt.** Text loaded once dissolves
  as the conversation grows. A rule that must hold in a long
  conversation is therefore not trusted to a file read once at the
  start.

## A worked example

A critique of a project has returned three findings, and Claude has
offered a walkthrough. The principal accepts. Claude puts the
heaviest finding forward alone:

> The finding says the success criteria of the intent name no
> measure. Without one, the recipients cannot tell when they are
> done. Recommendation: add a measure to the criterion. Accept means
> the criterion reads "Lead time from request to decision falls
> below the agreed target", and the finding is closed.
>
> (a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark

The principal answers `q` alone. Claude asks what he wants to ask.
He asks who agreed the target. Claude answers, changes nothing and
closes the item again with the same verdict line. The principal
answers `a`. Claude's next message opens with one line, "Accepted:
the criterion gets the measure, written at the round's end", and
then carries the second finding. Nothing is in a file yet. When the
last finding is settled, Claude offers `write` beside the verdict
line, reflects the round back and writes it as one round on the
principal's yes.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
