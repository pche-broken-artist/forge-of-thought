---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 8908cb11cfc85b61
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

Another model family is a model from outside the family Claude
belongs to, which the forge reaches as a second voice. This page
explains why the forge reaches one, how it reaches it and how it
keeps that model's answer independent of Claude's. It is written for
the user who runs a research on two engines, for the extender who
adds an engine, and for the evaluator who wants to know what the
second voice is worth.

## What it is

The author, the critic and the challengers of the forge all share one
model family. They are kept apart from one another: each reviewer is
a subagent (a separate run of Claude that sees nothing of the
conversation and reads its inputs from disk). That separation is
isolation, not independence. What that one family systematically
cannot see, none of them will find. Agreement between them only
means that a document is consistent under one set of priors. For
that reason it is never treated as validation (see
[The isolated reviewers](isolated-reviewers.md)).

The calibration point lies outside the family. It is a review by
humans, or an answer from a model of a different family. The forge
reaches such a model through one link. On that link an **engine** is
one other model family, reached through its own command-line tool.

The link has one job today, and two more are intended:

- The research: a deep research may take a second engine by name
  (see [How a research is made](the-research.md)). This job is
  built.
- A challenger persona sent to another engine, so that a challenge
  carries genuinely different priors. This is intended and not
  built.
- A critic lens sent to another engine in the same way. This is
  intended and not built.

## How it works

### One script, one table of engines

One script, `scripts/forge-engine.py`, runs one packet on one engine
and brings the answer back as a note (its options are on
[Scripts](../reference/scripts.md)). The packet is a folder holding
`packet.md`: the whole context of the run, composed by the command
from the forge's own definition. The script keeps a table of
engines, one row per engine. The first row is `antigravity`, reached
through its tool `agy`. A new engine is a new row of the table (see
[Add an engine](../extend/add-an-engine.md)).

The forge carries nothing about who connects:

- no key;
- no account;
- no configuration of the connection.

The login belongs to the principal (the person whose thinking is
being forged). It is made once, outside the forge, in the engine's
own tool. How that tool is installed and signed in is said by the
tool's own documentation. The forge asks only that the tool is on
PATH. Where a bug of the tool is known, the script also refuses a
version below a floor.

The forge names engines and tiers, never models or versions. The
engine is named as a row of the table, and a model override as a
tier word. The version is the tool's, resolved at the call. So a
name always means the newest of its kind. When a new version
arrives, nothing in the forge changes, and everything that ran on
that name runs on the new one.

### Where the engine works and what it may do

The engine works in the packet folder, under the engine's working
folder `tmp/`, so that the run stays traceable. It never works at the
forge's root. That root holds the hooks and the instance file, which
the engine must not see or execute.

The place alone locks nothing. An engine with its tools allowed reads
any path on the disk that is not denied to it. So the script gives
the engine a profile of its own for the run. The profile is a copy of
the principal's own settings for that engine, with permissions added:

- allowed: the web;
- denied: the shell;
- denied: every write;
- denied: reading any part of the forge's tree but `tmp/`;
- denied: reading the run's holding folder, where the first engine's
  notes wait.

The engine is started with that profile as its home. The principal's
own settings are left untouched. The profile stays in the run folder
as the run's record.

Every tool call is allowed, and the engine's sandbox is on. A run
without a person cannot ask for a permission. A tool call it cannot
ask about is denied, and the run then returns nothing. The sandbox
contains what the allowed calls do.

### Read-only, verified

Read-only is verified, never trusted. Before the run, the script
records a fingerprint of every file in the packet folder. After the
run, it compares the folder with that fingerprint. A run that changed
or added anything is refused, and nothing is filed.

An answer that is empty is a failure too, even when the engine says
it succeeded.

### The answer comes back as a note

The script writes the engine's answer as a note. Its front-matter
carries:

- `engine`: the row of the table;
- `model`: the model word the engine reported or was given, else
  "engine default";
- `usage`: what the engine reports it used;
- `run`: the packet folder the run worked in;
- `status: immutable`.

