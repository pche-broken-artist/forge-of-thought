---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 07926e09b1aa3324
inputs:
  - .claude/skills/forge/states/sad.md
  - templates/sad.md
  - .claude/skills/recipe/genres/sad-impact.md
  - templates/recipe-sad-impact.md
  - .claude/agents/challenger-architecture-board.md
  - .claude/agents/check-sad.md
---

# Write a SAD

This page shows how you build a SAD with `/forge sad`, from the
inventory to the approval, and how you give the architects a view of
its impact. It is for the principal, the person whose thinking is
being forged, who has a change to describe against an architecture
that already exists. A SAD (the solution architecture document, kept
in `50-sad.md`) says what one solution is built from and what the
change does to the architecture as it stands; what it is and why it
is composed is on [The SAD](../about/the-sad.md).

## When to use it

Use it when a project needs to say what its solution is built from and
what the change does to the architecture as it stands. The supplier
builds from the SAD, the analysts confirm their work against it,
operations take the solution over from it, and an architect or a board
approves it.

Before you start, have these in place:

- The parent of the SAD is the lowest layer the project has above it:
  the intent alone, the assignment, the BRD or the user stories. If the
  project has a solution design, the SAD cites it and does not take it
  as its parent.
- The architecture as it stands is what you say of it and what the
  sources you point to hold. A source can be an export of the
  organisation's model, an earlier SAD, an inventory, or the answer of
  a connector that your instance has, read on your word and stored as
  a dated file. Register each with `/ingest`, as
  [Register a source](register-a-source.md) describes.
- The principles the architecture is held to come the same way, where
  a source holds them. Claude supplies none of this from its own
  knowledge.
- How the SAD is composed is your choice: found together with Claude
  by questions, or handed over with a few sentences of what you want.

## The command

```
/forge sad <slug>
```

The slug is optional where the project is already the one at work.

## What happens

With no SAD yet, the run goes in these steps.

1. You say what the architecture as it stands is, or you point to the
   sources that hold it.

   You should now see Claude reading those sources and your words.

2. Claude walks the Map of the definition (the list of areas a SAD
   finds) and returns the inventory first. Every element stands there
   by name, kind and proposed category, together with the elements of
   the layers above that the SAD cites. You give your word on it.

   You should now see a list of elements, each with a category of
   `new`, `used`, `changed` or `eliminated`, waiting for your word.

3. Only on the inventory agreed does Claude draft the whole SAD.

   You should now see a draft of `50-sad.md`.

4. The draft is walked element by element, one per message, each
   closing with the verdict line, as in
   [Walk through a list](walk-through-a-list.md). A category that
   Claude proposed and you have not judged says so at the element.

   You should now see one element per message and the verdict line
   under it.

5. What neither you nor the sources say is an open question with its
   owner, never an invented element. A decision the SAD needs and
   nobody has made is raised as a thread of the intent, which
   [Forge the intent](forge-the-intent.md) works. How an open question
   is written, and what its mark of blocking is for, is on
   [Open questions](../about/open-questions.md).

   You should now see open questions with an owner in the SAD, and the
   undecided architecture decisions raised as threads of the intent.

6. With every pass Claude shows a coverage map. It lists the elements
   that the layers above require and the inventory lacks, the elements
   that cite nothing above and say they are carried, and the
   interfaces whose ends are not in the inventory. The map is a tool
   of the pass and is not part of the SAD.

   You should now see the coverage map beside the draft.

7. The round ends with Claude naming what changed and what stays open.
   When the SAD is complete for now, Claude offers the approval. The
   approval is yours, as the version scheme has it. The approval by an
   architect or a board is your organisation's own act, and it is
   recorded in the decisions where you want it kept.

   You should now see the offer of the approval, or the list of what
   still blocks it.

### The other ways in

When a SAD exists, three more ways start a pass:

- A layer the SAD draws on was born or changed. The pass runs on what
  changed, and the SAD cites what that layer now holds instead of
  carrying it.
