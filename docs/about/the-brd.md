---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8607d76d52e971bc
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

The BRD is the business requirements document of a project: one
artefact of the chain (a versioned document the principal composes
with Claude) that turns what is asked into rules, behaviour and
qualities the stakeholders can review and the delivery can estimate.
This page is for anyone who uses a BRD, extends the forge around it
or judges whether it holds up. It explains what the BRD holds, how it
starts, and why Claude names what it cannot know instead of writing
it.

## What it is

The BRD is the file `30-brd.md` of a project. It stands below
[The assignment](the-assignment.md) and above the solution design.
[The user stories](the-user-stories.md) may follow it as the next
layer.

The BRD breaks its parent into three kinds of content:

- rules: the business requirements, which the stakeholders of each
  area review on their own;
- behaviour that must be agreed as a sequence: the use cases;
- qualities: the non-functional requirements, with values the
  stakeholders give.

Its purpose is that the delivery teams can estimate and the
solution design can start. It admits the solution only as far as the
stakeholders need to agree the ask. The how is left to the solution
design. Where to stop is a judgement: detail stops when the teams can
estimate, when more would not interest the stakeholders, or when the
design would supersede it.

The BRD is built on the standards of the field: ISO/IEC/IEEE 29148,
BABOK and IREB.

## Who writes and reads it

The BRD is written by an analyst working as the principal (the
person whose thinking is forged, with final say on every content) of
a project of his own. Claude is the partner. Claude does the recast:

- the whole drafted from the parent, through a provenance map;
- groupings proposed so that every stakeholder finds theirs and
  nothing stands twice;
- use cases drawn from the process view of the parent;
- the touched areas of the enterprise raised one by one;
- the wording kept to the Requirement style.

The analyst decides the scope of the document, the groupings, which
areas apply, the owner of every open question and every value.

The stakeholders and the delivery teams read it. The stakeholders'
sign-off is an act of the organisation outside the forge. The forge
records only the principal's own approval, as an integer version.
In the Stakeholders section it records the roles with their
involvement, never names. Where the principal wants the sign-off
kept, it is recorded as a decision in the project's `decisions.md`.

## Made from

A BRD has one parent, named by the principal when he asks for it.
There are two ways into the chain:

- the assignment, read with the intent and the threads for the
  reasons the assignment does not carry; the parent of each item is
  a requirement of the assignment (`REQ`);
- the intent with its threads, where the project has no assignment;
  the parent of each item is a position of the intent (`POS`), and no
  assignment is invented for it.

A file someone else gave (a transcript, an offer, a document of
someone else) is a third way in. It is registered as a source and
cited by path. It never yields the artefact `30-brd.md`. It yields a
draft BRD as [The work product](the-work-product.md), in the
project's `work/` folder. Each item of that draft cites its place in
the source. Where the principal wants that BRD in the chain, an
intent is handed over from the same file first, and the BRD is then
re-parented on it.

Around the parent, Claude reads:

- `decisions.md`, the principal's decisions with their reasons;
- the ledger (the single record of a project's state, built from its
  documents when read);
- the deliverables of an assignment, as the list of what the BRD is
  asked to bring back;
- the resource indexes of the project and of every library it
  depends on, always, so that a standard, a regulation or a report
  the forge already holds is cited and never called unknown;
- sources and research, as the principal directs;
- the roster of the instance (one installation of the forge).

The roster is a document in the instance's library, cited by path.
It names the areas of the enterprise a BRD must consider and which of
them are mandatory. A library is a project of its own where an
instance keeps such content: see
[Projects and the engine](projects-and-the-engine.md). A project
with no enterprise around it has no roster and writes `Roster: none`.
Where the instance has a standard of its own for BRDs, it is a
library document likewise.

## What it holds

The sections of the template are:

- Purpose & Context and Objective, in prose;
- Stakeholders: a table of roles and their involvement, never names;
- Scope: in scope, out of scope, the scope of the document (what
  this BRD does not cover that a reader would expect, and where it is
  covered), and the impacted systems;