The command then files the note, indexes it and remakes the ledger
(the project's state, built from its documents when read), as for
every reviewer.

### The research on two engines

A deep research may take a second engine by name, for example
`/research --deep --engine antigravity` (see
[Research a topic](../use/research-a-topic.md)). The second engine
is never the default of a deep research. A research on Claude alone
stays a deep research.

The second engine works in two places:

1. It reads the draft plan before the plan is walked through, and
   says what the plan misses. Its additions are shown beside
   Claude's draft and marked as the engine's. Claude takes nothing of
   them by its own judgement.
2. It answers every card of the plan in full, on the same packet as
   Claude's agent. So two whole answers to one question lie side by
   side.

In the synthesis the answers stand side by side with the engine
named. Agreement is consistency of two families reading the same
web. It is stronger than one family's agreement and still never
validation. Difference is spelled out. The principal judges between
them.

An engine that is named but cannot be used is said in one sentence,
with the script's reason. The research goes on as it would without
that engine, and the bundle records the deviation. This is never
silent, and never a question in the middle of the run.

### Independence measured, never assumed

Independence is measured, never assumed. Two steps keep it:

1. Held out of reach. The note of Claude's agent for a card is held
   in the run's holding folder. The engine's profile denies reading
   that folder. The note moves into the bundle only when the second
   engine's note of the card has returned, or the card is closed with
   one engine.
2. Counted before filing. The citation script, `scripts/forge-cite.py`
   with `--independence`, counts per card the URLs the two notes
   share and the longer sentences (over sixty characters) they have
   in common. It touches no network. A second note that shares most
   of its sources, or a third of its sentences, with the first is
   judged written from it rather than from the web.

A note written from the other engine's note goes back to its agent
once, with the other note out of its reach. Otherwise the synthesis
says that it is no second voice.

### The quota

An engine's quota is a budget of the research day. It cannot be known
before a run, because an engine reports its usage after a run and
never before. So it is spent one or two runs at a time, never many at
once, and the reset time is said plainly.

### The flow of one run

```
packet folder under tmp/  (packet.md: card, brief, note shape)
        |
        v
forge-engine.py <engine>
  - tool on PATH, version at or above the floor
  - per-run profile in the run folder: web allowed;
    shell, writes, the forge's tree and the holding folder denied
  - fingerprint of the packet folder
  - one run, every tool call allowed, sandbox on
  - fingerprint compared: changed -> refused, nothing filed
        |
        v
note with engine, model, usage, run in its front-matter
        |
        v
the command files it, indexes it, remakes the ledger
```

## Why

- **Why another family at all.** Reviewers of one family share its
  blind spots. Their agreement is consistency under one set of
  priors, not validation. The calibration point has to lie outside.
- **Why both engines do the whole work.** A split of roles, one
  engine searching and the other reasoning, was rejected. Two halves
  cannot be compared. Both engines answer every card in full so that
  the answers can be laid side by side.
- **Why one packet for both engines.** The answers must compare, so
  both engines read the same packet rather than a packet each.
- **Why the second engine is asked for by name.** How much time and
  money a research is given is the principal's choice, made at the
  call.
- **Why no skill on the other engine's side.** The forge's
  definition is the one owner of the agent's rules. It travels in the
  packet word for word. A skill installed in the engine would be a
  second place for the same rules.
- **Why a command-line tool and not a library or a server.** A
  library is a model without tools. It also needs a key, which the
  forge must not carry. A server in front of the tool is the same
  call to the tool under another layer, and it returns through the
  model. The command-line tools of several engines share one shape
  for a run without a person, so one script can drive them all.
- **Why a profile for each run.** The place of the run locks nothing.
  An engine with its tools allowed reads any path that is not denied.
  The price is one shape of settings to know per engine.
- **Why every tool call is allowed.** A run without a person denies
  any call it cannot ask about and returns nothing.
- **Why read-only is checked.** It is verified, never trusted, so that
  nothing an engine wrote is filed.
- **Why names and not versions.** A name then always means the newest
  of its kind. Nothing in the forge changes when a new version
  arrives.
- **Why independence is counted.** Each note is kept out of the other
  engine's reach, but the place of the run alone proves nothing. The
  shared URLs and sentences show whether a second note came from the
  web or from the first note.
- **Why the reviewers on the link are not built yet.** The direction
  holds and the mechanics are built for the research. The reason they
  are not built yet is not recorded.

## A worked example

A research bundle `research/YYYY-MM-DD-<topic>/` has a card
`card-1`, asking one question. The research was started with
`--engine antigravity`.

1. Claude's agent answers `card-1`. Its note is written to the run's
   holding folder, not into the bundle.
2. The script runs the same packet on `antigravity`. The profile
   denies the engine the holding folder, so it cannot read the first
   note. The engine searches the web and returns its answer. The
   packet folder is unchanged, so the note
   `card-1.antigravity.md` is written, with `engine: antigravity`,
   the model word, the usage and the run in its front-matter.
3. The second note has returned, so the first note moves into the
   bundle. The bundle now holds one note per engine for `card-1`.
4. Before filing, the citation script measures the pair:

   ```
   python scripts/forge-cite.py --independence research/YYYY-MM-DD-<topic>/
   ```

   It prints one line per card and pair of engines. The numbers here
   are illustrative:

   ```
   card-1: <engine a> / antigravity: shared URLs 2/9, identical sentences 0/14, text ratio 0.12  independent
   ```

   Two shared sources out of nine and no shared sentence: the second
   note came from the web, not from the first.
5. In the synthesis both answers stand side by side, the engine
   named. Where they agree, this is consistency. Where they differ,
   the difference is spelled out for the principal to judge.

Had the line said `dependent`, the second note would go back to its
agent once with the other note out of reach. Otherwise the synthesis
would say it is no second voice.

## See also

- [How a research is made](the-research.md): the research, the first
  job on this link.
- [The isolated reviewers](isolated-reviewers.md): the reviewers of
  one family and why their agreement is not validation.
- [Research a topic](../use/research-a-topic.md): a research with
  `--engine`.
- [Add an engine](../extend/add-an-engine.md): adding an engine as one
  row of the table.
- [Scripts](../reference/scripts.md): the engine script and the
  citation script, their options.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
