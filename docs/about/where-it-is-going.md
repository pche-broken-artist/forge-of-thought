---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: ba56e7498f10a0a6
inputs:
  - projects/forge/10-intent.md#POS.0700
  - projects/forge/10-intent.md#POS.0780
  - projects/forge/10-intent.md#POS.0800
  - projects/forge/10-intent.md#POS.1430
  - projects/forge/10-intent.md#POS.1440
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.2080
---

# Where the forge is going

The forge is developed in a direction that is named, toward no
destination and against no deadline. This page says what that
direction is, what stands today, what is intended and what is
deliberately not promised. It is for the reader who uses the forge,
the reader who extends it and the reader who weighs it.

## What it is

The forge is a general tool for forging thoughts. A thought is worked
through a [chain](the-document-chain.md) of documents until the
principal (the person whose thinking is being forged) is satisfied.
The outcome is an [artefact](../reference/glossary.md) (a document of
the chain) that the principal stands behind, and nothing further.

The forge has an owner, who decides what enters it. The owner names
the direction in which the forge is developed. Destinations and
deadlines are not named.

The direction is named along these lines:

- The chain is extended downward, as far as the owner needs a
  thought taken.
- A new kind of artefact is added by one command, and a new reviewer
  by another. A user of the forge is to be able to add one of either
  at a place of the user's own.
- A model of another family is reached for research today, and
  reviewers on the same link are intended.

One limit holds along all of them: the chain never spans two
principals.

## How it works

### The chain grows downward

The owner intends to keep extending the
[engine](projects-and-the-engine.md) downward. The engine is the part
of the forge that every user of it shares. Thoughts are forged as far
as the owner needs them taken. Each step downward is a layer (one
kind of artefact of the chain).

The layers stand as follows:

- The [BRD](../reference/glossary.md) exists.
- The user stories exist. They stand below the BRD and above the
  [solution design](../reference/glossary.md). They break their
  parent into behaviour seen from the outside: what the user or the
  business sees happen, and under which conditions it is accepted.
  Where a change is small and the principal says so, their parent is
  the intent instead of the BRD.
- The solution design exists.
- A layer for integration is intended.
- A strategy layer is possible, if it proves to make sense.

Which further layers are added, and in what order, is open: possibly
all of these, possibly none. Nothing further is approved for
construction. The mechanics of a layer (its commands, its agents and
the calibration of its [reviewers](../reference/glossary.md)) are
designed when that layer is taken up, not in advance. The mechanics
of the solution design were designed in this way.

### The chain stays with one principal

The layers below the [assignment](../reference/glossary.md) grow in
the same project, by the same principal's hand. They grow when the
principal chooses to take the thought further. A BRD is then the
principal's next layer, not a deliverable of someone else.

What a recipient does with an assignment is a forge run of the
recipient's own, in an instance of the recipient's own (an instance
is one installation of the forge). There the assignment becomes the
recipient's [brief](../reference/glossary.md). Today the recipient
does this by hand. An assignment is self-contained for exactly that.
A command of its own for the step is left for a later day.

The chain never spans two principals.

### A new kind of artefact, a new reviewer

Two commands add to the forge today:

```
/new-artefact <name>
/new-reviewer <kind> <name>
```

- The first adds a new kind of artefact. How a layer is added is told
  on [The document chain](the-document-chain.md).
- The second adds a new reviewer of one of three kinds: the
  [critic](../reference/glossary.md), the
  [challenger](../reference/glossary.md) or the
  [check](../reference/glossary.md). How it is used is told on
  [Add a reviewer](../extend/add-a-reviewer.md).

Each command leads to everything its addition needs and forgets none
of it. Neither decides anything:

- How a kind of artefact is composed is the principal's choice, as
  for any artefact.
- A reviewer is born by the principal's decision. It is born only
  where what it finds genuinely differs from what the others find.

For now both commands add to the engine, for every user of it. A user
of the forge is to be able to add an artefact as easily, kept at a
place of the user's own. The same waits for a user's own reviewer.
Where that place is has not been decided.

Neither command adds another type of thing. A whole chain, a
[genre](../reference/glossary.md) and a new kind of reviewer are
added by neither.

