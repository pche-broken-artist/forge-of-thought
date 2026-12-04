---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 6c38e9ca4c480ec1
inputs:
  - templates/critic-definition.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/critique/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a critic lens

A critic lens is one agent file that reads the quality of a project's
documents through one angle. This page is for the extender who adds a
lens, and it says what the lens file itself consists of.

## Before you start

A lens is added by the command `/new-reviewer critic <lens>`. Its
course, and everything that stands around the file, is on
[Add a reviewer](add-a-reviewer.md). How any change is proved,
recorded and released is on
[Make a change to the forge](how-a-change-is-made.md). The new lens
is recorded and released as any change of the forge.

Add a lens only by the principal's decision (the person whose thinking
is being forged), and only where what it finds genuinely differs from
what the existing lenses find. The existing lenses are listed on
[Critic lenses](../reference/critic-lenses.md).

Everything every lens shares belongs to the contract: its subject, its
way of working and the shape of its report. It is described on
[The critic](../about/the-critic.md). Your file restates none of it.

## The files

One file, `.claude/agents/critic-<lens>.md`, made from the skeleton
`templates/critic-definition.md`. The name after `critic-` is the name
of the lens. The file holds front-matter and a Lens section, and
nothing else.

## Steps

1. Write the front-matter with these fields:
   - `name`: `critic-<lens>`
   - `description`: the roster line, see step 2
   - `tools`: `Read, Glob, Grep`
   - `model`: `inherit`
   - `skills`: a list with one member, `critic-contract`
2. Write the description as one line. It says what the lens reads,
   then that it reviews the quality of the documents, and that it is
   not a challenger of the thinking. The bare `/critique` command scans
   these files and recommends a lens by the fit its description states,
   so the description is what the roster shows.
3. Check the description for a colon followed by a space. If it has
   one, put the whole description in single quotes, and double any
   apostrophe inside it. Otherwise the agent does not register.
4. Write the Lens section in four parts, in this order:
   - **What you read.** Each artefact on its own, or the chain as a
     whole, and how a target narrows it. A target is an artefact or a
     file named when the lens is run. Where the target gives the lens
     nothing to work on, the contract has the report say so.
   - **What to go after.** The defects this lens exists to find, as a
     list of concrete angles.
   - **Categories.** The vocabulary of the `[category]` field of a
     finding.
   - **Own report sections.** What the lens appends to the shared
     report shape, if anything.
5. Delete the comment that the skeleton carries. The lens file keeps
   no comment of it.
6. Keep the Lens section a specialisation of the contract. It may
   narrow what is read or make a shared rule stricter. It never
   renames, drops or duplicates a shared rule or field.

## Prove it

Run the check of the core against itself:

```
/check engine
```

It verifies the core, the agents folder among it. For an agent it
verifies that every skill named in its front-matter exists, because
Claude Code skips a missing skill silently.

Then run the lens on a project. Name the lens, and a target if you
want one:

```
/critique <lens> [artefact|path] [project-slug]
```

The lens runs as an isolated subagent (a helper that sees nothing of
the conversation and reads its inputs from disk). It writes no file and
returns its report. The command files the report under `reviews/` and
numbers each new finding.

You should now see a report with the front-matter of the shared shape,
carrying `lens: <lens>`, and findings whose categories are the ones
your Lens section names.

## Record and release

The change is recorded and released as any change of the forge:
[Make a change to the forge](how-a-change-is-made.md) gives the course.

## A worked example

The lens `<lens>` is added so that it reads one thing and names its own
categories. The file is `.claude/agents/critic-<lens>.md`:

```
---
name: critic-<lens>
description: Critic lens "<lens>" - <what this lens reads, in one line>. Reviews the quality of the documents. Not a challenger of the thinking.
tools: Read, Glob, Grep
model: inherit
skills:
  - critic-contract
---

## Lens

<What you read: the artefacts, and how a target narrows them.>

<What to go after: a list of concrete angles.>

<Categories: the words of the [category] field.>

<Own report sections, or none.>
```

The description above has no colon followed by a space, so it stands
unquoted. A description that had one would be written between single
quotes, as the description of the engine check is.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The critic](../about/the-critic.md): what the contract owns.
- [Critic lenses](../reference/critic-lenses.md): the lenses that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
