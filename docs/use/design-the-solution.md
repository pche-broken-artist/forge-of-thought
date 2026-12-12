---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: fa9a3ece05acb747
inputs:
  - .claude/skills/forge/states/solution-design.md
  - templates/solution-design.md
  - .claude/agents/challenger-architect.md
  - .claude/skills/forge/states/sad.md#Inputs
---

# Design the solution

This page is for the principal, the person whose thinking is forged, who wants to iterate the solution design of a project with `/forge solution-design`. The solution design is the file `40-solution-design.md`: it says how the things wanted are realised, part by part, with the choices those parts rest on. What the file holds is described in [The solution design](../about/the-solution-design.md).

## When to use it

Run the command when one of these holds:

- The project has no design yet. Whether one is worth writing is yours to say; Claude does not insist.
- A layer above the design has moved, and the design must follow.
- The thing the design describes has changed below it, and the design must be brought current.
- A wording needs fixing. Claude makes such a fix directly.

## The command

```
/forge solution-design <slug>
```

The slug names the project. Where the slug is left out, Claude resolves the project as it does for any other `/forge` command.

## What happens

1. Claude reads what lies above the design. That is the lowest layer the project has: the intent alone, the assignment, the BRD or the user stories, and whatever stands above that. It reads the project's decisions and threads (the open conversations of the intent) with it. Where the thing already exists, it reads what realises it as it stands. It also reads the design as it stands.

   You should now see Claude say which layer it takes as the one above, and which of the four ways in applies.

2. Claude works the design with you. You may compose it together with Claude, or hand it over with a few sentences of what you want. Either way Claude proposes the parts and the choices, and you judge them. Where there was no real alternative, Claude says so and invents none. Where a reason is not known, it says that it is unknown.

   You should now see proposed parts, each with what it answers for and what it was chosen against.

3. Claude makes the coverage map. It lists the in-scope items of the layer above that no part realises, and the parts that realise no item. The map is a tool of the pass and is not part of the design.

   You should now see the two lists, or the statement that both are empty.

4. Every open question gets an owner and a mark: whether it blocks realisation or not. It also names what would close it. The way an open question is written is described in [Open questions](../about/open-questions.md).

   You should now see each open question with its owner, its mark and one clause on what would close it.

5. What cannot be realised, or only at a price not worth paying, goes back to the intent as a thread. What is wanted is decided in the intent first, never in the design.

   You should now see a thread proposed for each such matter.

6. Claude ends by naming what changed and what stays open. When every in-scope item of the layer above is realised by a part, knowingly left unanswered or open, and no open question that blocks realisation remains, it offers the approval. That offer is a recommendation, never a gate. The design is never finished: it is kept current.

   You should now see a closing summary and, once the design is complete for now, the offer of approval.

Nothing is written until you confirm. The whole round is written once, at its end, with its history.

## What you have afterwards

- `40-solution-design.md`, made from the template, with the parts, how they work together and what is open.
- Its history file, `40-solution-design.history.md`, recording what changed.
- Threads in the intent for what could not be realised, where there were such.

## After the design stands

Once the design stands, Claude offers an independent test of its choices: `/challenge <persona> solution-design`. The persona `architect` exists for it and reviews a solution design. Claude never runs the challenge on its own judgement. How a challenge runs and is settled is described in [Challenge the thinking](challenge-the-thinking.md). The personas of today are listed in [Challenger personas](../reference/challenger-personas.md).

A SAD (solution architecture document), where the project has one, cites the design and is worked on its own command. See [Write a SAD](write-a-sad.md).

## A worked example

You have a project `<slug>` with an intent and an assignment, and no design yet.

```
/forge solution-design <slug>
```

Claude reads the assignment, the decisions and the threads. It proposes three parts and one choice that has a real alternative. The coverage map shows one in-scope item of the assignment with no part. Claude proposes either a part for it or leaving it knowingly unanswered. You accept the first, and modify the second. One question stays open, owned by a named team and marked as not blocking realisation. A second turns out to be unrealisable at a sensible price, and Claude proposes it as a thread of the intent. At the round's end Claude asks whether to write, and on your word writes the design and its history. It then offers `/challenge architect solution-design`.

## See also

- [The solution design](../about/the-solution-design.md): what a solution design holds.
- [Write a SAD](write-a-sad.md): the SAD, worked with `/forge sad`, which cites the design.
- [Open questions](../about/open-questions.md): how an open question is written and what its mark of blocking is for.
- [Challenge the thinking](challenge-the-thinking.md): the challenge of the design.
- [Challenger personas](../reference/challenger-personas.md): the personas of today, the architect among them.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
