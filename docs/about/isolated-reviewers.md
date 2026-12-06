---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: b450b5c9e10f0957
inputs:
  - CLAUDE.md#Isolated reviewers
  - .claude/skills/check/SKILL.md
  - .claude/agents/check-light.md
  - projects/forge/10-intent.md#POS.0400
  - projects/forge/10-intent.md#POS.1120
  - projects/forge/10-intent.md#POS.1140
  - projects/forge/10-intent.md#POS.1720
  - projects/forge/10-intent.md#POS.0430
  - projects/forge/10-intent.md#POS.0440
  - projects/forge/10-intent.md#POS.0450
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.0790
  - projects/forge/10-intent.md#POS.0930
  - projects/forge/10-intent.md#REJ.0080
---

# The isolated reviewers

The isolated reviewers are the three kinds of reviewer of the forge:
the critic, the challenger and the check. Each one reads a project's
documents in a run of its own and never sees the conversation in
which they were written. This page explains what they share, how a
run goes from launch to settled findings, and what it means when
they agree. It is for anyone who uses the reviewers, extends them or
wants to judge how far their verdicts can be trusted.

## What it is

The three kinds of reviewer have one shape and strictly separate
jobs:

- [The critic](the-critic.md): reads the quality of the documents,
  never the substance.
- [The challenger](the-challenger.md): reads the substance of the
  thinking, never the quality of a document.
- [The check](the-check.md): verifies mechanical conformance with the
  conventions, never substance or quality.

Each runs as an isolated subagent. A subagent is a separate run of
Claude, the machine, launched for one job with its own context. The
reviewer sees the project's documents and nothing of the working
conversation between Claude and the principal (the person whose
thinking is being forged). That blindness is the source of its
value.

The reviewers share their isolation with every other isolated
subagent of the forge: the renderer, the documentation agents and
the research agent. Those others are not reviewers. What holds for
all of them fits in one statement: such an agent sees nothing of the
conversation, reads every input from disk in its own run, and lets
no fact of the instance (one installation of the forge, with its
people and its accounts) into what it returns.

## How it works

### The model a reviewer runs on

Every reviewer runs on the session model. The session is the
principal's working conversation with Claude, and the session model
is the model that conversation runs on, chosen once as a preference
of the instance.

The light check is the one exception among the reviewers. It
verifies bookkeeping against the templates and the rules, and it
runs at every save. It therefore runs on another model, named in its
own agent file by an alias that does not age. The principal may ask
for it on the session model at a run. Every other check, the critic
and the challenger stay on the session model.

### Who starts a run

A reviewer runs on the principal's word alone. The word may be given
once, in the definition of a command that names the checks it runs:
saving and releasing are such commands. What is ruled out is a run
started on Claude's own judgement.

### What a run returns, and who files it

The reviewer writes nothing. It returns its report, with its
findings unnumbered. A finding is one result of a reviewer's run.
The command that launched it then gives each finding the next free
ID of the project, files the report, and does so one report at a
time. Several reviewers of any kind may run in parallel, and their
reports are still filed one after another.

A report is immutable once filed, and it is dated. Its name carries
the date, the time to the minute and four characters of a short hash
of its content, in the form
`YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md`.

### How findings are settled

Findings are settled by walkthrough. A walkthrough works a list of
items one at a time, each closed by the principal's verdict, and how
it runs is [Walk through a list](../use/walk-through-a-list.md).
Every finding and challenge is either fixed or rejected explicitly
with a recorded reason. Rejecting and parking are legitimate
outcomes. Silently ignoring a finding is not.

Nothing blocks. The findings are advisory, and the principal alone
decides what is published.

On a later run, a filed finding is reported under the ID it already
has, in one of these states:

- still open;
- reopened;
- verified resolved.

A rejected finding is not raised again.

### Contract and Lens

The shared behaviour of each kind of reviewer is written once, in one
contract for that kind. The contract owns the conduct and the
isolation, the subject and its boundary, the way of working and the
shape of the report. Each critic lens, challenger persona or check is
one agent file, and that file owns only its Lens section: what it
reads, what it goes after, its categories and its own report
sections. A Lens may narrow what is read or make a shared rule
stricter. It never renames, drops or duplicates a shared rule.

