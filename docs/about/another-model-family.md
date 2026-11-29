---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 86a6a6ddf85142cb
inputs:
  - projects/forge/10-intent.md#POS.0790
  - projects/forge/10-intent.md#POS.0800
  - projects/forge/10-intent.md#POS.1870
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/10-intent.md#REJ.0440
  - projects/forge/10-intent.md#REJ.0480
  - projects/forge/10-intent.md#REJ.0490
  - projects/forge/40-solution-design.md#SOL.0860
  - projects/forge/40-solution-design.md#SOL.0870
  - projects/forge/40-solution-design.md#SOL.0880
  - scripts/forge-engine.py
  - scripts/forge-cite.py
---

# Another model family

Another model family is a calibration point outside the one family of
models the forge otherwise runs on. This page is for anyone who uses,
extends or evaluates the forge. It explains why the forge reaches a
model of another family, how it reaches it, and how that model's
answer is kept independent of Claude's.

## What it is

The author, the critic and the challengers share one model family.
What that family systematically cannot see, none of them will find.
The critic and the challengers are
[isolated reviewers](isolated-reviewers.md): each runs as a subagent
(a separate run of the model that sees nothing of the conversation).
Isolation is not independence. Agreement between reviewers of one
family only means that the artefact is consistent under one set of
assumptions.

The calibration point lies outside, in one of two forms:

- review by humans;
- a model of a different family.

Either is invited at the discretion of the principal (the person whose
thinking is forged).

An **engine** is a tool that runs such a model. The forge reaches every
engine over one link. The first job on the link is
[the research](the-research.md). Reviewers on the link are intended:
a persona of the challenger or a lens of the critic could be sent to
another engine. They are not built.

## How it works

### The link

One script, `scripts/forge-engine.py`, runs one packet on an engine of
its table and brings the answer back as a note. A packet is a folder
whose file `packet.md` holds the whole context of the run. The table
has one row per engine, and its one row today is `antigravity`, run
over the engine's own command-line tool, `agy`. How a row is added is
on the page [Add an engine](../extend/add-an-engine.md).

What belongs to the user and what belongs to the forge is divided:

- The login is the user's. It is made once, outside the forge, in the
  engine's own tool.
- How the tool is installed and signed in is said by the tool's own
  documentation.
- The forge asks only that the tool is on PATH. Where a bug of the
  tool is known, the script also refuses a version below the one that
  is free of it.
- The forge carries no key, no account and no configuration of who
  connects.

The forge names engines and tiers, never versions. A name therefore
always means the newest of its kind, and the tool resolves the version
at the call.

### The place and the profile

The engine works in the packet folder, under the engine's working
folder `tmp/` of the forge. It never works at the forge's root. The
root holds hooks and an instance file (the facts of one installation),
which the engine must not see or execute.

The place alone locks nothing, because an engine with its tools
allowed reads any path on the disk. The script therefore gives the
engine a profile of its own for the run. The profile holds these rules:

| Action of the engine | Rule |
|---|---|
| Reading the web | allowed |
| Running the shell | denied |
| Writing a file | denied |
| Reading the forge's tree outside `tmp/` | denied |
| Reading the folder where the first engine's notes wait | denied |

The user's own settings stay untouched. The profile stays in the run
folder as the record of what the engine was given.

### The run

1. The script notes a fingerprint of every file of the packet.
2. It runs the engine once, without a conversation and with a time
   limit. Every tool call is allowed, the engine's sandbox is on, and
   the profile's denials hold all the same.
3. It compares the folder with the fingerprint. A run that changed or
   added anything is refused, and nothing is filed.
4. It reads the engine's answer. An empty answer is a failure, even
   where the engine reports success.
5. It writes the answer as a note. The front-matter names the engine,
   the model word, the usage and the run.

The command that started the run then files the note, enters it in the
index and remakes the ledger (the file of the project's state, made
from its documents). The options of the script are on the page
[Scripts](../reference/scripts.md).

### A second engine in a research

A deep research may take a second engine by name. How to ask for one is
on the page [Research a topic](../use/research-a-topic.md). The engine
has two tasks:

- It reads the draft plan before the walkthrough (the working through
  of a list with the principal, one item per message) and says what the
  plan misses. Its additions are shown beside Claude's draft and marked
  as the engine's. Claude takes none of them on its own judgement.
- It answers every card (one question of the plan) in full, on the same
  packet as Claude's own research agent.

In the synthesis the two whole answers stand side by side, each with
its engine named, and the principal weighs them. Agreement is
consistency, never validation. Difference is spelled out.