- Dependencies and Assumptions;
- Use cases;
- Business requirements, in groups by capability or process;
- Touched areas of the enterprise, walked against the roster;
- Qualities, one item per category that applies;
- Transition, where the change replaces something;
- Phasing, always stated, even as "all in the first version";
- Success criteria;
- Open questions, with the list of what must be supplied from
  outside;
- Terms, every capitalised term defined;
- an appendix of traceability, compiled by Claude at every write.

The header names the parent with `parent:`, either
`20-assignment.md` or `10-intent.md`.

The items carry IDs. Four prefixes are the BRD's own:

- **BR**: a business requirement;
- **UC**: a use case at user-goal level;
- **DEP**: a dependency on what the BRD relies on outside itself;
- **NFR**: a non-functional requirement, that is a quality by
  category whose value the stakeholders give.

Four more are reused from the rest of the chain:

- **OOS**: out of scope;
- **ASM**: an assumption;
- **TBC**: an open question;
- **SCR**: a success criterion.

Every BR and UC cites its parent. An NFR cites the item it follows
from where there is one. Otherwise it cites its category of the
template, because the qualities are asked of every ask whether the
parent named them or not.

An open question is defined once, in Open questions. It carries its
owner and its mark: `blocker: yes` where it blocks estimation,
`blocker: no` where it does not. The owner is a role of the roster or
of the stakeholders wherever one fits. Where none fits, the owner is
`unassigned`, which is a valid open state. A BR or an NFR whose rule
is not known cites the open question in brackets, as it cites its
parent. An assumption never settles an open question. How an open
question is written and what its mark is for is explained in
[Open questions](open-questions.md).

The Requirement style of the BRD is the assignment's, made stricter
(see [Requirement style and Story style](../reference/requirement-style.md)):

- every BR and NFR is testable: it can be shown met or not;
- one idea per item, with a short list inside an item allowed where
  it is one rule;
- a note after an item is allowed and carries no requirement;
- an item may name the role that owns it;
- no value that no stakeholder gave;
- a BR and an NFR are worded with `shall` or `shall not`;
- the steps of a use case are in the active voice, present tense,
  as a scenario and not as a rule;
- in a draft from a source, a rule cites only the principal's side;
  what another party said is cited by a DEP or a note.

### A worked example

A generic business requirement with its parent, a quality whose
value is not yet known, and the open question that holds its place:

```markdown
- **BR.0010** The Customer shall receive a confirmation of every
  order placed. (REQ.0020)

- **NFR.0010** Reliability (service hours, availability, fault
  tolerance, recovery point, recovery time): The order service shall
  meet the service hours, availability and recovery the stakeholders
  set (TBC.0010). (category: reliability)

- **TBC.0010** (owner: Operations lead; blocker: yes) The service
  hours, availability and recovery time of the order service.
```

The BR cites the requirement of the assignment it carries. The NFR
cites its category, since the parent named no quality, and cites the
open question in place of a figure. Because the open question blocks
estimation, the BRD is not complete until it is answered.

## Complete when

A BRD is complete when three things hold:

- nothing of the parent is left out in silence: an item delegated,
  phased later or open with an owner counts as carried, an item left
  silent does not;
- every matter that must come from outside the forge is named with
  its owner;
- no open question that blocks estimation remains.

When this is reached, Claude offers the principal's approval.

## How it is found

A BRD is found in one of two ways, as the principal chooses:

- found together: questions first on the stakeholders, the scope of
  the document and the phasing, which the parent does not answer;
  then the recast; then a walkthrough (a list of items put to the
  principal one per message for his verdict) group by group, the
  touched areas one per item;
- drafted automatically, on the principal's word: Claude builds the
  provenance map first, walks what the BRD must cover alone, writes
  the items from the map, and asks nothing.

