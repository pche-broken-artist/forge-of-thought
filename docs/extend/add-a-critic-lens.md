---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 731931693323cfb4
inputs:
  - templates/critic-definition.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/critique/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a critic lens

A critic lens is one reviewer of the quality of a project's documents, defined as a single agent file. This page is for the extender who adds a lens and says what that file holds, so that the lens is the only thing you write.

## Before you start

Add a lens only by the decision of the principal (the person whose thinking is forged), and only where what it finds genuinely differs from what the existing lenses find. The existing lenses are listed in [Critic lenses](../reference/critic-lenses.md).

The command `/new-reviewer critic <lens>` adds the lens and everything that stands around the file. Its course is described in [Add a reviewer](add-a-reviewer.md). This page gives only what belongs to the lens itself.

The lens is recorded and released as any change of the forge: see [Make a change to the forge](how-a-change-is-made.md).

What every lens shares (its subject, its way of working and the shape of its report) belongs to the critic's contract and is described in [The critic](../about/the-critic.md). The lens file restates none of it. A lens is a specialisation of the contract. It may narrow what is read or make a shared rule stricter. It never renames, drops or repeats a shared rule or field.

## The files

One file is yours: `.claude/agents/critic-<lens>.md`. It is made from the skeleton `templates/critic-definition.md`. It holds two things and nothing else:

- the front-matter
- the Lens section

The lens runs as an isolated subagent (a reviewer that sees nothing of the conversation and reads its inputs from disk). The contract skill named in its front-matter is loaded into it at launch.

The front-matter has these fields:

| Field | Value |
|---|---|
| `name` | `critic-<lens>` |
| `description` | the roster line, see below |
| `tools` | `Read, Glob, Grep` |
| `model` | `inherit` |
| `skills` | one entry, `critic-contract` |

The `description` is the line the roster shows. The skeleton gives its shape: `Critic lens "<lens>" — <what this lens reads, in one line>. Reviews the quality of the documents. Not a challenger of the thinking.` Bare `/critique` scans the agent files and recommends a lens by the fit its description states, so the line says what the lens reads.

If the description carries a colon followed by a space, put the whole description in single quotes. An apostrophe inside it is doubled. Otherwise the agent does not register.

The Lens section has four parts:

1. What the lens reads. Each artefact on its own, or the chain as a whole, and how a named target narrows it.
2. What to go after. The defects this lens exists to find, as a list of concrete angles.
3. Categories. The vocabulary of the `[category]` field of a finding.
4. Own report sections. What the lens appends to the shared report shape, if anything.

The comment in the skeleton is deleted in the lens file.

## Steps

1. Get the principal's decision that the lens is to exist.
2. Run `/new-reviewer critic <lens>`.
3. Fill the front-matter from the skeleton. Write the `description` as the roster line, and quote it whole if it holds a colon followed by a space.
4. Write the four parts of the Lens section. Leave out a part where the lens has no material for it.
5. Keep out of the file whatever the contract already says.

## Prove it

Run the check of the engine, which verifies the agents against the rest of the core, among them that every skill an agent names in its front-matter exists:

```
/check engine
```

Then run the lens on a project, naming a target if the lens narrows by one:

```
/critique <lens> <project-slug>
```

You should now see a report that carries your lens name and its own categories, filed under `reviews/` of the project. The lens writes no file itself: it returns its report and the command files it.

## Record and release

Record and release the lens as any change of the forge, by the course in [Make a change to the forge](how-a-change-is-made.md).

## A worked example

A lens `<lens>` reads only the glossary-like parts of the chain. The file `.claude/agents/critic-<lens>.md`:

```markdown
---
name: critic-<lens>
description: 'Critic lens "<lens>" — reads how each term is used across the chain. Reviews the quality of the documents. Not a challenger of the thinking.'
tools: Read, Glob, Grep
model: inherit
skills:
  - critic-contract
---

## Lens

<what the lens reads, and how a target narrows it>

<the angles it goes after, one concrete defect to a line>

<the categories a finding may carry>

<the sections it appends to the report, or none>
```

The description is quoted whole here because it holds a colon followed by a space. The placeholders in the Lens section are filled with the lens's own content.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The critic](../about/the-critic.md): what the contract owns.
- [Critic lenses](../reference/critic-lenses.md): the lenses that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
