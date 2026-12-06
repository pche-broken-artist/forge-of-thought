---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8cba0a9fc4cf29cf
inputs:
  - projects/forge/10-intent.md#POS.0050
  - projects/forge/10-intent.md#POS.1860
  - projects/forge/10-intent.md#POS.1890
  - projects/forge/10-intent.md#POS.1370
  - projects/forge/10-intent.md#REJ.0450
  - projects/forge/10-intent.md#REJ.0460
  - projects/forge/10-intent.md#REJ.0470
  - projects/forge/40-solution-design.md#SOL.0860
  - projects/forge/40-solution-design.md#SOL.0880
  - .claude/skills/research/SKILL.md
  - templates/research-plan.md
---

# How a research is made

A research is the forge's way of finding out what the world has
already solved before the principal (the person whose thinking is
being forged) writes it into his own documents. This page explains
why a research is planned before anything is searched, how the
searching is done, and how what it found is kept honest. It is for
anyone who runs a research, extends the forge, or weighs whether its
answers can be trusted. How to run one is on
[Research a topic](../use/research-a-topic.md).

## What it is

A research grounds the principal's artefacts in current practice.
Its purpose is that he does not reinvent what others have already
worked out. Outside inspiration is a legitimate input to his
thinking. What a research finds is stored as a file in the project's
`research/` folder, not left in the conversation. How research sits
among the other resources of a project is on
[Sources and research](sources-and-research.md).

The quality of a research is made by its plan, not by the searching.
The plan breaks the topic into cards. A card is one question,
answered by one kind of evidence from one kind of source. A card
that needs two kinds of evidence is two cards.

A research comes in two depths:

- **deep**: a plan of several cards, filed as a bundle (one folder
  holding the plan, the synthesis and one note per card);
- **quick**: one card, filed as a single note, with no synthesis.

Without a word from the principal, Claude proposes the depth with
its reason. Quick fits where one question is to be answered and
cited. Deep fits where a position, a layer of the chain or a design
will rest on the answer. The principal decides.

## How it works

### The plan comes first

Before drafting, Claude asks what the research serves and what the
principal already knows or wants left out, one question at a time.
Nothing is searched yet.

The draft plan is then shown to the principal in a walkthrough (one
item per message, each closed with a verdict he gives by a letter).
The perspectives come first, then the cards, then the rest. Changing
a card is the normal verdict. The plan is written nowhere until the
principal confirms it. A plan holds these sections:

- **Purpose**: what the research serves in the project, and the notes
  and sources it builds on;
- **Perspectives**: the standpoints from which the topic is treated,
  each with the cards that serve it, or "no card" where a perspective
  is left empty on purpose;
