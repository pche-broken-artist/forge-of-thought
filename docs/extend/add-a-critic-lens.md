---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 2a603d2607506d5a
inputs:
  - templates/critic-definition.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/critique/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a critic lens

This page says what a new critic lens consists of: one agent file that reads the quality of a project's documents through one angle. It is written for the extender who adds a lens to the forge.

## Before you start

A lens comes only by the principal's decision (the principal is whoever's thinking is being forged), and only where what it finds genuinely differs from what the existing lenses find. The lenses that exist are listed in [Critic lenses](../reference/critic-lenses.md).

The command `/new-reviewer critic <lens>` adds the lens. Its course, and everything that stands around the agent file, is described in [Add a reviewer](add-a-reviewer.md). This page gives only what belongs to the lens itself.

The addition is recorded and released as any other change of the forge: see [Make a change to the forge](how-a-change-is-made.md).

Everything every lens shares (its subject, its way of working, the shape of its report) belongs to the critic's contract and is not restated in a lens file. What the contract owns is described in [The critic](../about/the-critic.md). For the terms used here, see the [Glossary](../reference/glossary.md).

## The files

One file is the lens: `.claude/agents/critic-<lens>.md`. It is made from the skeleton `templates/critic-definition.md`. The name of the lens is the suffix of the agent name.

The file has two parts and nothing else: the front-matter and the Lens section.

The front-matter has these fields:

- `name`: `critic-<lens>`
- `description`: the roster line of the lens (see below)
- `tools`: `Read, Glob, Grep`, as the skeleton has it
- `model`: `inherit`, so that the lens runs on the model of the session
- `skills`: a list holding `critic-contract`, the contract that is loaded into the lens when it starts

The `description` is the line that the roster shows. The skeleton gives its shape: it names the lens, says what the lens reads in one line, says that it reviews the quality of the documents, and says that it is not a challenger of the thinking. The bare `/critique` command recommends a lens from the fit that its description states, so the description has to say what the lens reads.

A description that carries a colon followed by a space must be quoted whole in single quotes, and an apostrophe inside it is doubled. Otherwise the agent does not register.

The Lens section is the lens's own and has four parts, in this order:

1. What you read: each artefact on its own, or the chain as a whole, and how a target narrows the reading.
2. What to go after: the defects this lens exists to find, as a list of concrete angles.
3. Categories: the vocabulary of the `[category]` field of a finding.
4. Own report sections: what the lens appends to the shared report shape, if anything.

A Lens section specialises the contract. It may narrow what is read or make a shared rule stricter. It never renames, drops or duplicates a shared rule or a field of the report.

## Steps

1. Get the principal's decision that the lens is wanted and that what it finds differs from the existing lenses.
2. Run `/new-reviewer critic <lens>`, with a short lowercase name in place of `<lens>`.
3. Open `.claude/agents/critic-<lens>.md` and check that the front-matter has the five fields above.
4. Write the `description` as the roster line. Quote it whole if it holds a colon followed by a space.
5. Write the four parts of the Lens section. Delete the comment of the skeleton, because the lens file does not keep it.
6. Leave out of the file anything the contract already says.

## Prove it

Run the check of the engine, which compares the agents with the skills they name and with the rest of the core:

```
/check engine
```

Then run the lens on a project, with a target or without one:

```
/critique <lens> [artefact|path] [project-slug]
```

Without a target the lens reads everything it reads. The report is filed under `reviews/` in the project as `YYYY-MM-DD-critique-<lens>.md`.

## Record and release

The new file is recorded and released as any change of the forge. The steps are in [Make a change to the forge](how-a-change-is-made.md).

## A worked example

The principal decides that a lens named `<lens>` is wanted. You type:

```
/new-reviewer critic <lens>
```

The file `.claude/agents/critic-<lens>.md` then has this shape:

```markdown
---
name: critic-<lens>
description: Critic lens "<lens>" — <what this lens reads, in one line>. Reviews the quality of the documents. Not a challenger of the thinking.
tools: Read, Glob, Grep
model: inherit
skills:
  - critic-contract
---

## Lens

<what you read, and how a target narrows it>

<what to go after: a list of concrete angles>

<the categories of a finding>

<own report sections, if any>
```

You fill the four parts of the Lens section, then run `/check engine` and `/critique <lens>` on a project. You should now see the lens in the roster of a bare `/critique`, and a report filed under `reviews/` after the run.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The critic](../about/the-critic.md): what the contract owns.
- [Critic lenses](../reference/critic-lenses.md): the lenses that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