- The architects judged the impact. What they decided goes up into the
  layer above first, through [Forge the intent](forge-the-intent.md),
  and the SAD follows in the next pass.
- A wording fix is made directly.

## The view of the impact for the architects

The impact is a render, not a part of the SAD, and nothing of it is
kept in the SAD. Two commands make it.

```
/recipe sad-impact
```

Claude composes the recipe through a short interview, the genre
interview of [Compose a recipe](compose-a-recipe.md). It asks about:

- the input, which is `50-sad.md`
- the readers
- the grouping
- what an element shows
- whether the baseline and the target open the render
- the language

Then you write the render.

```
/render sad-impact
```

This writes `renders/sad-impact.md`, as
[Render an output](render-an-output.md) describes. It shows every
building block and every interface with its category and its effect.
An element without a category, and an interface whose provider or user
is missing, is marked where it stands and never left out.

You should now see `renders/sad-impact.md`.

## The reviewers offered

- `/challenge architecture-board sad`, once the SAD stands: the
  challenger reads it as the board that approves it would, and
  approves nothing itself. See
  [Challenge the thinking](challenge-the-thinking.md).
- `/critique essence`, against its parent, for drift from it.
- `/critique clarity`, before a handover.
- `/check sad`, after a pass: it verifies the mechanics of the
  elements, such as the ends of every interface and the IDs cited. See
  [Check conformance](check-conformance.md).

Claude runs none of them on its own judgement.

## What you have afterwards

- `50-sad.md`, with its history companion, holding the inventory, the
  citations of the layers above and the open questions.
- Optionally `renders/sad-impact.md`, for the architects.
- Where the approval was offered and you gave it, the SAD at an
  approved version.

## If something goes wrong

- A fact about the architecture as it stands that neither you nor a
  source gave is not filled in. It becomes an open question with its
  owner. Register a source with `/ingest`, or say it yourself, and
  run the pass again.
- Where a connector's answer and you disagree, Claude asks you and
  does not settle it.
- A decision the SAD needs that nobody has made is not made by Claude.
  It is raised as a thread of the intent.
- A marked element in the impact render, one without a category or an
  interface with a missing provider or user, points to the place in the
  SAD to repair. Repair it in the SAD and render again.

## A worked example

You type `/forge sad <slug>` and say that the order system runs on a
shared platform and talks to a billing system. Claude returns the
inventory for your word:

```
BB   Order system        application   proposed: changed
BB   Billing system      application   proposed: used
BB   Order store         data          proposed: new
INT  Order to billing    provider: Order system
                         users: Billing system
                         proposed: changed
```

You say "accept" to the first three and "modify" to the interface:
the billing system is the provider there, not the user. Claude
corrects the inventory and drafts the SAD. The walk then reaches one
element:

```
BB.0100 Order system. The application that takes and keeps orders.
Category: changed. Effect: reads orders from the new order store.
Held by: carried here.
Category proposed by Claude, not yet judged.

(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

After `/recipe sad-impact` and `/render sad-impact`, one line of
`renders/sad-impact.md` reads:

```
- BB.0100 Order system - information systems - changed: reads orders from the new order store
```

## See also

- [The SAD](../about/the-sad.md): what a SAD is, what it holds and why it is composed.
- [Register a source](register-a-source.md): registering the sources of the architecture as it stands.
- [Walk through a list](walk-through-a-list.md): the walk of the draft, one element per message.
- [Forge the intent](forge-the-intent.md): where a decision the SAD needs, or one the architects made, goes first.
- [Compose a recipe](compose-a-recipe.md): the genre interview every recipe runs through.
- [Render an output](render-an-output.md): the render that makes the view of the impact.
- [Challenge the thinking](challenge-the-thinking.md): running the `architecture-board` persona.
- [Check conformance](check-conformance.md): running the `sad` check.
- [Open questions](../about/open-questions.md): how an open question is written and what its mark of blocking is for.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