The provenance map lists every item of the parent (in a source,
every turn of the principal's side) as an ask, a question or an
agreement, before any item of the BRD is written. In an automatic
draft, what the parent does not answer is left as an open question
or an assumption. A step or a guarantee that no place of the parent
gives is marked as Claude's reading. The draft comes back with the
provenance map, the list of what Claude assumed and the list of what
must come from outside. Nothing is derived from it before the
principal has judged it.

Where the result lands is the principal's word: in the chain as
`30-brd.md`, or as a work product in `work/` where it is a quick
look. A draft from someone else's file always lands in `work/`.

How to iterate a BRD with `/forge brd` is the job of
[Write a BRD](../use/write-a-brd.md).

### What the forge cannot know, it names

Much of a BRD is not in the intent or the assignment at all. It lies
in places the analyst must bring from outside:

- the documentation of the supplier and of the systems touched;
- the standards and the regulation that apply;
- what the operations know.

Claude writes none of it from imagination. It gives no value of a
quality the stakeholders have not given. It describes no behaviour
of a system it has not read. It states no rule of a standard it has
not been shown. In its place stands a DEP or a TBC with an owner.

The pass ends with the list of what must be supplied from outside,
said plainly as the analyst's work. The list is in two parts: what
the forge already holds, by path, and what must be fetched.

### The reviewers

The BRD has no critic lens of its own. Its reviewers are:

- the `clarity` lens, which reads it with the BRD's Requirement
  style, as it reads an assignment;
- the `essence` lens, which compares it with its parent;
- the challenger persona `business-analyst`, which hunts what only
  someone who knows the business and its world would see, such as a
  standard that applies and is missing, a silent quality, or the
  inside written as if a system had been consulted (see
  [Challenger personas](../reference/challenger-personas.md));
- the check `brd`, which verifies the mechanics: traceability both
  ways, a parent on every item, the sections that may not be silent,
  terms, links and leftovers of the template (see
  [Checks](../reference/checks.md)).

## Why

**Why the analyst is the principal of his own project.** A project
of a subject has one principal.

**Why a file someone else gave yields a work product.** What someone
said does not become the principal's position by being run through a
command. The trunk of the chain is the intent. The way into the
chain from such a file is therefore an intent handed over from it
first. Why what someone said is never silently the principal's
position is explained in [Sources and research](sources-and-research.md).

**Why an automatic draft exists, and why the map comes first.** A
BRD pulled fast out of a document shows what the document holds.
Items written before the provenance map lose what the parent asks.

**Why the forge names what it cannot know.** A draft that does not
read what the forge holds calls it unknown. A draft written without
the outside world lets a source's answers leak into rules and use
cases.

**Why the company's content lives in the instance's library.** The
roster of areas, the roles, the systems and the publishing
convention belong to the organisation, and the engine carries a
generic description of what a BRD must cover. The reason is not
recorded.

**Why these prefixes.** The standards agree on the shape of a
requirement and know no prefix. What was proposed beyond them was
rejected:

- no prefix `REF` for a related document, because the forge cites a
  document by its path, an item carries no link, and related
  documents are a list without IDs;
- no range of numbers set aside for the qualities, because a type is
  never told by a number: NFR is a prefix, and groups take the next
  hundred by the ID scheme;
- no prefix `FR` beside BR and NFR, because a BR carries the
  functional substance at the business level, a functional
  specification is the next stage's, and the line between a BR and an
  FR would be drawn at every item without ground in the content.

**Why no lens of its own.** The `clarity` and `essence` lenses read
a BRD as they read an assignment. The mechanics belong to a check
and the substance to a persona. A fourth kind of reviewer would say
the same things in different words.

**Why no BRD of the chain from someone else's file.** As above: the
trunk of the chain is the intent, and the file yields a work
product.

**Why the stakeholders' sign-off is outside the forge.** The reason
is not recorded.

Every term of the forge is defined in one line in the
[Glossary](../reference/glossary.md).

## See also

- [Write a BRD](../use/write-a-brd.md): iterating it with `/forge brd`.
- [The assignment](the-assignment.md): the usual parent of a BRD.
- [The user stories](the-user-stories.md): the layer that may follow
  a BRD.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [The work product](the-work-product.md): what a BRD from someone
  else's file becomes.
- [Sources and research](sources-and-research.md): why what someone
  said is never silently the principal's position.
- [Projects and the engine](projects-and-the-engine.md): the
  library, a project of its own, where an instance keeps its roster
  of areas.
- [Requirement style and Story style](../reference/requirement-style.md):
  the rule set of its items.
- [Challenger personas](../reference/challenger-personas.md): the
  business-analyst persona.
- [Checks](../reference/checks.md): the `brd` check.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
