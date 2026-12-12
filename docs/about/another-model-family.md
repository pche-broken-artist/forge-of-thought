---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: abd0060b797b2af4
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

A model of another family is an outside point of view that the forge
can call on, since Claude and its reviewers all share one model
family. This page explains why the forge reaches such a model, how
it reaches it, and how the answer is kept independent of Claude's.
It is written for anyone who uses the forge, extends it or weighs it
up.

## What it is

The author, the critic and the challengers all run on one model
family. The author is Claude writing with the principal (the person
whose thinking is forged). The critic and the challengers are the
reviewers. Each reviewer is isolated: it runs as a subagent (a
separate agent that sees nothing of the conversation and reads its
inputs from disk). The [Glossary](../reference/glossary.md) gives
each of these terms in one line.

Isolation is not independence. Whatever that one family
systematically cannot see, none of the reviewers will find.
Agreement between them only shows that the artefact is consistent
under one set of assumptions. It is never treated as validation.
[The isolated reviewers](isolated-reviewers.md) explains this in
more detail.

The calibration point lies outside the family: review by humans, or
by a model of a different family. The forge reaches a model of
another family over one link. The first job on that link is the deep
research, described in [How a research is made](the-research.md).

Reviewers on the link are intended but not built. A challenger
persona or a critic lens could be sent to another engine, and its
report would be checked and filed like any other report. Why they
are not built yet: the reason is not recorded.

## How it works

### One script, one table of engines

The script `scripts/forge-engine.py` runs one packet on an engine of
its table and brings the answer back as a note. A packet is a folder
holding the whole context of one run. Each engine is one row of the
table, reached through that engine's own command-line tool. The
table has one row today: `antigravity`, whose tool is `agy`.
[Add an engine](../extend/add-an-engine.md) shows how another engine
becomes a row.

The login is the principal's own. It is made once, in the engine's
own tool, outside the forge. How the tool is installed and signed in
is covered by the tool's own documentation. The forge asks only that
the tool is on PATH. The forge carries no key, no account and no
configuration of who connects.

The forge names engines and tiers, never models or versions. A name
therefore always means the newest of its kind. The version belongs
to the tool and is resolved when the tool is called. When a new
version arrives, nothing in the forge changes. Everything that ran
on that name runs on the new version.

### Where the engine works and what it may do

The engine works in the packet folder, which lies under `tmp/`, the
engine's working folder. It never works at the forge's root. That
root holds the hooks and the instance file (the facts of one
installation), and the engine must not see or run them.

The place alone locks nothing. An engine with every tool allowed can
read any path on the disk that is not denied to it. The script
therefore gives the engine a profile of its own for the run. The
profile says what the engine may and may not do:

- allowed: the web;
- denied: the shell;
- denied: every write;
- denied: reading anything of the forge's tree except the working
  folder;
- denied: reading the folder where the first engine's notes wait.

The principal's own settings are left untouched. The profile is kept
in the run folder as the record of what the engine was given.

Every tool call is allowed, and the engine's sandbox contains it. A
run that nobody watches cannot answer a request for permission.
Such a run denies the tool call it cannot ask about and returns
nothing.

Read-only is verified, never trusted. The script takes a fingerprint
of every file in the packet folder before the run and compares the
folder afterwards. A run that changed or added anything is refused,
and nothing is filed.

### The answer

The answer comes back as a note. The note names the engine, the
model word, the usage and the run. The command that asked for the
run files the note, indexes it and remakes the ledger (the project's
one record of state, built from the documents whenever it is read).

### Where it is used today: the deep research

A deep research may take a second engine, asked for by name. The
second engine is never the default. How much time and money a
research is given is the principal's choice, made when the research
is started. [Research a topic](../use/research-a-topic.md) shows how
to ask for one.

The second engine does two things:

1. It reads the draft plan before the walkthrough and says what the
   plan misses. A walkthrough is the principal deciding a list one
   item at a time. The engine's additions are shown beside Claude's
   draft, marked as the engine's. Claude takes none of them on its
   own judgement.
2. It answers every card of the plan in full, on the same packet as
   Claude's research agent. A card is one question of the plan. The
   result is two full answers to one question.

In the synthesis the two answers stand side by side, each with its
engine named. The principal is the chairman between them. Agreement
is consistency of two families reading the same web. That is
stronger than one family's agreement, and still never validation.
Difference is spelled out.

An engine that is named but cannot be used is reported in one
sentence with the script's reason. The research goes on without it,
and the bundle records the deviation. This never happens silently,
and never as a question in the middle of the run.

An engine's quota is a budget of the research day. It cannot be
known before a run. An engine reports its usage only after a run.
Runs are therefore spent one or two at a time, and the time the quota
resets is said plainly.

### Independence is measured, never assumed

