---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 1893c1b21900e394
inputs:
  - .claude/skills/challenge/SKILL.md
  - .claude/skills/challenger-contract/SKILL.md#Output
---

# Challenge the thinking

This page shows how you have a persona attack the substance of your
thinking with `/challenge`, and it is for the principal, the person
whose thinking is being forged. A persona is one isolated reviewer
that looks for the blind spots it exists to find. The words of the
forge are explained in the [Glossary](../reference/glossary.md).

## When to use it

Run it before the next layer is first derived from the thing you
challenge. For the intent, that means before the first layer below
it. A challenge that is accepted at that point is still cheap to
absorb.

Run it again after any major shift of direction. Running it on a
nearly final artefact is late, but it is not useless.

The challenge reads the substance of the thinking and never the
quality of a document. The wording, the structure and the
completeness of a file are not its business.

## The command

```
/challenge architect intent my-project
```

The three arguments are all optional.

- `persona`: the persona to run. Without it, the command only lists
  the personas.
- `artefact|path`: the target. Name an artefact as `/forge` names it,
  or give any file of the project by its path. Without a target, the
  whole chain is challenged.
- `slug`: the project. Claude infers it from the context and asks
  if it is ambiguous.

Typed bare, `/challenge` lists the available personas and recommends
which one fits the subject of your project. The recommendation is
never a gate: you may run any persona. The personas of today are on
[Challenger personas](../reference/challenger-personas.md).

## What happens

1. Claude makes the project's ledger first. The ledger is the file
   that holds the state of the project, made from its documents at the
   time it is read, so that the persona reads a current file.
   You should now see the ledger remade before any persona starts.
2. One isolated agent, a subagent that sees nothing of your
   conversation, attacks the substance of the target. It is given
   only the project and the target. It writes no file. It returns a
   report with three to seven challenges ordered by severity, what is
   strong in the thinking, and the questions it cannot answer from the
   documents.
   You should now see the report come back to Claude.
3. Claude gives each challenge its own number and files the report in
   the `challenges/` folder of the project, under a dated name that a
   script completes.
   You should now see a new file there.
4. Claude presents the report to you. It gives the overall read first,
   then each challenge compressed to two or three sentences. If Claude
   disagrees with a challenge, it says so plainly and separately,
   marked as its own view. It does not defend earlier drafting
   choices.
   You should now see the overall read and the compressed challenges.
5. Where the answers to the persona's open questions exist in your
   conversation but not in the documents, Claude answers them and
   flags them to you. They usually mean that something true is missing
   from the intent.
6. Claude ends by offering a walkthrough of the challenges. A
   walkthrough settles a list one item per message, each closed with
   a verdict line; how it runs is on
   [Walk through a list](walk-through-a-list.md).
   You should now see the offer of a walkthrough.

## What the verdicts do

`accept` means the challenge is mended through `/forge`, in the
artefact it concerns, and the challenge is marked accepted. The other
verdicts are those of the walkthrough. If you decline the walkthrough,
the challenges wait.

A rejected challenge is a normal and healthy outcome. So is a
challenge that survives three rounds unresolved: park it and move on.
A persona may be wrong, and why is explained on
[The challenger](../about/the-challenger.md).

## What you have afterwards

- A dated report in `challenges/`, immutable, with each challenge
  numbered.
- Each challenge settled by your verdict, or waiting for it.
- For each accepted challenge, a change made through `/forge` in the
  artefact it concerns.

## A worked example

You have written the intent of a project with the slug `my-project`
and have derived nothing below it yet. You type:

```
/challenge architect intent my-project
```

Claude remakes the ledger and runs the persona on the intent. The
report comes back with, say, four challenges: one major, three minor.
Claude files it and shows you the overall read, then the four
challenges in two or three sentences each. It adds, marked as its own,
that it disagrees with the third, and why. Then it offers a
walkthrough.

You accept the first challenge, so Claude takes you through `/forge`
to mend the intent where the challenge points. You reject the third,
because the persona misread a decision you made on purpose, and you
park the fourth. That is a healthy run.

## See also

- [Challenger personas](../reference/challenger-personas.md): the personas of today.
- [Walk through a list](walk-through-a-list.md): settling the challenges one by one.
- [The challenger](../about/the-challenger.md): what the challenger judges and why it may be wrong.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
