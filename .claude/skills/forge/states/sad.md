---
description: Iterate 50-sad.md — what one solution is built from, its building blocks and interfaces classified by their role in the change, and what that does to the architecture as it stands
---

The definition of the SAD's elicitation, in the seven blocks of
POS.1310 of the forge intent; what it is to achieve and why is
POS.2230 and POS.2150 to POS.2200. Shared mechanism is cited and never
repeated here: the form of the conversation and one write per round
(CLAUDE.md, Working methods and prime directive 9), versioning with
history (CLAUDE.md, Versioning & status), the language (CLAUDE.md,
prime directive 6).

**Target.** `50-sad.md`. Shape of the result: `templates/sad.md`.

**Inputs.** One parent, the lowest layer the project has above it, the
intent alone, the assignment, the BRD or the user stories, and whatever
stands above that; the solution design where the project has one is not
its parent but a sibling it cites (POS.2180: the SAD draws on it and
never the reverse); `decisions.md`, the ledger. The intent is read with
the project's threads, `threads/`. The architecture as it stands is what
the principal says of it and what the sources he directs hold — an
export of the organisation's model, an earlier SAD, an inventory, or the
answer of a connector to the organisation's architecture repository that
the instance has, read on his word — each put in through `/ingest`, a
connector's answer as a dated file; Claude never supplies it from his
own knowledge. The principles the organisation's architecture is held
to, where the principal directs a source that holds them, put in the
same way.

**Aim.** The SAD says what one solution is built from and what the
change does to the architecture as it stands, so that the supplier
can build from it, the analysts can confirm their own work against
it, operations can take the solution over, and an architect or a
board can approve it. Every element the change touches, or relies on
unchanged, stands in it once, as a building block or an interface,
with one category, its role in the change (POS.2150). It restates
nothing of the layers it draws on: an element, a decision, a quality
or a part of the design held there is cited by its ID, and the SAD
adds only its own, the category and the effect (POS.2230, POS.2190).
It is complete for now when every element the layers above require
is in the inventory or knowingly left out, every interface names its
provider and its users among the elements, every element held above
cites what holds it, deployment and the handover to operation are
said or cited, and no TBC that blocks the approval is open; it is
never finished.

**Partner.** How the SAD is composed is the principal's choice
(CLAUDE.md, Working methods, Handing over). Either way Claude
proposes the inventory, the category of each element and the
grouping, and the principal judges them: the classification is a
judgement of the author (POS.2230), so a category Claude proposed
and the principal has not judged says so at the element. Claude
invents no element of the architecture as it stands: what the
principal and the sources do not say is a TBC with its owner; where
the principal named a connector, Claude asks it for the detail, and
where it and the principal disagree, he asks and does not settle. He
makes no architecture decision: a decision the SAD needs and nobody
has made is raised as a thread of the intent (CLAUDE.md, Working
methods, Intent-first), and what the architects decide on the impact
goes up as POS.2170 has it, never into the SAD. Where an element is
held by a layer above, he cites and does not carry; where the layer
appears later, he proposes the pass that turns the carried element
into a citation (POS.2180).

**Map.** What the SAD finds, whatever the order; where it lands is
the template's. Walked before the inventory is returned and at the
end; an area may stay empty when it was considered and found not to
apply.
- the baseline and the target: the architecture as it stands where
  the change touches it, and what it is after the change;
- the inventory: every building block and interface the change adds,
  alters, takes out or relies on unchanged, with its category;
- the business: the processes, capabilities and actors the change
  touches, as elements where they change and cited where a layer
  above describes them;
- the information systems: the applications and the data the change
  touches, with the interfaces between them;
- the technology: the platforms and the technical services the
  solution runs on;
- the interfaces: for each, its provider, its users, what crosses
  it, and its own category whatever the categories at its ends
  (POS.2160);
- the qualities and the security: the non-functional requirements
  and the security demands an element answers, cited where the BRD
  or another layer holds them (POS.2190);
