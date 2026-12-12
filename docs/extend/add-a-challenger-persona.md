---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 32bb1dd7b8e644e6
inputs:
  - templates/challenger-definition.md
  - .claude/skills/challenger-contract/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a challenger persona

A challenger persona is one agent file that gives the challenger a role of its own and a list of blind spots to hunt in the principal's thinking (the principal is whoever's thinking is being forged). This page is for the extender who adds a persona and says what in that file is the persona's own.

## Before you start

A persona is added only by the principal's decision, and only where what it finds genuinely differs from the personas that exist. The list of those, with what each hunts, is [Challenger personas](../reference/challenger-personas.md).

The command that adds a persona is `/new-reviewer`. Its course, and everything that stands around the file, is on [Add a reviewer](add-a-reviewer.md). This page gives only what is the persona's own.

The addition is recorded and released as any change of the forge: see [Make a change to the forge](how-a-change-is-made.md).

What the persona does not own is the behaviour every challenger shares (its subject, its way of working, the shape of its report). That belongs to the contract, described on [The challenger](../about/the-challenger.md). A persona file never restates it.

## The files

One file, made from the skeleton `templates/challenger-definition.md`:

```
.claude/agents/challenger-<persona>.md
```

The persona's name is the suffix of the file name. The roster is scanned from the files `.claude/agents/challenger-*.md`, so no list needs an edit.

## Steps

1. Run the command. It makes the file from the skeleton.

   ```
   /new-reviewer challenger <persona>
   ```

2. Fill the front-matter. It has these fields:

   - `name`: `challenger-<persona>`.
   - `description`: `Challenger persona "<persona>"`, then who this is in one line, then that it challenges the substance of the principal's thinking and is not a document auditor. This line is what the roster shows.
   - `tools`: `Read, Glob, Grep, WebSearch, WebFetch`. Web search is part of the list because a persona grounds a claim externally.
   - `model`: `inherit`.
   - `skills`: one entry, `challenger-contract`.

3. If the description holds a colon followed by a space, put the whole description in single quotes, and double any apostrophe inside it. Otherwise the agent does not register.

4. Write the `## Lens` section, in the two parts the skeleton gives:

   - **Who you are:** a role of its own (a CTO, a strategist), never a mirror of the principal. It states the register and the vantage point from which the persona reviews the thinking as an equal, with no stake in the principal being right.
   - **What to go after:** the blind spots this lens exists to find, as a list of concrete angles.

5. Delete the skeleton's comment from the file. Nothing else belongs in it: front-matter and Lens section only.

## Prove it

Check the engine against itself. The check confirms, among other things, that every skill an agent names in its front-matter exists.

```
/check engine
```

Then run the persona on a target of a project:

```
/challenge <persona> <artefact> <project-slug>
```

You should now see the persona in the bare roster (`/challenge` with no argument) and, after the run, its report filed under `challenges/` in the project.

## Record and release

Record and release the file as any change of the forge, by the course on [Make a change to the forge](how-a-change-is-made.md).

## A worked example

You want a persona called `<persona>`, a role that looks at the thinking from a vantage point no existing persona takes.

1. The principal decides it is needed.
2. You run `/new-reviewer challenger <persona>`. The file `.claude/agents/challenger-<persona>.md` appears.
3. The front-matter reads:

   ```
   ---
   name: challenger-<persona>
   description: Challenger persona "<persona>" - <who this is, in one line>. Challenges the substance of the principal's thinking. Not a document auditor.
   tools: Read, Glob, Grep, WebSearch, WebFetch
   model: inherit
   skills:
     - challenger-contract
   ---
   ```

4. Under `## Lens` you write who the persona is, then the list of angles it hunts.
5. `/check engine` passes, and `/challenge <persona> <artefact> <project-slug>` returns a report.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The challenger](../about/the-challenger.md): what the contract owns.
- [Challenger personas](../reference/challenger-personas.md): the personas that exist and what each hunts.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
