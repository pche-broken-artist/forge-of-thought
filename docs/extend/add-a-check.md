---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: cc896cd6fa91a3c5
inputs:
  - templates/check-definition.md
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a check

This page is for the extender who wants a new check: one agent file
that verifies one kind of conformance with the conventions. It gives
what is the check's own, the file and its Lens section. Everything
else about adding a reviewer stands on another page.

## Before you start

A check is added with `/new-reviewer check <name>`. The course of that
command, and everything that stands around the file, is on
[Add a reviewer](add-a-reviewer.md). How a change is proved, recorded
and released is on [Make a change to the forge](how-a-change-is-made.md).
The new check is recorded and released as any other change of the
forge.

Two terms are used here. The principal is the person whose thinking is
being forged. A subagent is an isolated Claude run that sees nothing of
the conversation and reads its inputs from disk. Every check is such a
subagent.

Read [The check](../about/the-check.md) first if you do not know what
the shared contract of the checks owns. The contract is not repeated
in the file you write. The checks that already exist are listed on
[Checks](../reference/checks.md), and the terms of the forge are in the
[Glossary](../reference/glossary.md).

## The files

A check is one file:

- `.claude/agents/check-<name>.md`

It is made from the skeleton `templates/check-definition.md`. The file
has front-matter and a Lens section, and nothing else.

The front-matter carries these fields:

- `name`: `check-<name>`.
- `description`: what the check verifies and when it fits. The roster
  of checks is the scan of these descriptions, so the line is what
  tells the principal when to run the check.
- `tools`: read-only, `Read, Glob, Grep`.
- `model`: `inherit`, so the check runs on the model of the session.
- `skills`: the one entry `check-contract`, which brings the shared
  behaviour into the agent.

When the description contains a colon followed by a space, put the
whole description in single quotes. An apostrophe inside it is doubled.
Otherwise the agent does not register.

The Lens section is the check's own and has three parts:

1. What it reads: a project, every project or the engine, how the
   target narrows that, and what a library reduces it to.
2. What it verifies: the rules, each with its owner cited and never
   restated, and what counts as a fact rather than a finding.
3. Its cost: the scope it reads, named files or the whole, said
   honestly.

Keep to one concern per check. A check owns one concern and none
another's, and checks never call each other. Which checks a save or a
release runs is decided by the definition of that caller, not by the
check.

A check writes nothing. It returns its report, and the `/check`
procedure files it and gives each new finding its number.

## Steps

1. Run `/new-reviewer check <name>` and follow the course on
   [Add a reviewer](add-a-reviewer.md).
2. Fill the description: one line that says what the check verifies,
   and when it fits.
3. Write the three parts of the Lens section. For every rule name the
   place where it is stated, and do not copy it.
4. Say in the Lens what a missing or an added project slug means to the
   check, because `/check` leaves that to the Lens.
5. Delete the comments of the skeleton from the file. Keep the
   read-only tools and `model: inherit`.

## Prove it

Run the check on the engine:

```
/check <name>
```

Use this form when the check takes the engine root and no slug. A check
whose Lens takes a project is run on one:

```
/check <name> <slug>
```

You should see the agent return a report headed `Check (<name>)` with
either "conforms" or a ranked list of findings, each with a place, a
rule and a one-sentence fix. A report with findings is filed under
`reviews/` of the target project, and "conforms" is filed nowhere.

Then run `/check` bare. You should see the new check in the roster with
the line of its description.

## Record and release

The file is recorded and released as any change of the forge. The steps
are on [Make a change to the forge](how-a-change-is-made.md).

## A worked example

You want a check `<name>` that verifies one concern of the files of a
project.

1. Run `/new-reviewer check <name>`. The file
   `.claude/agents/check-<name>.md` appears from the skeleton.
2. Set the front-matter: `name: check-<name>`, a description such as
   `Check "<name>" - <what it verifies and when it fits>`, the tools
   `Read, Glob, Grep`, `model: inherit` and the skill `check-contract`.
3. Write the Lens. Part one says that the check reads a project by its
   path and which of its files. Part two lists the rules, each as a
   citation of its owner. Part three says that the check reads the named
   files once.
4. Run `/check <name> <slug>` on a project. You should see a report
   with findings or "conforms".
5. Record and release the file as any change.
