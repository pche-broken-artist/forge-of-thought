---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: c566c1b9c2165f57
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

A research is the way Claude looks up what the world has already
solved on a topic and keeps what it found as a file of the project.
This page explains why a research is planned before anything is
searched, how the plan turns into notes and a synthesis, and how
what the notes claim is checked before they are kept. It is for
anyone who runs a research, extends the forge or judges whether its
results can be trusted. How to run one, command by command, is on
[Research a topic](../use/research-a-topic.md).

## What it is

A research grounds the principal's artefacts in current practice.
The principal is the person whose thinking is being forged, with the
final word on everything that is written. He does not want to
reinvent what the world has already solved, and outside inspiration
is a legitimate input to his thinking. What a research finds is kept
in the project's `research/` folder, never left in the conversation.
How research sits among the other resources of a project is on
[Sources and research](sources-and-research.md).

The quality of a research is made by its plan, not by the searching.
The plan breaks the topic into cards. A card is one question,
answered by one kind of evidence from one kind of source.

A research comes in two depths:

- **Deep:** a plan of several cards, filed as a bundle
  `research/YYYY-MM-DD-<topic>/`. The bundle holds the plan and the
  synthesis in `00-plan.md` at its head, and one note per card per
  engine.
- **Quick:** one card, filed as a single note
  `research/YYYY-MM-DD-<topic>.md`. The card is still shown to the
  principal before anything is searched.

The principal names the depth when he asks for the research. Where
he does not, Claude proposes one with its reason, and the principal
decides. Quick fits where one question is to be answered and cited.
Deep fits where a position, a layer of the chain or a design will
rest on the answer.

A deep research may also run on a second model family beside
Claude; how that engine is reached and how its independence is
measured is on [Another model family](another-model-family.md).

The shape of a note, a bundle and its plan is on
[Research note and bundle](../reference/research-bundle.md). Every
term of the forge in one line is in the
[Glossary](../reference/glossary.md).

## How it works

```mermaid
flowchart TD
    A[Questions to the principal: what the research serves, what is known, what is excluded] --> B[Draft plan]
    B --> C[Walkthrough of the plan, confirmed by the principal]
    C --> D[One packet per card, one isolated agent per card]
    D --> E[Check before filing: shape, instance facts, every cited URL opened]
    E -->|failed once| D
    E --> F[Synthesis by Claude from the notes alone]
    F -->|gaps the notes name, on the principal's word| D
    F --> G[One entry in the research index]
```

### The plan comes first

Before drafting, Claude asks the principal what the research serves
and what he already knows or wants excluded. It asks one question
per message, and nothing is searched yet. It also reads the
project's indexes of research and sources and names the notes and
sources the plan will build on.

The plan then holds these parts:

- **Purpose:** what the research serves in the project, and what is
  already known.
- **Perspectives:** the standpoints from which the topic is treated,
  each with the cards that serve it, or "no card" where a
  perspective is left empty on purpose.
- **Assumptions:** what the plan takes for granted about where the
  answer lives. Under them stands a premortem, answered once by
  Claude and marked as its own: "the research is done and missed
  the most interesting thing: what was it?"
- **Left out:** the fields and questions considered and deliberately
  not pursued. With them, "did not look" is a statement, not a
  silence.
- **Cards:** one per question.
- **Agents:** how many agents run, and the rule that fixed the
  count.

Every card carries the same fields:

- **Question:** what is asked, about what, in what context, against
  what alternative.
- **Why it matters:** the decision or artefact it serves.
- **What would answer it:** one kind of evidence, and the kind of
  source it lives in.
- **Where to look:** source kinds, by more than one route, and the
  known items that must turn up.
- **Disconfirming query:** one search written to find the opposite
  of what is expected, with what is expected.
- **Stop rule:** when the search is done.

A card that needs two kinds of evidence is two cards. A card with
nothing to say under "why it matters" is cut. For a topic new to the
project, the first card asks whether a synthesis already exists and
in what words the field speaks. Its answer may rewrite the other
cards, and the plan says so. The number of cards is bounded by this
kind rule, not by a count. Past about seven, cards are grouped. If
the groups are still too many, the topic is several researches.

The principal confirms the plan in a walkthrough. A walkthrough is
the forge's way of putting a list to the principal one item per
message, each closed by a verdict (accept, modify, question, reject
or park). The perspectives come first, then the cards, then the
rest. Modify is the normal verdict on a card. The plan is written
nowhere until the principal confirms it. On his word the bundle is
made, with the plan as confirmed.

### Each card is searched in isolation

Every card is searched by an isolated agent (a subagent: a separate
Claude run that sees nothing of the conversation). Its whole
context is a packet made from the forge's own definition. The packet
holds these things:

- the card, word for word;
- the agent's brief, the same text in every packet;
- the shape of a note;
- copies of the known notes the card names;
- the sentence that the agent writes no file and returns the whole
  note as its answer.

Nothing of the conversation reaches a packet. The agents never speak
to each other.

