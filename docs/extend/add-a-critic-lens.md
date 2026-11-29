---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 502a6a29ec377b36
inputs:
  - templates/critic-definition.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/critique/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a critic lens

This page says what a new critic lens consists of: one agent file, made
from a template, of which only the front-matter and one section are
yours to write. It is for the extender who has decided that the forge
needs a new way of reading the quality of documents. A critic lens is
one reader of a project's documents, run as an isolated subagent (a
helper that sees nothing of the conversation) through `/critique`.
Terms of the forge are one line each in the
[Glossary](../reference/glossary.md).

## Before you start

The command `/new-reviewer critic <lens>` adds the lens, together with
everything that stands around the file. Its course is the page
[Add a reviewer](add-a-reviewer.md); this page gives only what is the
lens's own.

A new lens is added only by the principal's decision (the principal is
the person whose thinking is being forged). It is added only where what
it finds genuinely differs from what the existing lenses find. The
lenses that exist are listed on the page
[Critic lenses](../reference/critic-lenses.md). Check there first.

The addition is recorded and released as any change of the forge; how
that goes is the page [Make a change to the forge](how-a-change-is-made.md).

What every lens shares is owned by the contract, which is loaded into
each lens when it runs. You restate none of it in your file. What the
contract holds is on the page [The critic](../about/the-critic.md).

## The files

One file: `.claude/agents/critic-<lens>.md`. It is made from the
template `templates/critic-definition.md`, and it holds the
front-matter and a section headed Lens, nothing else. The roster of
lenses is the scan of the files of this name, so no list needs
updating by hand.

## Steps

1. Choose the lens name. It is the suffix of the file name, and the
   agent's `name` is `critic-<lens>`.
2. Write the front-matter. It has five fields:
   - `name`: `critic-<lens>`.
   - `description`: the roster line. It says what this lens reads and
     when it fits, because `/critique` recommends a lens by the fit its
     description states. The template's wording ends with the two
     sentences that mark the boundary: the lens reviews the quality of
     the documents, and it is not a challenger of the thinking.
   - `tools`: `Read, Glob, Grep`. The lens reads and writes nothing.
   - `model`: `inherit`. Every reviewer runs on the model of the
     session.
   - `skills`: a list with one entry, `critic-contract`.
3. Quote the description if it needs it. When the description holds a
   colon followed by a space, put the whole description in single
   quotes, and double any apostrophe inside it. Otherwise the agent
   does not register.
4. Write the Lens section in four parts:
   - What you read: each artefact on its own, or the chain as a whole,
     and how a target narrows it. A target is an artefact or a file
     that `/critique` passes in; without one the lens reads everything
     it reads.
   - What to go after: the defects this lens exists to find, as a list
     of concrete angles.
   - Categories: the vocabulary of the `[category]` field of a finding.
   - Own report sections: what the lens appends to the shared report
     shape, if anything.
5. Delete the template's comment from the file.

A Lens section specialises the contract and never replaces it. It may
narrow what is read, or make a shared rule stricter. It may not rename,
drop or repeat a shared rule or field.

## Prove it

Run the check of the engine, which verifies among other things that the
agents on disk agree with the rest of the core and that every skill an
agent names exists:

```
/check engine
```

Then run the lens on a project. Without a lens name the bare command
lists the roster, which should now show yours:

```
/critique
/critique <lens> <project-slug>
```

You should now see the lens in the roster, and a report that carries
your categories and your own sections.

## Record and release

Record the change and release it as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

The lens is named `<lens>`. Its file, `.claude/agents/critic-<lens>.md`,
holds this:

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

<the four parts: what you read; what to go after; categories;
own report sections>
```

If the description you write holds a colon followed by a space, quote
the whole line:

```
description: 'Critic lens "<lens>" - <what it reads: and when it fits>. Reviews the quality of the documents. Not a challenger of the thinking.'
```

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The critic](../about/the-critic.md): what the contract owns.
- [Critic lenses](../reference/critic-lenses.md): the lenses that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
