---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 9f89003e5566acef
inputs:
  - templates/critic-definition.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/critique/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a critic lens

A critic lens is one agent file that makes a critic read the quality of a project's documents from one angle. This page is for the extender who adds a lens and gives only what is the lens's own; everything every lens shares stays in the contract.

## Before you start

A lens comes only by the decision of the principal (the person whose thinking is forged), and only where what it finds genuinely differs from what the lenses that exist find. The list of those is [Critic lenses](../reference/critic-lenses.md).

The command `/new-reviewer critic <lens>` adds the lens and everything that stands around the file; its course is the page [Add a reviewer](add-a-reviewer.md). How the change is proved, recorded and released is [Make a change to the forge](how-a-change-is-made.md). The addition is recorded and released as any change of the forge.

What the contract owns is described in [The critic](../about/the-critic.md): the subject, the way of working and the shape of the report. A lens file does not restate any of it.

## The files

One file: `.claude/agents/critic-<lens>.md`, made from the template `templates/critic-definition.md`. It has two parts and nothing else.

The front-matter:

- `name`: `critic-<lens>`
- `description`: the roster line of the lens
- `tools`: `Read, Glob, Grep`
- `model`: `inherit`
- `skills`: the one entry `critic-contract`

The Lens section, with the four parts the template gives.

The description is what the roster shows, so it says what the lens reads and when it fits. The template's line also says that the lens reviews the quality of the documents and that it is not a challenger of the thinking. A description that carries a colon followed by a space is put whole in single quotes, with an apostrophe inside doubled. Otherwise the agent does not register.

## Steps

1. Copy the template to `.claude/agents/critic-<lens>.md` (or let `/new-reviewer critic <lens>` do it).
2. Fill the front-matter. Replace `<lens>` in the name and write the description. Keep `tools`, `model: inherit` and `skills: critic-contract` as the template has them.
3. Delete the template's comment from the lens file.
4. Write the Lens section in its four parts:
   - What you read: each artefact on its own, or the chain as a whole, and how a target narrows it.
   - What to go after: the defects this lens exists to find, as a list of concrete angles.
   - Categories: the vocabulary of the `[category]` field of a finding.
   - Own report sections: what the lens appends to the shared report shape, if anything. A lens with nothing to append leaves the part out.
5. Leave out anything the contract owns. A Lens section specialises the contract: it may narrow what is read or make a shared rule stricter. It never renames, drops or duplicates a shared rule or field.

## Prove it

Check the engine against itself. The check verifies, among other things, that every skill an agent names in its front-matter exists:

```
/check engine
```

Then run the lens on a project, with a placeholder slug:

```
/critique <lens> <project-slug>
```

You should now see the report of the lens with its delta summary, filed under `reviews/` by `/critique`. A bare `/critique` lists the roster, and the new lens should stand in it with its description.

## Record and release

The change is recorded and released as any change of the forge; the steps are on [Make a change to the forge](how-a-change-is-made.md).

## A worked example

A lens named `<lens>` is added. The file `.claude/agents/critic-<lens>.md` begins:

```
---
name: critic-<lens>
description: Critic lens "<lens>" — <what this lens reads, in one line>. Reviews the quality of the documents. Not a challenger of the thinking.
tools: Read, Glob, Grep
model: inherit
skills:
  - critic-contract
---

## Lens
```

This description has no colon followed by a space, so it stands as it is. If the wording gains one, the whole description is wrapped in single quotes, for example `description: 'Critic lens "<lens>" - reads X: its Y. Reviews the quality of the documents.'`. Under `## Lens` follow the four parts. Then `/check engine` and `/critique <lens> <project-slug>` prove the file.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The critic](../about/the-critic.md): what the contract owns.
- [Critic lenses](../reference/critic-lenses.md): the lenses that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
