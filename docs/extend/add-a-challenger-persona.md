---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: bb122309aa87fc45
inputs:
  - templates/challenger-definition.md
  - .claude/skills/challenger-contract/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a challenger persona

A challenger persona is one isolated reviewer that challenges the substance of the principal's thinking from a vantage point of its own. This page is for the extender who adds a new one, and it says what the persona's agent file consists of. (The principal is whoever's thinking is being forged. A subagent is a reviewer that Claude starts in its own context, which sees nothing of the conversation.)

## Before you start

A persona is added only by the principal's decision, and only where what it finds genuinely differs from what the existing personas find. The existing ones and what each hunts are listed in [Challenger personas](../reference/challenger-personas.md).

The command `/new-reviewer challenger <persona>` adds the persona. Its course, and everything that stands around the agent file, is in [Add a reviewer](add-a-reviewer.md). This page gives only what belongs to the persona itself.

The addition is recorded and released as any change of the forge: see [Make a change to the forge](how-a-change-is-made.md).

## The files

A persona is one file:

- `.claude/agents/challenger-<persona>.md`, made from the skeleton `templates/challenger-definition.md`.

The shared behaviour of every persona is owned by the contract skill `challenger-contract`, which the file names in its front-matter. What the contract owns is described in [The challenger](../about/the-challenger.md). The persona file never restates it: it holds the front-matter and the Lens section, and nothing else.

The front-matter has these fields:

- `name`: `challenger-<persona>`. The persona's name is the suffix.
- `description`: `Challenger persona "<persona>"`, then who this is in one line, then that it challenges the substance of the principal's thinking and is not a document auditor.
- `tools`: `Read, Glob, Grep, WebSearch, WebFetch`. The web tools are there because a challenger grounds a claim outside the documents.
- `model`: `inherit`, so that the persona runs on the model of the session.
- `skills`: the list holding `challenger-contract`.

If the description contains a colon followed by a space, put the whole description in single quotes and double any apostrophe inside it. Otherwise the agent does not register.

The Lens section has two parts:

1. Who the persona is. This is a role of its own, such as a CTO or a strategist, never a mirror of the principal. It states the register and the vantage point from which the persona reviews the thinking as an equal, with no stake in the principal being right.
2. What to go after. This is the blind spots the lens exists to find, as a list of concrete angles.

## Steps

1. Get the principal's decision that the persona is wanted, and what its blind spots are.
2. Run `/new-reviewer challenger <persona>`, and follow [Add a reviewer](add-a-reviewer.md).
3. Fill the front-matter as above.
4. Write the Lens section in its two parts. Keep the angles to what differs from the other personas, and leave the shared rules to the contract.
5. Delete the skeleton's comment from the persona file.

You do not register the persona anywhere else. The roster is the scan of the files `.claude/agents/challenger-*.md`, so a bare `/challenge` lists the new persona as soon as its file exists.

## Prove it

Check the engine against itself. The check verifies, among other things, that every skill an agent names in its front-matter exists, because Claude Code skips a missing one silently:

```
/check engine
```

Then run the persona on a target of a project, to see that it registers and answers in its own register:

```
/challenge <persona> <artefact> <project-slug>
```

You should now see the persona named in the roster of a bare `/challenge`, and a report from it with challenges ordered by severity.

## Record and release

Record and release the change as any other, as [Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

The principal decides that the forge needs a persona that reads a thought as a sceptical operator would. You run:

```
/new-reviewer challenger <persona>
```

You then open `.claude/agents/challenger-<persona>.md` and make its front-matter read:

```
---
name: challenger-<persona>
description: Challenger persona "<persona>" - a sceptical operator who asks what happens when the plan meets daily use. Challenges the substance of the principal's thinking. Not a document auditor.
tools: Read, Glob, Grep, WebSearch, WebFetch
model: inherit
skills:
  - challenger-contract
---
```

Under `## Lens` you write who the persona is, in a sentence or two of register and vantage point, and below it the list of angles it hunts. Then you run `/check engine`, and `/challenge <persona>` on a target.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and everything that stands around the file.
- [The challenger](../about/the-challenger.md): what the contract owns.
- [Challenger personas](../reference/challenger-personas.md): the personas that exist and what each hunts.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
