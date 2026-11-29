---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: f2c1e66766ee9212
inputs:
  - templates/challenger-definition.md
  - .claude/skills/challenger-contract/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a challenger persona

A challenger persona is one agent file that reviews the substance of the
principal's thinking from a vantage point of its own. This page is for
the extender who adds one, and it covers only what is the persona's own:
the front-matter and the Lens section of that file. The principal is the
person whose thinking is being forged.

## Before you start

A persona is added only by the principal's decision, and only where what
it finds genuinely differs from what the existing personas find. The
personas that exist, and what each hunts, are listed in
[Challenger personas](../reference/challenger-personas.md); check there
first.

The command `/new-reviewer challenger <persona>` adds the persona. Its
course, and everything that stands around the file, is on
[Add a reviewer](add-a-reviewer.md). How a change is proved, recorded
and released is on [Make a change to the forge](how-a-change-is-made.md);
the new persona is recorded and released as any change of the forge.

What every persona shares (its subject, its way of working, the shape of
its report) belongs to the challenger contract, a skill that each
persona file names in its front-matter. [The challenger](../about/the-challenger.md)
explains it. Your file does not restate it. For terms of the forge, see
the [Glossary](../reference/glossary.md).

## The files

One file: `.claude/agents/challenger-<persona>.md`, made from the
skeleton `templates/challenger-definition.md`. It holds the
front-matter and a Lens section, and nothing else. The skeleton's
comments are deleted in the persona file.

The roster is not kept in a list. `/challenge` scans
`.claude/agents/challenger-*.md`, so a new file is on the roster as soon
as it exists.

## Steps

1. Write the front-matter. It has these fields:
   - `name`: `challenger-<persona>`. The persona's name is the suffix.
   - `description`: one line saying who this persona is and what blind
     spots it exists to find. The skeleton gives the pattern: the
     persona's name in quotes, who it is, then that it challenges the
     substance of the principal's thinking and is not a document
     auditor.
   - `tools`: `Read, Glob, Grep, WebSearch, WebFetch`. The web tools are
     there because a persona grounds a claim in how the world works.
   - `model`: `inherit`. The persona runs on the session's model.
   - `skills`: a list holding `challenger-contract`. This is how the
     contract is loaded into the persona.
2. Mind the colon. If the description has a colon followed by a space,
   put the whole description in single quotes (an apostrophe inside is
   doubled). Otherwise the agent does not register.
3. Write the Lens section, headed `## Lens`, in two parts:
   - Who you are: a role of its own (for example a CTO or a
     strategist), never a mirror of the principal. It gives the register
     and the vantage point from which the persona reviews the thinking
     as an equal, with no stake in the principal being right.
   - What to go after: the blind spots this lens exists to find, as a
     list of concrete angles.
4. Keep the Lens to its own. A Lens may narrow what is read or make a
   shared rule stricter. It never renames, drops or duplicates a rule or
   a field of the contract.
5. Delete the skeleton's comments from the file.

You should now see one file under `.claude/agents/` named
`challenger-<persona>.md`, whose body is the Lens section alone.

## Prove it

Run the engine check:

```
/check engine
```

You should now see the check report no finding about the new agent file,
such as a skill named in its front-matter that does not exist.

Then run the persona on a target, a project of your choice:

```
/challenge <persona> 10-intent <project-slug>
```

You should now see the persona on the roster of a bare `/challenge`, and
a report returned, filed under `challenges/` and offered for a
walkthrough.

## Record and release

The addition is recorded and released as any change of the forge; the
steps are on [Make a change to the forge](how-a-change-is-made.md).

## A worked example

For a persona with the placeholder name `<persona>`, the file
`.claude/agents/challenger-<persona>.md` reads:

```
---
name: challenger-<persona>
description: Challenger persona "<persona>" - <who this is, in one line>. Challenges the substance of the principal's thinking. Not a document auditor.
tools: Read, Glob, Grep, WebSearch, WebFetch
model: inherit
skills:
  - challenger-contract
---

## Lens

<Who you are: the role, the register and the vantage point.>

<What to go after: a list of concrete blind spots.>
```

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The challenger](../about/the-challenger.md): what the contract owns.
- [Challenger personas](../reference/challenger-personas.md): the personas that exist and what each hunts.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
