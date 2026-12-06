---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: c0434875d0230c87
inputs:
  - templates/challenger-definition.md
  - .claude/skills/challenger-contract/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a challenger persona

This page tells an extender what a new challenger persona consists of:
one agent file with a front-matter and a Lens section. A challenger
persona is an isolated reviewer that challenges the substance of the
principal's thinking (the principal is the person whose thinking is
being forged). The page gives only what is the persona's own.

## Before you start

A new persona is added only by the principal's decision, and only
where what it finds genuinely differs from what the existing personas
find. The personas that exist and what each hunts are listed in
[Challenger personas](../reference/challenger-personas.md); read them
first.

The command `/new-reviewer challenger <persona>` adds the persona. Its
course, and everything that stands around the file, is on
[Add a reviewer](add-a-reviewer.md). How a change is proved, recorded
and released is on [Make a change to the forge](how-a-change-is-made.md);
a persona is recorded and released as any change of the forge.

## The files

A persona is one file, `.claude/agents/challenger-<persona>.md`, made
from the skeleton `templates/challenger-definition.md`. Nothing else
belongs to the persona itself. The roster is the scan of the files
`.claude/agents/challenger-*.md`, so no list needs a new row for it.

The behaviour every persona shares (the subject, the way of working,
the shape of the report) is owned by the contract skill
`.claude/skills/challenger-contract/SKILL.md`. It is described on
[The challenger](../about/the-challenger.md). The persona file does not
restate it.

## Steps

1. Fill the front-matter of the file:
   - `name`: `challenger-<persona>`.
   - `description`: one line saying who the persona is, then that it
     challenges the substance of the principal's thinking and is not a
     document auditor. If the description holds a colon followed by a
     space, put the whole description in single quotes (an apostrophe
     inside is doubled). Otherwise the agent does not register.
   - `tools`: `Read, Glob, Grep, WebSearch, WebFetch`. The web tools are
     there because a persona grounds a claim in how the world works.
   - `model`: `inherit`, so that the persona runs on the model of the
     session.
   - `skills`: a list with `challenger-contract`, which loads the shared
     behaviour into the subagent (an isolated agent that sees nothing
     of the conversation).
2. Delete the comment of the skeleton from the file.
3. Write the section `## Lens` in two parts:
   - Who you are: a role of its own, such as a CTO or a strategist,
     never a mirror of the principal. It gives the register and the
     vantage point from which the persona reviews the thinking as an
     equal, with no stake in the principal being right.
   - What to go after: the blind spots this lens exists to find, as a
     list of concrete angles.
4. Write nothing else in the file. The Lens section specialises the
   contract; it never renames, drops or repeats a shared rule.

## Prove it

Check that the engine agrees with itself, the new agent included:

```
/check engine
```

Then run the persona on a target, to see that it registers and returns
a report:

```
/challenge <persona>
```

Bare `/challenge` lists the personas, so the new one should stand in
that list.

## Record and release

The change is recorded and released as any other change of the forge,
by the course on
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

The persona `<persona>` is a reviewer that reads the thinking from a
vantage point of its own. The file `.claude/agents/challenger-<persona>.md`
holds:

```
---
name: challenger-<persona>
description: Challenger persona "<persona>" — <who this is, in one line>. Challenges the substance of the principal's thinking. Not a document auditor.
tools: Read, Glob, Grep, WebSearch, WebFetch
model: inherit
skills:
  - challenger-contract
---

## Lens

<Who you are: the role, the register, the vantage point.>

<What to go after: the blind spots, as a list of concrete angles.>
```

Then `/check engine` and `/challenge <persona>` prove it.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The challenger](../about/the-challenger.md): what the contract owns.
- [Challenger personas](../reference/challenger-personas.md): the personas that exist and what each hunts.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
