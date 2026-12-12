---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 1d71105e0c1b75cb
inputs:
  - templates/check-definition.md
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a check

This page says what a new check consists of: one agent file that
verifies one concern of conformance, written for the person who
extends the forge. A check is a read-only reviewer that tests whether
files follow the conventions of the engine and never judges substance
or quality.

## Before you start

The command `/new-reviewer check <name>` adds a check. What stands
around the file, and the course of the command, is described in
[Add a reviewer](add-a-reviewer.md). This page gives only what is the
check's own.

A new check comes only by the decision of the principal, the person
whose thinking is forged, and only where what it finds differs from
what the existing checks find. The roster of checks that exist is in
[Checks](../reference/checks.md).

The addition is recorded and released as any other change of the
forge: see [Make a change to the forge](how-a-change-is-made.md).

A check runs as an isolated subagent: an agent that sees nothing of
the conversation and reads every input from disk in its own run. What
the shared behaviour of a check is stays in its contract, described
in [The check](../about/the-check.md). The check file does not repeat
it.

## The files

A check is one file: `.claude/agents/check-<name>.md`. It is made
from the skeleton `templates/check-definition.md`. The file has two
parts and nothing else.

Front-matter:

- `name`: `check-<name>`.
- `description`: what the check verifies and when it fits, in one
  line. It ends by saying the check verifies conformance with the
  conventions and is neither a critic of documents nor a challenger of
  thinking.
- `tools`: `Read, Glob, Grep`. The check is read-only.
- `model`: `inherit`, so that the check runs on the model of the
  session.
- `skills`: the one entry `check-contract`, which loads the shared
  behaviour into the agent.

A description that contains a colon followed by a space is put whole
into single quotes, with an apostrophe inside doubled. Otherwise the
agent does not register.

The Lens section, the check's own part, in the three parts the
skeleton gives:

1. What you read: a project, every project or the engine; how the
   target narrows it; what a library reduces it to.
2. What you verify: the rules, each cited with its owner (a section of
   `CLAUDE.md`, a template, a position of the intent) and never
   restated; and which states are a fact and not a finding.
3. Cost: the scope the check reads, as named files or as the whole,
   honestly.

## Steps

1. Choose the one concern the check owns. A check has one concern and
   takes none that belongs to another check. Checks never call each
   other; combining them is the business of the caller.
2. Run `/new-reviewer check <name>`, or copy the skeleton to
   `.claude/agents/check-<name>.md`.
3. Fill the front-matter. Write the description so that someone
   reading the roster knows when the check fits.
4. Write the Lens section in its three parts. Name the owner of every
   rule you verify. The check reads the rule at its owner in every
   run.
5. Delete the comments of the skeleton. Keep none of them in the
   check file.
6. Leave out of the file everything the contract owns: the way of
   working, the report shape and the handling of known findings.

The check writes nothing. It returns its report, and the `/check`
procedure files the report. Whether a save or a release runs the
check is said by the definition of that caller, not by the check
file.

## Prove it

Run the check on the engine:

```
/check engine
```

Replace `engine` with the name of your check where it takes the
engine root, which is the target with no slug. A check that takes a
project is run with its slug:

```
/check <name> <project-slug>
```

Which of the two targets a check takes, and what a missing or an added
slug means to it, is said by its Lens section. You should now see
either the one line "conforms" or a ranked list of findings, each with
a place, the rule it breaks with its owner, and one proposed fix. A
report that says "conforms" is filed nowhere. A report with findings
is filed in the target project and offered for a walkthrough.

## Record and release

Record the change and release it as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes. For
the full list of terms used here, see the [Glossary](../reference/glossary.md).

## A worked example

You want a check named `<name>` that verifies one concern of a
project.

1. Run `/new-reviewer check <name>`. The file
   `.claude/agents/check-<name>.md` appears from the skeleton.
2. Set the front-matter: `name: check-<name>`, a one-line description
   that says what it verifies and when it fits, `tools: Read, Glob,
   Grep`, `model: inherit`, and `skills` with the entry
   `check-contract`.
3. Write the Lens section. In part one, say that you read a project by
   its path. In part two, list the rules, each with its owner. In part
   three, say which files the check reads.
4. Run `/check <name> <project-slug>`. You should now see a report in
   the shape of the contract, with findings or the line "conforms".
5. Record and release the change.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The check](../about/the-check.md): what the contract owns.
- [Checks](../reference/checks.md): the checks that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
