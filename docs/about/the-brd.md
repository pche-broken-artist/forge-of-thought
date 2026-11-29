---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: acdd5c8223fb7001
inputs:
  - .claude/skills/forge/states/brd.md
  - templates/brd.md
  - projects/forge/10-intent.md#POS.1800
  - projects/forge/10-intent.md#POS.1810
  - projects/forge/10-intent.md#POS.1820
  - projects/forge/10-intent.md#POS.1830
  - projects/forge/10-intent.md#POS.1840
  - projects/forge/10-intent.md#POS.1850
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#REJ.0390
  - projects/forge/10-intent.md#REJ.0400
  - projects/forge/10-intent.md#REJ.0410
  - projects/forge/10-intent.md#REJ.0420
  - projects/forge/10-intent.md#REJ.0430
---

# The BRD

The BRD is the document of a project that holds its business
requirements, in a form the stakeholders can review and the delivery
teams can estimate. This page explains what it holds, how it starts and
why the forge names what it cannot know instead of writing it. It is for
whoever writes or reads a BRD, for whoever extends the forge and for
whoever evaluates it.

## What it is

The BRD is the file `30-brd.md`. It is one of the artefacts (the
versioned documents a project is made of). It stands below
[The assignment](the-assignment.md) and above the solution design. The
user stories, where a project has them, stand between the BRD and the
solution design and may take the BRD as their parent:
[The user stories](the-user-stories.md).

The BRD breaks its parent (the document it is made from) into three
things:

- rules: the stakeholders of each area review them on their own;
- behaviour: what must be agreed as a sequence;
- qualities: each with a value that comes from the stakeholders.

From these the delivery can estimate and the solution design can start.

The BRD admits the solution only at the level the stakeholders need to
agree what is asked. The how belongs to the solution design. Where to
stop is a judgement. The time to stop has come when the teams can
estimate, and when more detail would not interest the stakeholders or
would be superseded by design.

It is built on the public standards of the field: ISO/IEC/IEEE 29148,
BABOK and IREB. Where the instance (one installation of the forge) has a
standard of its own organisation, the BRD is built on that too.

## Who writes and reads it

An analyst writes it, with Claude as partner. The analyst works as the
principal (the person whose thinking is forged) of a project of his own,
since such a project has one principal.

Claude does the recast of the parent. It brings:

- the whole text drawn from the parent, with the provenance map (the
  table that says where each item of the parent went);
- the groupings, proposed so that every stakeholder finds theirs and
  nothing is there twice;
- the use cases, drawn from the parent's view of the process;
- the touched areas of the enterprise, raised one by one;
- the wording.

The principal decides:

- the scope of the document;
- the groupings;
- which areas apply;
- the owner of every open question;
- every value.

Claude invents no requirement the parent does not carry. What it finds
missing in the parent it raises as a question. A change of substance
goes to the intent first.

The stakeholders and the delivery teams read the BRD. The writer of the
solution design starts from it.

## Made from

A BRD has one parent, named by the principal when he asks for it. There
are two parents, and a third way in that is not one:

| What it is made from | What it gives |
|---|---|
| The assignment, read with the intent and the threads (matters set aside to be taken up later) for the reasons the assignment does not carry | `30-brd.md`; each item cites a requirement of the assignment |
| The intent with the threads, where the project has no assignment | `30-brd.md`; each item cites a position of the intent; no assignment is invented for it |
| A file put in, such as a transcript, an offer or a document of someone else | a work product in `work/` only, never `30-brd.md`; each item cites its place in the file |

From a parent, too, the result may land in `work/` instead of the chain
(the line of artefacts). The principal says so when he asks for a quick
look. Both cases are told in [The work product](the-work-product.md).
Where a BRD from a file is wanted in the chain, an intent is made from
the same file first. The BRD then takes that intent as its parent.

Around the parent these are read:

