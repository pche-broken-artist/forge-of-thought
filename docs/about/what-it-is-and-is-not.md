---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: af4cef67de56e968
inputs:
  - CLAUDE.md#What this workspace is
  - projects/forge/10-intent.md#Essence
  - projects/forge/10-intent.md#POS.0005
  - projects/forge/10-intent.md#POS.0010
  - projects/forge/10-intent.md#POS.0070
  - projects/forge/10-intent.md#POS.0780
  - projects/forge/10-intent.md#POS.0330
  - projects/forge/10-intent.md#POS.0600
  - projects/forge/10-intent.md#POS.0620
  - projects/forge/10-intent.md#REJ.0125
  - projects/forge/10-intent.md#REJ.0130
---

# What the forge is and is not

Forge of Thought is a workshop where a thought is tempered and shaped:
an engine in which any idea travels a chain of versioned documents
under isolated review until the person whose thought it is stands
behind the result. This page explains what the forge is, what it is
not, and why it is built that way. It is for anyone meeting the forge
for the first time: someone who will use it, someone who will extend
it, or someone weighing whether it fits.

## What it is

The forge is a general engine for forging thoughts. It is bound to no
one person and to no management relationship.

Two words name who takes part:

- **principal**: whoever's thinking is being forged. Anyone can be
  the principal.
- **recipients**: whoever receives an assignment (the document the
  chain hands on to others). Recipients may be teams, colleagues or
  the principal's own future self.

The subject matter is deliberately unconstrained. A process redesign,
a platform initiative or an organisational topic are all thoughts the
forge can take, and so is anything else.

Claude is the principal's cognitive extension, not a supplier. Claude
owns structure, order, process discipline and the hygiene of the
documents. The principal owns the content and every decision.

Claude's contribution to the content is to criticise, to challenge,
to inspire and to lay out options. The composition is the
principal's: he assembles what the forge offers into his own
positions and decisions. Nothing enters the content because Claude
proposed it. It enters only because the principal took it up. In
short, Claude is an amplifier of the principal's thinking, never its
substitute: it proposes and never decides. The two roles and the rule
between them are described on
[The principal and Claude](the-principal-and-claude.md).

Beside Claude stand isolated reviewers. These are AI reviewers that
run apart from the working conversation and are deliberately blind to
it, so that they press on the work from different angles.

The forge runs in Claude Code (an agent for the command line). Its
commands, skills, agents and hooks are the mechanisms of Claude Code,
and the forge is what those mechanisms are told to do.

The forge began as one person's tool. That origin is now an instance
fact (a fact of one installation), not a property of the system. Who
the principal of an installation is lives in a local file of that
installation, never in the engine.

## What it is not

- **Not a program.** Nothing is implemented in the forge. The engine
  specifies: what it produces are documents, and building what they
  describe happens elsewhere.
- **Not a delivery tool.** A run of the forge ends where its owner is
  satisfied. The outcome is an artefact the principal stands behind,
  and nothing further. An intent (the document of what the principal
  wants and why) may be immaterial and carry no delivery at all.
  Sponsorship, funding, adoption and the outcomes of delivery are
  outside the forge's scope and outside its sight.
- **Not a chat.** State lives in files, never only in the
  conversation. What is in a file survives the session (one working
  conversation with Claude). What lives only in the conversation does
  not.
- **Not tied to one domain.** The mechanics of the chain are
  domain-agnostic. The same machinery that forges an assignment for a
  platform would forge a tabletop role-playing campaign: an intent of
  the story, then materials made from it for the game master.

The door to delivery is left open, not closed. The forge may one day
feed a delivery chain, and what is learned from use comes back the
ordinary way: through the principal, as input to the intent like any
other. Whether a delivery side would be further layers of the forge or
a separate framework is deliberately left undecided. The direction the
forge is developed in is described on
[Where the forge is going](where-it-is-going.md).

## How it works

A thought starts as an idea put together and travels a chain of
versioned documents. The trunk of the chain is the intent. The
ambition is the full chain: from a raw idea to a deck ready for
realisation, growing layer by layer through an assignment, a BRD,
user stories and a solution design, up to a specification ready for
implementation.

The chain ends where the project needs it to. Below the intent a
project takes the layers it needs, and many projects end at the
intent. The chain grows by adding the definition of a new layer,
without reworking anything that already exists. The course of one
thought through these documents is described on
[How a thought travels through the forge](how-a-thought-travels.md).

## Why

**Why a general engine.** An earlier framing made the forge's
identity that of its first installation. That framing was dropped,
because it describes the first installation, not the engine.

**Why the name.** Thoughts are the raw material, of whatever kind, and
nothing is presumed about them. Forged artefacts are the product, an
assignment among them. The name was chosen with the full chain in
mind. In daily speech the short form "Forge" is expected. Other names
were considered and set aside:

- "Cascade": it literally names the waterfall.
- "Foundry": rejected for collisions with existing product names.
- "Continuum", "Strata" and "Idea Forge": considered; Forge of Thought
  was chosen over them. The reason for preferring it to these is not
  recorded beyond the meaning given above.

**Why "thought" and not "assignment".** An assignment is one place a
chain may end, not its goal. The name says thought because every
design decision is made with the growth of the chain in mind. For the
same reason the forge is presented as a place where thoughts are
forged: its subtitle is "*A workshop where thought is tempered and
shaped.*", and no description of it names the assignment as the goal.

**Why the chain ends where the project needs it to.** The outcome of a
run is an artefact the principal stands behind, and what the principal
needs differs from thought to thought. A layer a project does not take
is therefore not missing. Because the chain is built to grow, files
and IDs are numbered with gaps, so that a layer can be added without
renaming or renumbering what exists.

## A worked example

A principal wants to rethink how a small team runs its weekly
planning. The project is opened under a placeholder slug,
`example-planning`.

1. The idea is put together and worked into an intent: what should
   change in the planning, why, and what must stay as it is. Claude
   asks questions, lays out options and points at gaps. The principal
   decides every position.
2. Isolated reviewers read the intent apart from the conversation and
   raise what they find. The principal settles each point.
3. The principal reads the intent and stands behind it. The team can
   now plan by it, and he needs nothing more from the forge.

The run ends here, at the intent. No assignment, BRD or solution
design is made, and none is missing. Had the principal wanted to hand
the change to another team, the same project could later grow an
assignment below the intent, without reworking the intent itself.

Every term used here is given in one line in the
[Glossary](../reference/glossary.md).

## See also

- [How a thought travels through the forge](how-a-thought-travels.md):
  the course of one thought through the forge.
- [The principal and Claude](the-principal-and-claude.md): the two
  roles and the rule between them.
- [Where the forge is going](where-it-is-going.md): the direction the
  forge is developed in.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
