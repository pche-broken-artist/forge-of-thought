---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: f373ac088c9aad2b
inputs:
  - .claude/skills/forge/states/solution-design.md
  - templates/solution-design.md
  - .claude/agents/challenger-architect.md
---

# Design the solution

This page shows how you iterate the solution design of a project with `/forge solution-design`. The solution design is the file `40-solution-design.md`, which says how the things wanted are realised, part by part, with the choices they rest on. It is for the principal (the person whose thinking is being forged), who works the design with Claude. What the design holds is explained in [The solution design](../about/the-solution-design.md). Terms of the forge are one line each in the [Glossary](../reference/glossary.md).

## When to use it

Use it when one of these is true:

- The project has no solution design yet. Whether one is worth writing is yours to say; nothing forces it.
- A layer above the design has moved. The pass then runs on what changed.
- The thing the design describes has changed below it. The design is brought current.
- A wording of the design needs a fix. It is made directly.

## The command

```
/forge solution-design my-project
```

The slug is optional.

## What happens

1. Claude reads its inputs: the lowest layer the project has above the design (the intent alone, the assignment, the BRD or the user stories), whatever stands above that, the decisions file, the ledger (the state of the project, made when read) and the project's threads. Where the thing already exists, it reads what realises it as it stands. Research and sources are read as you direct.

   You should now see Claude say what it has read and the state of the design.

2. You and Claude compose the design. You choose how: found together by questions, or handed over with a few sentences of what you want. Either way Claude proposes the parts and the choices, and you judge them. Claude names the few real choices. Where there was no real alternative it says so and invents none. Where a reason is not known it says that it is unknown.

   You should now see proposed parts, each with what it realises, what was chosen against what and at what cost, and where it is realised.

3. Claude makes the coverage map. Every pass makes one. It lists the in-scope items of the layer above that no part realises, and the parts that realise no item. The map is a tool of the pass and is not part of the design.

   You should now see the two lists, or that both are empty.

4. Where an open question remains, it is written down with three things: its owner, a mark of whether it blocks realisation, and what would close it, in one clause. How such a question is written and what the mark is for is explained in [Open questions](../about/open-questions.md).

   You should now see each open question with its owner, its mark and its closing condition.

5. Where the designing shows that something wanted cannot be realised, or only at a price not worth paying, Claude raises it as a thread of the project. What is wanted is then decided in the intent first, and the design follows.

   You should now see a thread proposed, and the design left unchanged on that point.

6. Claude ends by naming what changed and what stays open. It writes once, at the end of the round, on your confirmation. When every in-scope item of the layer above is realised, knowingly left unanswered, or open as a question, and no question that blocks realisation is open, Claude offers the approval. The offer is a recommendation, never a gate.

   You should now see the design written to `40-solution-design.md`, with its history recorded beside it.

7. Once the design stands, Claude offers an independent test of its choices. It runs only on your word. The command is:

   ```
   /challenge architect solution-design
   ```

   The persona `architect` reviews a solution design. How a challenge runs and is settled is described in [Challenge the thinking](challenge-the-thinking.md). The personas of today are listed in [Challenger personas](../reference/challenger-personas.md).

   You should now see the challenge filed as a dated report that you then work through.

## What you have afterwards

- `40-solution-design.md`, current as of this pass, with a history companion `40-solution-design.history.md`.
- Open questions that each carry an owner, a mark and a closing condition.
- Threads in the project for whatever could not be realised and goes back to the intent.
- After a challenge, a filed report of it.

## A worked example

You have a project `my-project` whose assignment has just been revised. You type:

```
/forge solution-design my-project
```

Claude reads the revised assignment and the existing design, and sees that the layer above moved. It reports that two items of the assignment have no part and that one part realises nothing wanted. You decide the first item needs a new part, and Claude proposes it with its choice, its cost and where it will be realised. You decide the second item is knowingly left unanswered. The part that realises nothing is dropped. One question stays open: it is owned by a colleague, marked as not blocking, and closes when a trial result is in. A third item cannot be realised at a price worth paying, so Claude proposes a thread back to the intent. You confirm, and Claude writes the design once. It then offers `/challenge architect solution-design`, and you decide whether to run it.

## See also

- [The solution design](../about/the-solution-design.md): what a solution design holds.
- [Open questions](../about/open-questions.md): how an open question is written and what its mark of blocking is for.
- [Challenge the thinking](challenge-the-thinking.md): the challenge of the design.
- [Challenger personas](../reference/challenger-personas.md): the personas of today, the architect among them.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
