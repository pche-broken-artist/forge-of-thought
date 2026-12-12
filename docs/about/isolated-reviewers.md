---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 9b40ce80f6716433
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

The isolated reviewers are the three kinds of reviewer the forge has:
the critic, the challenger and the check. This page explains why they
never see the working conversation, how their reports come to be
filed, and what it means when they agree. It is for anyone who uses
the forge, extends it with a new reviewer, or weighs whether its
reviews can be trusted.

## What it is

The forge has three kinds of reviewer, all of one shape and each with
a job of its own:

- [The critic](the-critic.md): reads the quality of the documents,
  never their substance.
- [The challenger](the-challenger.md): reads the substance of the
  thinking, never the quality of a document.
- [The check](the-check.md): verifies mechanical conformance with
  the conventions, never either of the other two.

Each runs as an isolated subagent. A subagent is a separate agent
that Claude launches with a context of its own. An isolated one sees
the project's documents and nothing of the working conversation
between Claude and the principal (the person whose thinking is being
forged). That blindness is the source of a reviewer's value.

A reviewer is not the only isolated subagent of the forge. A
renderer, a documentation agent and a research agent are isolated
too, but they are not reviewers. What holds for all of them alike is
one rule: an isolated subagent sees nothing of the conversation,
reads every input from disk in its own run, and lets no instance fact
(a name, an account, anything of one installation) into what it
returns.

## How it works

**What each one sees.** A reviewer is given its target and reads
everything from disk itself. It reads from disk rather than trusting
what it already holds because the copy of the core file (`CLAUDE.md`)
in its context may be older than the file. It keeps every instance
fact out of its report because a report is a public file, or may be
quoted into one. The rule holds even where an instance fact would
explain a finding.

**Which model it runs on.** Every reviewer runs on the session model,
that is the model the working conversation (the session) runs on. The
light check is the one exception among the reviewers. It verifies
bookkeeping and runs at every save, so it runs on another model,
named in its own agent file. The principal may ask for it on the
session model at a run.

**Who starts it.** A reviewer runs on the principal's word alone. The
word may be given once, in a command's definition that names the
checks it runs, as the commands that save and release do. What is
ruled out is a run on Claude's own judgement.

**What it returns.** Every reviewer returns its report with its
findings unnumbered, and writes nothing itself. The command that ran
it gives the findings their IDs and files the report. It files one
report at a time, so that no ID is given twice. Because the numbering
lies with the command, reviewers may run in parallel.

**How a report is named.** Every report is immutable and dated. Its
name carries the date, the time to the minute and four hex characters
of a hash of its content, in the form
`YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md`.

**How it is settled.** Findings are settled by walkthrough, that is
one finding at a time, each closing with the principal's verdict (see
[Walk through a list](../use/walk-through-a-list.md)). Every finding
and challenge is either fixed or explicitly rejected with a recorded
reason. Rejecting and parking are legitimate outcomes. Silently
ignoring one is not. Nothing blocks: no review is a hard quality
gate, and the principal alone decides what is published.

**What a later run reports.** A finding that was filed is reported
under the ID it already has, as still open, reopened or verified
resolved. A rejected finding is not raised again.

**Where the behaviour lives.** The critic has lenses, the challenger
has personas and the check has checks, one agent file each. The
shared behaviour of each kind is one contract, written once. The
contract owns conduct and isolation, the subject and its boundary,
the way of working and the shape of the report. The agent file owns
only its Lens section. A Lens may narrow what is read or make a
shared rule stricter. It never renames, drops or duplicates a shared
rule. A new lens, persona or check is added by one command on the
principal's decision (see [Add a reviewer](../extend/add-a-reviewer.md)).

**What their agreement means.** Isolation is not independence. The
reviewers share one model family with the author, so their agreement
is never validation; the calibration lies outside, in people or in a
model of another family (see
[Another model family](another-model-family.md)).

## Why

**Why blind.** The reviewers never see the conversation because their
blindness is the source of their value. Beyond that sentence, the
reason is not recorded.

**Why three kinds, kept apart.** Document review and substantive
challenge are two reviewers because an agent doing both does neither
properly. The formal audit benefits from a clean context. The
substantive challenge benefits from a different register entirely.
The check verifies conformance and never substance or document
quality, which remain the critic's and the challenger's territory.

**Why the session model.** One model runs the whole forge, so that
the strongest model it runs on is a decision and never the accident
of a setting that has aged. Speed is bought with context, never with
a weaker reviewer. The light check is the exception because it only
verifies bookkeeping and runs at every save.

**Why only on the principal's word.** A run costs tokens, some checks
a great deal. What is spent is the principal's to decide. There is no
other reason.

**Why the command numbers and files.** The IDs of a project's
findings and challenges are given in one place. Otherwise a check
that every save runs would write into the project at every save, and
two reviewers run at once would take one ID.

**Why every finding has an ID.** A finding without an ID has no place
for its verdict. A rejected one would then return at the next run,
and a user could not tell why one reviewer's findings are kept and
another's are not.

**Why the names carry a time and a hash.** Two branches must not make
the same name. The first report of a day on two branches would share
a name, because the light check runs at every save on every branch.
The time alone is not enough when two people work.

**Why nothing blocks.** Checklists and findings are advisory. The
principal alone decides what is published.

**Why a contract per kind.** The shared texts of the three kinds
differ almost whole, so each kind keeps its own contract and there is
no common one.

**Why agreement is not validation.** What one model family
systematically cannot see, none of the reviewers built on it will
find. Their agreement only means the artefact is consistent under one
set of priors.

**When to challenge.** An artefact is best challenged before the next
layer is first derived from it, while accepted challenges are still
cheap to absorb. Whether to run a challenge again later is left to
whoever runs the process.

## A worked example

The principal of a project `<slug>` has finished a round on its
intent and asks for a critique with one lens and a challenge with one
persona.

1. Claude launches both reviewers at once. Each reads the intent and
   the chain around it from disk. Neither sees what was said in the
   conversation.
2. The critic returns three findings, the challenger two challenges,
   all unnumbered.
3. The commands file one report at a time. The critique becomes
   `reviews/YYYY-MM-DD-critique-<lens>-HHMM-<hash>.md` with the next
   free finding IDs. The challenge gets its own report and the next
   free challenge IDs. No ID is given twice.
4. The principal walks through the list: he accepts two findings,
   rejects one with a reason, parks a challenge and accepts the
   other.
5. At the next critique, a finding fixed earlier that has come back
   is reported under its old ID as reopened. The rejected one is not
   raised again.
6. Both reviewers found the intent's core sound. That means it is
   consistent under one set of priors, not that it is right. A check
   by people or by a model of another family is what would calibrate
   it.

## See also

- [The critic](the-critic.md): what the critic judges.
- [The challenger](the-challenger.md): what the challenger judges.
- [The check](the-check.md): what a check verifies.
- [Add a reviewer](../extend/add-a-reviewer.md): the command that adds
  a lens, a persona or a check.
- [Another model family](another-model-family.md): the link to a
  model of another family, and why its reviewers are not built yet.
- [Walk through a list](../use/walk-through-a-list.md): how findings
  are settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