A new lens, persona or check is added by one command, on the
principal's decision, as [Add a reviewer](../extend/add-a-reviewer.md)
describes.

### When a challenge pays most

An artefact (a document of the chain, such as the intent; see the
[Glossary](../reference/glossary.md)) is best challenged before the
next layer is first derived from it. At that point an accepted
challenge is still cheap to absorb. Whether it runs again later is
left to the judgement of whoever runs the process.

## Why

**Why blind.** The blindness of the reviewer is the source of its
value. Beyond that statement, the reason is not recorded.

**Why every input from disk.** The copy of the core rules in an
agent's context may be older than the file on disk.

**Why no instance fact.** A report is a public file, or may be quoted
into one. The rule holds even where a fact of the instance would
explain a finding.

**Why the session model.** The strongest model the forge runs on is
then a decision, never an accident of a pinned model that has aged.
Speed is bought with context, not with a weaker reviewer.

**Why the light check is the exception.** It verifies bookkeeping
only and it runs at every save.

**Why only on the principal's word.** A run costs tokens, some checks
a great deal. What is spent is the principal's to decide. There is no
other reason.

**Why two reviewers and not one.** An agent doing both the review of
the documents and the challenge of the substance does neither
properly. The formal review benefits from a clean context. The
challenge benefits from a different register entirely.

**Why the command numbers and files.** The IDs of a project's
findings and challenges are then given in one place. Otherwise a
check that runs at every save would write into the project at every
save. Otherwise also two reviewers run at once would take one ID.

**Why every finding has an ID.** A finding without an ID has no place
for its verdict. A rejected finding would then return at the next
run, and a user could not tell why one reviewer's findings are kept
and another's are not.

**Why the name carries the time and a hash.** Two branches must not
make the same name. The first report of a day on two branches would
clash, since every save runs the light check. The time alone is not
enough when two people work on one project.

**Why one contract per kind.** Shared behaviour is written once and
never copied. The shared texts of the three kinds differ almost
whole, so each kind keeps its own contract and there is no common
one.

**Why a new lens only where it finds something different.** The rule
is that a new lens, persona or check comes only where what it finds
genuinely differs from its neighbours. The reason is not recorded.

**Why immutable reports and settling by walkthrough.** The reason is
not recorded.

### Isolation is not independence

The author, the critic and the challengers share one model family.
What that family systematically cannot see, none of them will find.
Agreement between the reviewers is therefore never treated as
validation. It only means that the artefact is consistent under one
set of priors.

The calibration point lies outside: review by people, or by a model
of a different family, invited at the principal's discretion. How a
model of another family is reached, and why reviewers on it are not
built yet, is explained in
[Another model family](another-model-family.md).

## A worked example

The principal of a project `example-project` has revised its intent
and asks for two reviewers at once: a critic lens on the intent and a
challenger persona on the same artefact.

1. Each reviewer starts in its own run. It reads the intent and the
   documents around it from disk. It knows nothing of the
   conversation in which the intent was revised.
2. Both return their reports. The critic's report holds three
   findings, the challenger's two challenges, all unnumbered.
3. The command files the critic's report first and gives its
   findings the next free IDs of the project. Then it files the
   challenger's report and numbers its challenges. No ID is given
   twice, although the two ran in parallel.
4. In the walkthrough the principal accepts two findings, which are
   fixed in the intent. He rejects the third with a recorded reason,
   and he parks one challenge.
5. Later the critic runs again. The rejected finding is not raised
   again. A fixed finding whose fix holds is reported as verified
   resolved under its old ID.
6. Neither reviewer questioned one assumption the intent rests on.
   That silence is not proof that the assumption is sound. It is
   consistency under one set of priors, and a colleague's reading or
   a model of another family is where it would be tested.

## See also

- [The critic](the-critic.md): what the critic judges.
- [The challenger](the-challenger.md): what the challenger judges.
- [The check](the-check.md): what a check verifies.
- [Add a reviewer](../extend/add-a-reviewer.md): the command that adds
  a lens, a persona or a check.
- [Another model family](another-model-family.md): the link to a model
  of another family, and why its reviewers are not built yet.
- [Walk through a list](../use/walk-through-a-list.md): how findings
  are settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