An engine that is named but cannot be used is said in one sentence,
with the script's reason. The research goes on without it, and the
bundle (the folder of the research) records the deviation.

An engine's quota is spent one or two runs at a time, and the time of
its reset is said plainly.

### Independence

Independence is measured, never assumed. It is kept in two ways:

- **The notes are held apart.** The note of Claude's agent waits in a
  folder the engine may not read. It moves into the bundle only when
  the second engine's note of that card has returned, or when the card
  is closed with one engine only.
- **What they share is counted.** Before filing, `scripts/forge-cite.py`
  counts the URLs and the longer sentences that the two notes of a card
  have in common.

The script calls the two notes of a card dependent in either of two
cases:

- They share more than half of the URLs of the note with fewer URLs.
- They share more than a third of the longer sentences of the note with
  fewer of them.

A longer sentence is one of more than sixty characters. A card's own
text, quoted by both notes, therefore counts little.

A note written from the other engine's, rather than from the web, goes
back to its agent once the other note is out of its reach. Otherwise
the synthesis says that it is no second voice.

```mermaid
flowchart TD
    P["one packet per card"] --> A["Claude's agent"]
    P --> B["second engine"]
    A --> H["note held out of reach"]
    B --> N["note returned"]
    H --> M["shared URLs and sentences counted"]
    N --> M
    M -->|independent| S["both answers in the synthesis, side by side"]
    M -->|dependent| R["sent back, or said to be no second voice"]
```

## Why

- **Why another family at all.** Reviewers of one family share its
  blind spots, so their agreement shows consistency and nothing more.
  Two families that read the same web give a stronger consistency than
  one family does, and still no validation.
- **Why both engines do the whole work.** A split of roles, in which
  one engine searches and the other reasons, gives two halves. Two
  halves cannot be compared. Two full answers to one question can be
  laid side by side.
- **Why one packet for both.** The answers compare only if the question
  was the same.
- **Why no skill on the other engine's side.** The rules of the agent
  have one owner, the forge's own definition, and they travel in the
  packet word for word. A skill installed in the engine would be a
  second place for them.
- **Why a command-line tool.** A library is a model without tools, and
  it needs a key that the forge must not carry. An MCP server (a server
  that offers tools to a model) would make the same command-line call,
  with the answer returning through the model. The command-line tools
  share one shape of a run without a conversation.
- **Why a profile for each run.** The place of the run does not keep an
  engine from reading elsewhere on the disk. The price is one shape of
  settings to know per engine.
- **Why every tool call is allowed.** A run that cannot ask denies the
  calls it would have to ask about, and it returns nothing. The
  sandbox contains what is allowed.
- **Why read-only is verified.** What an engine was told it may do is
  not trusted as proof of what it did.
- **Why engines are named and versions are not.** When a new version
  arrives, nothing in the forge changes. Everything that ran on that
  name runs on the new version.
- **Why the second engine is asked for by name.** How much time and
  money a research is given is the choice of the person, made at the
  call. A research on Claude's model alone is still a deep research.
- **Why a few runs at a time.** An engine reports its usage after a run
  and never before, so what is left of its quota cannot be known
  beforehand.

## A worked example

The project `my-project` has a deep research with a card that asks how
teams keep a shared glossary current. The second engine is
`antigravity`.

1. Claude's agent and the second engine get the same packet.
2. The agent's note returns first and waits out of the engine's reach.
3. The second engine's note returns. The run changed nothing in its
   folder, so the note is accepted.
4. The two notes are measured:

   | What is counted | First note | Second note | Shared | Dependent when shared is more than |
   |---|---|---|---|---|
   | URLs | 12 | 10 | 2 | 5 |
   | Longer sentences | 40 | 36 | 1 | 12 |

   Neither limit is passed: the notes are independent.
5. The synthesis sets the two answers side by side. Both say that a
   named owner helps, which is consistency. One recommends a review at
   a fixed interval and the other a review at every change. That
   difference is spelled out for the principal.

Had the notes shared 8 of the 10 URLs, the limit of 5 would be passed.
A second note written from the first would then go back to its agent,
or the synthesis would say that it is no second voice.

## See also

- [How a research is made](the-research.md): the research, the first
  job on this link.
- [The isolated reviewers](isolated-reviewers.md): the reviewers of one
  family and why their agreement is not validation.
- [Research a topic](../use/research-a-topic.md): a research with
  `--engine`.
- [Add an engine](../extend/add-an-engine.md): adding an engine as one
  row of the table.
- [Scripts](../reference/scripts.md): the engine script and the
  citation script, their options.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
