---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 2552174813b072b1
inputs:
  - templates/check-definition.md
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a check

This page says what a new check consists of: one agent file that names one concern and holds its own Lens section. It is for the extender who adds a check to the forge. A check is a subagent (an isolated Claude run that sees nothing of the conversation) that verifies mechanical conformance with the conventions and returns a report.

## Before you start

The command `/new-reviewer check <name>` adds a check. Its course, and everything that stands around the file, is described in [Add a reviewer](add-a-reviewer.md). This page gives only what is the check's own.

The addition is recorded and released as any change of the forge: see [Make a change to the forge](how-a-change-is-made.md).

Add a check only where what it finds genuinely differs from the checks that exist (see [Checks](../reference/checks.md)), and only on the decision of the principal (the person whose thinking is being forged). A check owns one concern and none another's.

## The files

One file: `.claude/agents/check-<name>.md`. It is made from the skeleton `templates/check-definition.md`. The name of the check is the suffix of the agent name.

The file holds two things and nothing else.

Front-matter:

- `name`: `check-<name>`.
- `description`: what the check verifies and when it fits, in one line. The roster that bare `/check` prints is made of these descriptions.
- `tools`: read-only, `Read, Glob, Grep`.
- `model`: `inherit`, so that the check runs on the session model.
- `skills`: `check-contract`, the one skill every check shares.

A Lens section, in the three parts the skeleton gives:

1. What the check reads: a project, every project or the engine; how the target narrows it; what a library reduces it to.
2. What it verifies: the rules, each with its owner (a section of `CLAUDE.md`, a template, a position of the intent) cited and never restated, and what is a fact and not a finding.
3. Cost: the scope it reads, named files or the whole, said honestly.

Two things the file does not hold. The shared behaviour (subject, way of working, shape of the report) belongs to the contract and is not copied into the Lens. The check writes nothing: it returns its report in its final message, and the `/check` command files it.

If the description contains a colon followed by a space, put the whole description in single quotes, and double any apostrophe inside it. Otherwise the agent does not register.

## Steps

1. Run `/new-reviewer check <name>`, or copy the skeleton to `.claude/agents/check-<name>.md`.
2. Replace `<name>` in the front-matter and write the description: what the check verifies, and when it fits.
3. Delete the comments of the skeleton from the file.
4. Write the three parts of the Lens section. Cite the owner of each rule, and state which target the check takes and what a missing or an added project slug means to it.
5. Leave the question of who runs the check to the callers. Whether a save or a release runs it is said in the definition of that command, not in the check.

## Prove it

Run the check on the engine:

```
/check engine
```

Then run a check of yours on a project, with the slug of a project you have:

```
/check <name> <slug>
```

Before the agent starts, `/check` remakes the ledger (the file the forge builds at read time as its single source of truth for state) of the target. The agent then reads only the target path. You should see a report that opens with one line, "conforms" or the number of findings. A report with findings is filed in the `reviews/` folder of the target project, and the command offers a walkthrough of them.

## Record and release

The new file is recorded and released like any other change of the forge. The steps are on [Make a change to the forge](how-a-change-is-made.md).

## A worked example

A check named `<name>` that verifies one concern of a project's files:

```
---
name: check-<name>
description: Check "<name>" - verifies <one concern> of a project's files. Verifies conformance with the conventions. Not a critic of the documents, not a challenger of the thinking.
tools: Read, Glob, Grep
model: inherit
skills:
  - check-contract
---

## Lens

<what it reads, what it verifies with the owner of each rule, its cost>
```

You should now see `/check` list it, with its description, when you type bare `/check`.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The check](../about/the-check.md): what the contract owns.
- [Checks](../reference/checks.md): the checks that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