- the decisions of the project;
- the ledger (the generated overview of the project's state);
- the deliverables of the assignment: the list of what the BRD is asked
  to bring back;
- the resource indexes of the project and of its libraries: they are
  always read, so that a standard, a regulation or a report the forge
  already holds is cited and never called unknown;
- the roster of the instance: the areas of the enterprise a BRD must
  consider, and which of them are mandatory;
- other sources and research: as the principal directs.

The roster is a document of a library (a project of shared material
without a chain), cited by its path:
[Projects and the engine](projects-and-the-engine.md). A project with no
enterprise around it has no roster. It writes `Roster: none` and walks
its areas against nothing.

## What it holds

The items of a BRD carry eight prefixes. Four are its own:

| Prefix | Meaning |
|---|---|
| BR | a business requirement |
| UC | a use case at user-goal level |
| DEP | a dependency on what the BRD relies on outside itself |
| NFR | a non-functional requirement: a quality by category, its value the stakeholders' |

Four are reused:

| Prefix | Meaning |
|---|---|
| OOS | out of scope |
| ASM | an assumption |
| TBC | an open question |
| SCR | a success criterion |

Beside the purpose, the objective and the items, the document holds:

- the stakeholders: as roles with their involvement, never as names;
- the scope: what is done and what is not, and the systems impacted;
- the scope of the document: what it does not cover that a reader would
  expect, and where that is covered;
- the touched areas of the enterprise: each area of the roster, with the
  items that carry it or the reason it does not apply;
- the transition: the data to migrate, the people to train and the
  cut-over, where the change replaces something;
- the phasing: what each phase brings, in what order and with what
  dependencies;
- the list of what must be supplied from outside;
- the terms: every capitalised term, and for each thing the business
  talks about its states and the system it is taken from;
- the traceability appendix: each item of the parent with the items that
  carry it.

The phasing is always stated, even as "all in the first version". A
phase is a release of the thing, never a version of the document.

Every BR and every UC cites its parent. An NFR cites the item it follows
from. Where there is none, it cites its category. The qualities are
asked of every BRD, whether the parent named them or not.

An open question is defined once, in the section Open questions. It
carries its owner and a mark that says whether it blocks estimation. An
item whose rule is not known cites the question in brackets. How such a
question is written is told in [Open questions](open-questions.md).

The wording follows the Requirement style of the assignment, made
stricter:

- every BR and NFR can be shown met or not;
- an item holds one idea, and a short list inside it is allowed where it
  is one rule;
- a note after an item carries no requirement;
- an item may name the role that owns it;
- no value stands that no stakeholder gave;
- a BR or an NFR says `shall`;
- the steps of a use case are in the active voice, as a scenario and not
  as a rule.

In a BRD made from a file a rule cites only what the principal's side
said. What a vendor or another party said is cited by a DEP or by a
note. The whole rule set is in
[Requirement style and Story style](../reference/requirement-style.md).

A generic example, a rule with its parent and a quality whose value
nobody has given yet:

```
- **BR.0010** The Service shall confirm each order to the
  Customer. (REQ.0010)
- **NFR.0010** The Service shall meet the availability the
  stakeholders set (TBC.0010). (category: reliability)

Open questions
- **TBC.0010** (owner: the service owner; blocker: yes) What
  availability does the Service need?
```

The rule points at the requirement it came from. The quality follows
from no item of the parent, so it names its category. Its value is not
guessed: the question stands with an owner and a mark.

## Complete when

The BRD is complete when three things hold:

- Nothing of the parent is left out in silence. What is delegated,
  phased later or open with an owner is not silent.
- Every matter that must come from outside the forge is named with its
  owner.
- No open question that blocks estimation remains.

A mandatory area of the roster is never silent. Where it does not apply,
the reason stands in its place.

The principal approves the BRD as an integer version. The stakeholders'
sign-off is an act of the organisation, outside the forge. A decision of
the project records it where the principal wants it kept. This is not a
rule.

## How it is found

There are two ways to a first BRD in the chain:

- Found together: questions come first on the stakeholders, the scope of
  the document and the phasing, which the parent does not answer. Then
  Claude recasts the parent with the provenance map. The principal and
  Claude work through the result group by group, the touched areas one
  at a time.
- Drafted automatically, on the principal's word: Claude builds the
  provenance map first, writes the items from it and asks nothing. Where
  the parent does not answer, it leaves an open question or an
  assumption. Where it gives a step of a use case or a guarantee that no
  place of the parent holds, it marks it as its own reading.

The automatic draft comes back with the provenance map, the list of what
was assumed and the list of what must be supplied from outside. Nothing
is derived from it before the principal has judged it.

Much of a BRD is in neither the intent nor the assignment. The analyst
brings it from outside:

- the documentation of the supplier and of the systems touched;
- the standards and the regulation that apply;
- what the operations know.

Claude writes none of this from imagination. It writes no value of a
quality the stakeholders have not given. It writes no behaviour of a
system it has not read. It writes no rule of a standard it has not been
shown. In their place stands a DEP or a TBC with an owner.

The owner is a role wherever one fits. Otherwise it is written
`unassigned`. An assumption never settles an open question: what a TBC
asks, no ASM answers.

The work ends with the list of what must be supplied from outside, as
the analyst's task. It is divided into what the forge already holds, by
path, and what must be fetched.

Reviewers (isolated subagents, that is, separate runs of Claude that see
nothing of the conversation) read it as they do any artefact:

- the critic lenses `clarity` and `essence`: `clarity` reads the BRD
  with its Requirement style, `essence` compares it with its parent;
- the persona `business-analyst`: it hunts what only someone who knows
  the business and its world would see, such as a standard that applies
  and is not there ([Challenger personas](../reference/challenger-personas.md));
- the check `brd`: it verifies the mechanics, such as traceability both
  ways and the sections that may not be silent
  ([Checks](../reference/checks.md)).

## Why

**Why name what is not known.** A draft that does not read what the
forge holds calls it unknown. The answers a source happens to contain
leak into rules and use cases. The resource indexes are therefore always
read, and what is missing stands as a DEP or a TBC with its owner. The
forge does not do the work of finding it out. It reminds.

**Why an automatic draft, and why the provenance map first.** The
principal works by pulling a BRD fast out of a document to see what it
shows. Items written before the provenance map lose what the parent
asks.

**Why no BRD of the chain from someone else's file.** The chain starts
from the intent. What someone said does not become the principal's
position by being run through a command. The same rule holds for every
source: [Sources and research](sources-and-research.md).

**Why these prefixes and no others.** The standards agree on the shape
of a requirement and know no prefix. Three additions were rejected:

- A prefix REF for a related document. The forge cites a document by its
  path, an item carries no link, and the related documents are a list
  without IDs.
- A range of numbers reserved for the qualities. A type is never told by
  a number: the prefix says what an item is, the group says where it
  belongs. The qualities have the prefix NFR instead.
- A prefix FR (functional requirement) beside BR and NFR. A BR carries
  the functional substance at the business level, and a functional
  specification belongs to the next stage. The line between a BR and an
  FR would have to be drawn at every item without ground in the content.

**Why no lens of its own.** The two lenses read a BRD as they read an
assignment. The mechanics belong to a check and the substance to a
persona. A fourth kind of reviewer would say the same things in
different words.

**Why the organisation's content lives in the instance's library.** The
roster, the roles, the systems and the way of publishing live there, and
the engine carries a generic Map (the areas the definition walks). The
reason is not recorded.

**Why the sign-off is outside the forge.** It happens where the
organisation does it. The reason is not recorded.

## See also

- [Write a BRD](../use/write-a-brd.md): iterating it with `/forge brd`.
- [The assignment](the-assignment.md): the usual parent of a BRD.
- [The user stories](the-user-stories.md): the layer that may follow a
  BRD.
- [Open questions](open-questions.md): how an open question is written
  and what its mark of blocking is for.
- [The work product](the-work-product.md): what a BRD from someone
  else's file becomes.
- [Sources and research](sources-and-research.md): why what someone said
  is never silently the principal's position.
- [Projects and the engine](projects-and-the-engine.md): the library, a
  project of its own, where an instance keeps its roster of areas.
- [Requirement style and Story style](../reference/requirement-style.md):
  the rule set of its items.
- [Challenger personas](../reference/challenger-personas.md): the
  business-analyst persona.
- [Checks](../reference/checks.md): the `brd` check.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter
names; never edited by hand.