### Reviewers on another model family

Today a model of another family is reached for research. The
mechanics of that link are built for the research. The link as it
stands is told on [Another model family](another-model-family.md).
Reviewers on the link are intended and not built.

The intent is that a challenger persona and a critic lens may be sent
to a model of another family over the same link. The intended shape:

- What is sent is composed of the forge's own persona and
  [contract](../reference/glossary.md).
- The other model reads the project from disk, as a subagent does (a
  subagent is an isolated run of Claude that sees nothing of the
  conversation).
- The report is scanned for instance values (facts of one
  installation) and checked for its shape.
- The command that sent the reviewer then numbers the report and
  files it unchanged.
- The other model is named at the call.

### What is not promised

- No destination and no deadline is named.
- Sponsorship, funding, adoption and delivery outcomes are outside
  the scope of the forge and outside its sight.
- The forge may one day feed a delivery chain. Whether a delivery
  side would be grown layers of the forge or a separate framework is
  deliberately undecided.

Experience from use returns to the forge as input like any other,
through its owner.

### How it is developed

The forge is developed at its owner's discretion and pace, by the
owner's needs and by the feedback its use returns.

The forge is open to those who use it. What it wants of them most is
feedback and ideas. A finished change is welcome too, on the forge's
own rule:

- A change of how the forge behaves goes through the chain before it
  is built.
- A document that is a [render](../reference/glossary.md) is changed
  through its [recipe](../reference/glossary.md).
- Nobody sends a change without having tried it first.
- A pull request (a change offered through git for merging) says what
  it changes and why, item by item, and what was run.
- A pull request carries one matter and whatever that matter needs.

What enters the forge stays its owner's decision. How a change
reaches the forge is told on
[Make a change to the forge](../extend/how-a-change-is-made.md).

## Why

**A direction without a destination.** The forge is developed at its
owner's discretion and pace, by the owner's needs and by the feedback
its use returns. On those terms a direction may be named, and a
destination or a deadline is not.

**One command for a new kind of artefact.** The purpose is that the
chain grows without anyone having to know by heart what a kind of
artefact is made of. The reason is that a kind added by hand takes a
search for everything it touches. Two of the things a kind needs (a
prefix for its items and a challenger of its own) are easily
forgotten.

**One command for a new reviewer.** A reviewer added by hand rests on
knowing three things: the template of its file, the contract of its
kind and every place that names its neighbours. No project worked
with AI goes without review. Whoever builds on the engine is
therefore to make the reviewer needed with ease. One command serves
all three kinds. They are one mechanism and differ by the template
alone.

**Reviewers on another model family.** The purpose is that a
challenge can send in a lens with genuinely different priors.

**A self-contained assignment.** An assignment is self-contained so
that a recipient can make it a brief by hand.

**A described pull request.** Whoever merges it can then judge it
without reconstructing it from the changed lines.

The reason is not recorded for these:

- why the mechanics of a layer are designed only when the layer is
  taken up
- why the chain never spans two principals
- why the question of a delivery side is deliberately left undecided
- why feedback and ideas are wanted more than finished changes

## A worked example

A principal has taken a thought as far as an assignment. The thought
can go further in two ways, and the two never join into one chain.

```
the principal's instance          the recipient's instance

assignment  ---- by hand ---->    brief
BRD                               (a forge run of the
user stories                       recipient's own)
solution design
```

- The principal takes the thought further. The BRD is the next layer,
  in the same project and by the principal's hand. The user stories
  stand below the BRD, and the solution design below them.
- A recipient takes the assignment up in another instance. There the
  assignment becomes the recipient's brief. What follows is the
  recipient's own forge run.

Each chain stays with its principal.

## See also

- [The document chain](the-document-chain.md): how a layer is added.
- [Add a reviewer](../extend/add-a-reviewer.md): the command that
  adds a reviewer.
- [Another model family](another-model-family.md): the link to
  another model family as it stands.
- [Projects and the engine](projects-and-the-engine.md): the engine
  and the projects as they are today.
- [Make a change to the forge](../extend/how-a-change-is-made.md): how
  a change reaches the forge.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