- **Assumptions**: what the plan takes for granted about where the
  answer lives, and a premortem answered once by Claude and marked as
  its own ("the research is done and missed the most interesting
  thing: what was it?");
- **Left out**: the fields and questions deliberately not pursued,
  which makes "did not look" a statement instead of a silence;
- **Cards**: the questions themselves;
- **Agents**: how many agents search, and the rule that fixed the
  count (one per card, none for a question another card answers).

Every card carries the same fields:

- **Question**: what is asked, about what, in what context, against
  what alternative;
- **Why it matters**: the decision or artefact it serves, in one
  sentence;
- **What would answer it**: one kind of evidence, and the kind of
  source it lives in;
- **Where to look**: kinds of source, by more than one route, and
  the known items that must turn up;
- **Disconfirming query**: one search written to find the opposite
  of what is expected;
- **Stop rule**: when the search ends.

A card with nothing under "why it matters" is cut. For a topic new to
the project, the first card asks whether a synthesis already exists
and in what words the field speaks. Its answer may rewrite the other
cards. The number of cards is bounded by the kind rule, not by a
count. Past about seven, cards are grouped. If the groups are still
too many, the topic is several researches.

A quick research keeps the same discipline in small. Its one card is
shown in one message before anything is searched.

### Each card is searched in isolation

Each card goes to an isolated agent (a subagent: a separate run of
Claude that sees nothing of the conversation). The agent's whole
context is a packet made from the forge's own definition of a
research. A packet holds:

- the card, word for word;
- the agent's brief, the same text in every packet;
- the shape the note must take;
- the earlier notes the card names, attached as copies.

The agents never speak to each other. The brief asks the agent to
answer the card as put, without widening or narrowing it. A find that
changes the question goes under Unexpected while the card is still
answered. The agent opens a page before citing it and cites the first
publisher rather than a copy. It records every source it found,
names conflicts between sources and says what it did not find. It
runs the card's disconfirming query and reports what came back, even
nothing. It spends a limited budget of opened pages on primary
sources. It stops by the card's stop rule or when the budget is
spent, and writes which of the two ended the run.

Where the principal asks for it, a deep research also runs on a model
of a second family beside Claude, as
[Another model family](another-model-family.md) explains.

### A note is checked before it is filed

No note is filed before it passes three checks:

1. Claude reads the note against its shape. A note goes back to its
   agent as a failed run where a finding rests on a search snippet
   without saying so, a source is cited but listed as not opened, a
   quote has no place, or the search record is empty.
2. The note is scanned for facts of the instance (one installation of
   the forge), such as names or hosts that must not reach a file that
   may be quoted.
3. A script opens every URL the note cites and checks every paper
   identifier against the title the note gives it.

The script judges each cited page in one of four ways:

| Result | What it means | What follows |
|---|---|---|
| ok | the page opened | nothing |
| dead | the page is gone | the note goes back to its agent once, with the report |
| mismatch | a paper identifier names another paper | the note goes back to its agent once, with the report |
| unverifiable | the page refused or did not answer | said so; never counted as a failure |

A note that comes back still failing is filed as it is. The synthesis
then names every finding that rests on a failed citation as without
support. The check writes nothing into the note itself.

### The synthesis is Claude's

When every note has returned, Claude writes the synthesis from the
notes alone. It sits under the plan in the bundle and has these parts,
in this order:

- **Completeness, card by card**: answered or not found, the stop
  rule met or why searching ended, and what the disconfirming query
  found;
- **Answers side by side**: where a card has more than one note, the
  answers laid next to each other, agreement reported as consistency
  and never as validation, the differences spelled out;
- **Unexpected, gathered**: the unexpected finds of every note, shown
  before any judgement;
- **Not found, gathered**: what every note reported not finding;
- **Claude's view**: last and apart, marked as Claude's own, with
  whether it is verified or a hypothesis said in plain words.

A summary is placed at the head of the bundle once the synthesis is
written. A second round of searching is allowed only for gaps the
notes name. It is proposed with the gaps listed and runs on the
principal's word. There is never a third round. From the synthesis
on, the bundle does not change.

## Why

**Why research at all.** The principal does not want to reinvent what
the world has already solved. Why a finding is stored in a file
instead of left in the conversation is not recorded beyond the rule
itself.

**Why the plan first.** The quality of a research is made by breaking
the topic into cards, not by the searching. The plan is where the
principal sees the questions before they cost anything. The plan was
chosen as the thing the principal consents to, instead of the
finished note as before. The reason is the principal's wish.

**Why one question and one kind of evidence per card.** The reason is
not recorded.

**Why the same brief in every packet.** The brief is kept in one
place, and every packet carries it word for word. Why the agent sees
nothing of the conversation is not recorded among the reasons of
the research.

**Why every citation is opened by a script.** Nobody checks citations
by hand across many cards. A dead page or an identifier that names
another paper is the mark of a fabricated citation. Resolving the URL
is the one known safeguard against fabricated citations whose effect
has been measured. A page that refuses or does not answer is never a
failure. The reason is that a site blocking automated readers is the
normal case. The check writes nothing into the note. The reason is
that the note is the agent's own record.

**Why a limited budget of opened pages.** The brief gives the reason:
more searching has been measured to lower the accuracy of citations,
not raise it.

**Why Claude's view stands last and apart.** How sure a claim is, is
said in words. A claim never gains certainty by being written down.
Claude's own constructions must not pass for facts.

**Why no recursive deep-dive to a fixed depth.** Depth comes from the
breaking of the topic into cards, and from a second round only for
gaps the notes name. Searching deeper by a fixed number of levels was
rejected for that reason.

**Why no fact is verified by counting agreeing sources.** Agreement of
copies is not agreement. Instead, a source is opened, dated and
placed by kind, conflicts are named, and a citation is verified by
resolving it.

**Why no saturation as a percentage.** The stop rule is a rule of
kind. Either a differently worded query brings nothing new and every
perspective has a primary source, or the budget of opened pages is
spent. Which of these ended the search is written into the note's
search record.

**Why the unexpected finds are gathered before any judgement.** The
reason is not recorded.

## A worked example

A generic card, as it would stand in a plan on a topic such as how
teams keep a record of their decisions:

```
#### Card 2: lightweight decision records in practice
- **Question:** How do small teams keep a record of their decisions
  and reasons, compared with leaving them in meeting notes?
- **Why it matters:** The project's intent is to say where decisions
  are kept.
- **What would answer it:** Practitioners' accounts of a format in
  use, found in write-ups that teams publish about their own practice.
- **Where to look:** Engineering handbooks published by teams; talks
  and articles by practitioners; the format's original description,
  which must turn up.
- **Disconfirming query:** "decision records abandoned why"; expected:
  little, perhaps reports of records no one reads.
- **Stop rule:** a differently worded query brings nothing new, and
  every perspective of the card has a primary source; about ten to
  fifteen pages opened.
```

The agent that takes this card answers the question as put. If it
finds that teams keep their reasons somewhere the card did not
foresee, that goes under Unexpected. Before the note is filed, the
script opens every page it cites. A dead link sends the note back
once.

The full shape of a note, a bundle and its plan is on
[Research note and bundle](../reference/research-bundle.md). Every
term of the forge in one line is in the
[Glossary](../reference/glossary.md).

## See also

- [Research a topic](../use/research-a-topic.md): running `/research`.
- [Another model family](another-model-family.md): the second engine,
  how it is reached and how its independence is measured.
- [Sources and research](sources-and-research.md): research as a
  resource of the project.
- [Research note and bundle](../reference/research-bundle.md): the
  shape of a note, a bundle and its plan.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