Claude's research agent writes its note for a card into a hold
folder. The engine's profile denies it that folder. The note moves
into the research bundle only when the second engine's note of the
same card has returned, or when the card is closed with one engine
only.

Before filing, the script `scripts/forge-cite.py` measures how
independent the notes are. For every card with notes from more than
one engine, it counts:

- the web addresses (URLs) the notes share;
- the longer sentences (over sixty characters) the notes have in
  common.

Only the longer sentences count. The card's own text, quoted by
both notes, then counts for little. The script gives a verdict and
touches no network. A second note that shares most of its sources,
or a third of its sentences, with the first was written from it, not
from the web. Nothing is written into the notes. What the measure
finds goes into the synthesis.

A note written from the other engine's note goes back to its agent
once, with the other note out of its reach. Otherwise the synthesis
says that it is no second voice.

The same script also opens every URL a note cites before the note is
filed. [Scripts](../reference/scripts.md) lists both scripts and
their options.

```mermaid
flowchart TD
    P[Packet for one card] --> A[Claude's research agent]
    P --> E[Second engine, own profile]
    A --> H[Hold folder, denied to the engine]
    E --> N2[Engine's note]
    N2 --> R{Both notes back}
    H --> R
    R --> M[Measure: shared URLs and sentences]
    M -->|independent| S[Side by side in the synthesis]
    M -->|written from the other| B[Back once, or said to be no second voice]
```

## Why

- **Why reach another family at all.** One family cannot find what
  it systematically cannot see. A different family is a calibration
  point outside it.
- **Why both engines do the whole work.** A split of roles was
  rejected, with one engine searching and the other reasoning. Two
  halves cannot be compared. Both engines answer every card in full
  so that the answers can be laid side by side.
- **Why one packet for both engines.** One packet, rather than one
  per engine, makes the answers comparable.
- **Why the notes are held and measured.** The place of the run
  locks nothing. The forge therefore holds one note out of reach
  until the other has returned, and measures the shared URLs and
  sentences, instead of trusting where the run took place.
- **Why every tool call is allowed.** A run that cannot ask for a
  permission denies the call and returns nothing. The sandbox
  contains what is allowed.
- **Why a profile for each run.** The place alone does not stop an
  engine from reading the forge's tree. A profile of its own for the
  run does, and the principal's own settings stay untouched. The
  price is that the forge must know one settings shape per engine.
- **Why read-only is verified.** It is never trusted. A changed
  folder is seen, and nothing from that run is filed.
- **Why no skill on the other engine's side.** The forge's own
  definition is the one owner of the research agent's rules. It
  travels in the packet word for word. A skill installed in the
  engine would be a second place for the same rules.
- **Why a command-line tool, not a library or a server.** A library
  is a model without tools, and it needs a key the forge must not
  carry. A server that wraps the tool is the same command-line call
  under another layer, and its answer returns through the model. The
  command-line tools of several engines share one shape for a run
  that nobody watches, so one script can reach them all.
- **Why no key or account in the forge.** A key is something the
  forge must not carry. Why it must not: the reason is not recorded.
- **Why engines and tiers, never versions.** A name then always
  means the newest of its kind. Nothing in the forge changes when a
  new version arrives.

## A worked example

A deep research on `<topic>` has one card, `<card>`: "What is
current practice for X?" The research is started with `antigravity`
as the second engine.

1. The command writes one packet for `<card>` under `tmp/`. Claude's
   research agent and `antigravity` both work on it.
2. Claude's agent returns first. Its note waits in the hold folder,
   which `antigravity` cannot read.
3. `antigravity` returns its note. The script finds the packet folder
   unchanged and writes the note, naming the engine, the model word,
   the usage and the run.
4. Both notes now go into the bundle as `<card>.<engine>.md`, one per
   engine.
5. The independence measure runs on the bundle. In this example the
   two notes cite twelve and nine URLs and share two. They have one
   longer sentence in common. The engine's note shares neither most
   of its sources nor a third of its sentences. It counts as a
   second voice.
6. In the synthesis the two answers stand side by side, each with
   its engine named. Where they agree, the synthesis calls them
   consistent. Where they differ, it spells the difference out.

Had the engine's note shared seven of its nine URLs, it would have
gone back to its agent once, with the other note out of reach. Had
the second try been no better, the synthesis would say that it is no
second voice.

## See also

- [How a research is made](the-research.md): the research, the first
  job on this link.
- [The isolated reviewers](isolated-reviewers.md): the reviewers of
  one family and why their agreement is not validation.
- [Research a topic](../use/research-a-topic.md): a research with
  `--engine`.
- [Add an engine](../extend/add-an-engine.md): adding an engine as
  one row of the table.
- [Scripts](../reference/scripts.md): the engine script and the
  citation script, their options.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
