---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: ee5a8013d74a6380
inputs:
  - projects/forge/10-intent.md#POS.0700
  - projects/forge/10-intent.md#POS.0780
  - projects/forge/10-intent.md#POS.0800
  - projects/forge/10-intent.md#POS.1430
  - projects/forge/10-intent.md#POS.1440
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.2230
  - projects/forge/10-intent.md#POS.2080
---

# Where the forge is going

The forge has a direction of growth but no destination. This page
explains which way it is developed and what it deliberately does not
promise. It is for anyone who uses the forge, extends it or weighs
whether to adopt it. Terms of the forge used here are explained in
one line each in the [Glossary](../reference/glossary.md).

## What it is

The forge is a general tool for forging thoughts. A run ends where
the principal is satisfied. The principal is the person whose
thinking is forged, and the final authority on its content. The
outcome of a run is an artefact the principal stands behind, and
nothing further. An artefact is one document of the chain: the
series of versioned documents a thought travels, from the intent
downward.

The direction of the forge can be named. Its destinations and its
deadlines are not named. The forge is developed at its owner's
discretion and pace, by his needs and by the feedback that comes
back from its use.

## How it works

### The chain grows downward

The chain is extended downward, layer by layer, as far as the
principal needs a thought taken. These layers exist below the
intent:

- the BRD (the business requirements document);
- the user stories (behaviour seen from the outside, below the BRD
  and above the solution design);
- the solution design;
- the SAD (what one solution is built from, its building blocks and
  interfaces, and what that does to the architecture as it stands).

Further growth is open:

- integration is intended;
- a strategy layer is possible, if it proves to make sense.

Which further layers are added, and in what order, is open. It may
be all of them, or none yet. Nothing further is approved for
construction. The mechanics of a layer (its commands, its agents,
the calibration of its reviewers) are designed when that layer is
actually taken up, not in advance. How a layer is added to the chain
is told in [The document chain](the-document-chain.md).

### The chain never spans two principals

The layers below the assignment grow in the same project, by the
same principal's hand, when he chooses to take his own thought
further. A BRD is his next layer, not someone else's deliverable.

A recipient who receives an assignment works it in his own instance
(his own installation of the forge). There the assignment becomes
his brief, the start of his own chain. Today he does that by hand,
and an assignment is self-contained for exactly that purpose. A
command of its own for this step comes only when that day comes.

### New kinds of artefact and new reviewers

Two commands extend the forge itself:

- `/new-artefact <name>` adds a new kind of artefact;
- `/new-reviewer <kind> <name>` adds a new reviewer, where the kind
  is the critic, the challenger or the check.

A reviewer is an isolated subagent that reads documents and reports
what it finds. A subagent is a separate run of Claude that sees
nothing of the conversation and reads its inputs from disk. The
critic reads the quality of the documents through its lenses, and
the challenger tries the substance of the thinking through its
personas. How a reviewer is added is told in
[Add a reviewer](../extend/add-a-reviewer.md).

Each command leads to everything a new member needs and forgets none
of it. Neither command decides anything. A new kind of artefact is
composed by the principal's choice, and each of its parts is born on
his word. A reviewer is born by the principal's decision, and only
where what it finds genuinely differs from what other reviewers
find. The first real artefact of a new kind, and the first run of a
new reviewer, happen on real work through the ordinary commands.

Both commands add to the engine today, for every user of it. A user
is to be able to add an artefact or a reviewer of his own as easily,
kept at his own place. Where that place is remains open. How the
engine and the projects are arranged today is told in
[Projects and the engine](projects-and-the-engine.md).

### Reviewers on another model family

A model of another family is reached today for research. Reviewers
on that link are intended and not built:

- a challenger persona sent to another engine;
- a critic lens sent to another engine.

The plan is that the forge's own persona and contract are composed
and sent. The other engine reads the project from disk as a subagent
does. Its report is scanned for instance values and checked for its
shape. Only then does the command number and file it unchanged. The
link as it stands is described in
[Another model family](another-model-family.md).

### What lies outside its sight

Sponsorship, funding, adoption and delivery outcomes are outside the
scope of the forge and outside its sight. An intent may be
immaterial and carry no delivery at all. The mechanics of the chain
do not depend on the domain: the same machinery that forges a
platform assignment would forge the story of a role-playing campaign
and render materials for its game master.

The door stays open. The forge may one day feed a delivery chain.
Whether a delivery side would be grown as layers of the forge or as
a separate framework is deliberately undecided. Experience from use
flows back through the ordinary door: the principal brings it into
the intent as input like any other.

### What is wanted from those who use it

The forge is open to those who use it. What it wants from them most
is feedback and ideas. A finished change is welcome too, on the
forge's own rule:

- a change of how the forge behaves goes through the chain before
  it is built;
- a document that is a render changes through its recipe;
- nobody sends a change he has not tried himself.

What enters the forge stays the principal's decision. How a change
reaches the forge is told in
[Make a change to the forge](../extend/how-a-change-is-made.md).

## Why

The mechanics of a layer are designed only when the layer is taken
up. The reason is not recorded.

A new kind of artefact has a command of its own because a kind added
by hand took a search for everything it touches. Two of the things a
kind needs, a prefix for its items and a challenger, are easily
forgotten.

A new reviewer has a command of its own because a reviewer added by
hand rested on knowing its skeleton, its contract and every place
that names its neighbours. No project worked with AI goes without
review, so whoever builds on the engine is to make the reviewer he
needs with ease. One command serves the critic, the challenger and
the check because they are one mechanism and differ by the skeleton
alone.

Reviewers on another model family are wanted so that `/challenge`
can send in a lens with genuinely different priors.

The chain never spans two principals. The reason is not recorded
beyond the rule that what a recipient does with an assignment is his
own forge run.

Destinations and deadlines are not named. The reason is not
recorded beyond the rule that the forge is developed at its owner's
discretion and pace.

## See also

- [The document chain](the-document-chain.md): how a layer is added.
- [Add a reviewer](../extend/add-a-reviewer.md): the command that
  adds a reviewer.
- [Another model family](another-model-family.md): the link to
  another model family as it stands.
- [Projects and the engine](projects-and-the-engine.md): the engine
  and the projects as they are today.
- [Make a change to the forge](../extend/how-a-change-is-made.md):
  how a change reaches the forge.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