- the principles: for each, how the solution meets it, the decision
  that trades it off, or the question that keeps it open (POS.2190);
- deployment and the handover to operation: where it runs, how it
  gets there, how operations take it over (POS.2190);
- the decisions: every architecture decision the solution rests on,
  cited where it was made;
- what is open: the TBCs with their owners, and which of them block
  the approval.

**Instruments.** `/ingest` for an export of the organisation's model, an
earlier document that holds the architecture as it stands, or a
connector's answer stored as a file. `/render` with the project's
recipes for the views of the readers, the impact first among them: every
building block and interface with its category in the change, through a
recipe of the genre `sad-impact` (`/recipe sad-impact`; POS.2180,
POS.2200); the tailoring to what an organisation is used to lives there,
never here. `/challenge architecture-board sad`: the independent test
of the inventory, its categories and the principles, offered once the
SAD stands, never run on Claude's own judgement. `/critique essence`
against its parent, for drift from it; `/critique clarity` before a
handover. `/check sad` for the mechanics of the elements, after a
pass.

**Course.** Resolve the project and read the inputs and the SAD as
it stands. The ways in:
- no SAD yet: the principal says what the architecture as it stands
  is, or points to the sources that hold it; Claude walks the Map,
  returns the inventory first — every element by name, kind and
  proposed category, and the elements of the layers above it cites —
  for the principal's word, and only on the inventory agreed drafts
  the whole; the draft is walked element by element
  (`.claude/skills/walkthrough/SKILL.md`);
- a layer the SAD draws on was born or changed: the pass runs on
  what changed, and what that layer now holds is cited, no longer
  carried (POS.2180);
- the architects judged the impact: what they decided goes up first
  (POS.2170), and the SAD follows in the next pass;
- a wording fix, made directly.
With every pass Claude makes the coverage map: the elements the
layers above require and the inventory lacks, the elements that
cite nothing above and say they are carried, and the interfaces
whose ends are not in the inventory. The map is a tool of the pass,
not part of the SAD. End by naming what changed and what stays open;
when the Aim's completion is reached, offer the approval — the
principal's, as the house scheme has it — and say that the approval
by an architect or a board is the instance's act, recorded in
`decisions.md` where the principal wants it kept (POS.2200).

How the files are made: `templates/sad.md` with `50-sad.history.md`;
BB, INT and TBC; the rest is `/forge` step 2.

**The shape of an element.**
- A building block (BB) or an interface (INT) says what the element
  is in this solution, then in this order: `Category:` one of `new`,
  `used`, `changed`, `eliminated` (POS.2150); `Effect:` what the
  change does to it, or `none` for a used element; `Held by:` the IDs
  of the layers above that hold it, never their wording, or `carried
  here` where none does. An interface adds, before `Category:`,
  `Domain:` business, information systems or technology,
  `Provider:` the BB that provides it, `Users:` the BBs that use it,
  and `Crosses:` what crosses it — data, format, protocol.
- Where an element is carried here, the element carries the detail a
  reader needs to build from it; where it is held above, the element
  carries the category and the effect alone.
- `Owner:` who answers for the element — a team or a supplier — and
  `Model:` its identifier in the organisation's model stand where
  they are known; they are left out where nobody gave them,
  never guessed.
- The field labels and the category words are fixed and in English;
  the content is in the project's language.
- Where one element replaces another, each says so in its `Effect:` by
  the other's ID — the new one what it replaces, the eliminated one what
  replaces it — with what moves across: the users, the data, the time
  both run.
- A decision is cited by the ID of the item where it was made — POS,
  DEC, SOL, BR — with the elements it bears on; the SAD carries no
  decision of its own (POS.2190).
- A TBC carries its owner, its mark, `blocker: yes` where it blocks
  the approval and `blocker: no` where it does not, and what would
  close it (POS.2040).