The brief asks the agent to answer the card as put, without
widening or narrowing it. A find that changes the question goes
under Unexpected in the note, while the card is still answered. The
agent cites only pages it has opened. It cites the first publisher
rather than a copy. It names two sources that disagree rather than
picking one. It runs the card's disconfirming query and reports what
it found, including nothing. "No reliable source on X" counts as a
finding.

### A note is checked before it is filed

Before a note is filed, three checks run in order:

1. **The shape.** Claude reads the note against the shape of a note.
   A note goes back to its agent as a failed run where it rests on a
   search snippet or a summarised page without saying so, cites a
   source it lists as not opened, quotes without saying where, or
   has an empty search record.
2. **Instance facts.** The note is scanned for facts of the
   installation (names of people or hosts, for instance), as every
   file that may be quoted is.
3. **The citations.** A script, `scripts/forge-cite.py`, opens every
   URL the note cites, once. It checks every paper identifier
   against the title the note gives for it.

The script judges each URL in one of four ways:

- **ok:** the page answered.
- **dead:** the page does not exist.
- **mismatch:** the identifier names another paper than the one the
  note names.
- **unverifiable:** the page refused or did not answer.

A dead page or a mismatched identifier sends the note back to its
agent once, with the report, as a failed run. A note that comes back
still failing is filed as it is. The synthesis then names every
finding that rests on a failed citation as without support. An
unverifiable page is said to be so and is never counted as a
failure. The check writes nothing into the note. The note is the
agent's record.

### The synthesis

When every note has returned, Claude writes the synthesis into the
head of the bundle, from the notes alone. It has these parts, in
this order:

- **Completeness, card by card:** whether the card was answered, or
  not found and where it was looked; whether the stop rule was met;
  what the disconfirming query found.
- **Answers side by side:** the answers to each card laid beside
  each other.
- **Unexpected, gathered:** the Unexpected of every note, shown
  before any judgement.
- **Not found, gathered:** what every note reported not finding.
- **Claude's view:** last and apart, marked as its own, with whether
  each point is verified or a hypothesis said in plain words.

A summary placed at the head of the bundle gives the result in the
words the principal is told it in. From then on the bundle does not
change.

A second round runs only for gaps the notes name. Claude proposes it
with the gaps listed, and it runs on the principal's word. There is
never a third round.

The research closes with one entry for the bundle in the project's
research index. Claude reports to the principal, leading with what
the research says. Whatever it suggests for an artefact of the chain
is proposed openly, never changed silently.

## Why

**The plan before the search.** The quality of a research is made by
its decomposition into cards, not by the searching. The plan is
where the principal sees the questions before they cost anything.
The plan, rather than the finished note, is the point at which the
principal gives his consent. That was the principal's own wish.

**One brief in every packet.** The agent's brief has one owner, the
research skill. It is copied word for word into every packet. The
rules of the agents then stand in one place. Why nothing of the
conversation reaches a packet is not recorded beyond the forge's
general rule that every isolated agent works from what it reads on
disk.

**Every citation opened.** Nobody checks citations by hand across
cards and engines. Resolving the URL is the one mitigation of
fabricated citations with a measured effect. A page that refuses the
script is never a failure. The reason is that a site that blocks
bots is the normal case.

**Claude's view last and apart.** Whatever Claude brings as
knowledge says in plain words whether it is verified, unverified or
a hypothesis. A claim never gains certainty by being written into an
artefact. Keeping Claude's view apart from what the notes found
keeps its own constructions from passing for facts.

**No recursive deep-dive to a fixed depth.** Depth comes from the
decomposition into cards. It also comes from a second round only for
gaps the notes name, never a third.

**No fact verified by a count of agreeing sources.** Agreement of
copies is not agreement. Instead, a source is opened, dated and
placed by kind. Conflicts are named. A citation is verified by
resolving it.

**No saturation as a percentage.** The stop rule is a kind rule.
Searching stops when a differently-worded query brings nothing new
and every perspective has a primary source, or when the openings are
spent. Which of the two ended the run is written into the search
record.

Why the synthesis gathers the Unexpected before any judgement, and
why every card carries a disconfirming query: the reason is not
recorded.

## A worked example

A generic card, as it would stand in a plan:

```markdown
#### Card 2: how teams retire long-lived feature flags
- **Question:** what practices do software teams use to remove feature
  flags that outlived their release, in teams of tens of developers,
  against leaving flags in place indefinitely
- **Why it matters:** it decides whether the clean-up rule of the
  release process names an owner and a deadline per flag
- **What would answer it:** published practice from teams that run
  flags at scale, in the documentation of flag tools and in
  engineering write-ups by the teams themselves
- **Where to look:** vendor documentation of flag tools on their own
  product; conference talks; engineering blogs of the teams
- **Disconfirming query:** "feature flags never removed no problem";
  expected: few or no sources defending permanent flags
- **Stop rule:** a differently-worded query brings nothing new and
  every perspective of the card has a primary source; or the
  openings are spent
```

The card asks one question and wants one kind of evidence. A second
question, such as how many flags teams typically keep, would want
another kind of evidence. It would be a second card.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
