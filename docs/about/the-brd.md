---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 228e3d063dc49a02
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

The BRD (business requirements document) is the artefact of the
chain that turns an assignment, or an intent, into rules, behaviour
and qualities that stakeholders can review and delivery teams can
estimate. This page explains what a BRD holds, how it starts, when
it is complete and why the forge names what it cannot know instead
of writing it. It is for anyone who writes a BRD with the forge,
anyone who extends the forge, and anyone who weighs whether the
forge suits their work. The terms of the forge are each explained in
one line in the [Glossary](../reference/glossary.md).

## What it is

The BRD is the file `30-brd.md` of a project. It stands below
[the assignment](the-assignment.md) and above the solution design.
It holds the business requirements.

It breaks its parent into three kinds of content:

- rules: the stakeholders of each area review theirs on their own;
- behaviour that must be agreed as a sequence: the use cases;
- qualities: each with a value the stakeholders give.

The purpose is that the delivery can estimate and the solution
design can start.

The BRD admits the solution only at the level the stakeholders need
to agree the ask. The how is left to the solution design. Where to
stop is a judgement. It is made when the teams can estimate, or
when more detail would not interest the stakeholders, or when more
detail would be superseded by design.

Where the BRD stands in the chain:

```mermaid
flowchart TD
    I[10-intent.md] --> A[20-assignment.md]
    A --> B[30-brd.md]
    I -. no assignment .-> B
    B --> U[35-user-stories.md]
    B --> S[solution design]
    U --> S
    F[a file someone else gave] -. yields .-> W[work product in work/]
```

[The user stories](the-user-stories.md), where a project has them,
stand below the BRD and above the solution design.

## Who writes and reads it

An analyst writes it, working as the principal (the person whose
thinking is forged, with final authority on its content) of a
project of his own. A project of this kind has one principal.

Claude is the analyst's partner and does the recast:

- the whole drawn from the parent with a provenance map (every item
  of the parent listed, so that nothing is lost);
- the groupings proposed so that every stakeholder finds theirs and
  nothing stands twice;
- the use cases drawn from the parent's process view;
- the touched areas of the enterprise raised one by one;
- the wording kept in the Requirement style.

The analyst decides the scope of the document, the groupings, which
areas apply, the owner of every open question and every value.

The stakeholders and the delivery teams read it. The stakeholders
review the rules of their area and approve the ask. The delivery
teams estimate from it.

## Made from

A BRD has one parent, named by the principal when he asks for the
BRD. There are two ways to a parent:

- the assignment, read with the intent and its threads for the
  reasons the assignment does not carry; each item then cites a REQ
  of the assignment;
- the intent alone, with its threads, where the project has no
  assignment; each item then cites a position of the intent, and no
  assignment is invented for it.

A file the principal puts in (a transcript, an offer, a document of
someone else) is a third way in. It is not a parent of the chain.
It is registered as a source and cited by path. It yields a draft
BRD that is always [a work product](the-work-product.md) in
`work/`, never `30-brd.md`. The reason is that what someone said
does not become the principal's position by being run through a
command; [Sources and research](sources-and-research.md) explains
this rule. Where the principal wants that BRD in the chain, an
intent is first handed over from the same file and the BRD is then
re-parented on it.

Around the parent, Claude reads:

- `decisions.md`;
- the ledger (the state of the project, built from its documents
  when it is read);
- the deliverables an assignment names, as the list of what the BRD
  is asked to bring back;
- the roster of the instance (one installation of the forge): a
  library document, cited by path, that names the areas of the
  enterprise a BRD must consider and which of them are mandatory;
- the standard of the instance's organisation, where it has one,
  also a library document;
- the resource indexes of the project and of every library it
  depends on, always;
- sources and research, as the principal directs.

A library is a project of its own where an instance keeps what it
shares across projects ([Projects and the
engine](projects-and-the-engine.md)). A project with no enterprise
around it has no roster. Its BRD says `Roster: none` and walks the
touched areas against nothing.

## What it holds

The BRD has four prefixes of its own:

- **BR**: a business requirement;
- **UC**: a use case at user-goal level;
- **DEP**: a dependency on something the BRD relies on outside
  itself;
- **NFR**: a non-functional requirement, that is a quality by
  category, whose value is the stakeholders'.

It reuses four others:

- **OOS**: out of scope;
- **ASM**: an assumption;
- **TBC**: an open question;
- **SCR**: a success criterion.

The sections of the template, in order:

- Purpose & Context, and Objective;
- Stakeholders: roles with their involvement (responsible,
  approves, reviews, consulted, informed), never names;
- Scope: in scope, out of scope, the scope of the document (what
  this BRD does not cover that a reader would expect, and where it
  is covered), and the impacted systems;
- Dependencies and Assumptions;
- Use cases: actor, trigger, preconditions, success outcome,
  minimal guarantee, the parent it carries, the BRs it exercises,
  the steps and the exceptions;
- Business requirements, in groups by capability or process;
- Touched areas of the enterprise: the roster cited by path or
  `Roster: none`, and each area found or not applicable with the
  reason;
- Qualities: one NFR per category that applies;
- Transition: data to migrate, people to train, the cut-over, where
  the change replaces something;
- Phasing: always stated, even as "all in the first version";
- Success criteria;
- Open questions, with the list of what must be supplied from
  outside;
- Terms: every capitalised term defined;
- Appendix: traceability, each parent item with the items that
  carry it.

The front-matter names the parent in `parent:`, either
`20-assignment.md` or `10-intent.md`.

Every BR and UC cites its parent. An NFR cites the item of the
parent it follows from where there is one. Otherwise it cites its
category of the template. The reason is that the qualities are
asked of every ask, whether the parent named them or not.

An open question is defined once, in Open questions
([Open questions](open-questions.md) explains how one is written).
It carries its owner and its mark: `blocker: yes` where it blocks
estimation, `blocker: no` where it does not. A BR or an NFR whose
rule is not known cites the open question in brackets, as it cites
its parent. The owner is a role of the roster or of the
stakeholders wherever one fits. It is `unassigned` only where none
does.

The Requirement style of the BRD is that of the assignment, made
stricter ([Requirement style and Story
style](../reference/requirement-style.md)):

- every BR and NFR can be shown met or not;
- one idea per item, with a list of two to nine members allowed
  where they are one rule;
- a note after an item is allowed and carries no requirement;
- an item may name the role that owns it;
- no value that no stakeholder gave;
- a BR and an NFR are worded with `shall` / `shall not`;
- the steps of a UC are written in the active voice, present tense,
  as a scenario and not as a rule;
- in a work product from a source, a rule cites only a turn of the
  principal's side; what any other party said is cited only by a
  DEP or by a note after an item.

A type is never told by a number. The prefix says what an item is,
and the group says where it belongs.

### A worked example

A business requirement with its parent:

```markdown
### Ordering
- **BR.0010** The Customer shall be able to cancel an order until it
  is shipped. (REQ.0120)
```

A quality whose value no stakeholder has given yet, with the open
question that holds its place:

```markdown
- **NFR.0010** Reliability (service hours, availability, fault
  tolerance, recovery point, recovery time): The ordering service
  shall meet the availability the stakeholders set (TBC.0010).
  (category: reliability)

## Open questions
- **TBC.0010** (owner: Operations Lead; blocker: yes) What
  availability must the ordering service reach during service hours?
```

No figure stands in the NFR. The value comes from the stakeholders.
Until it does, the TBC holds the place with an owner.

## Complete when

A BRD is complete when three things hold:

- nothing of the parent is left out in silence: what is delegated,
  phased later or open with an owner counts as complete, and what
  is silent does not;
- every matter that must come from outside the forge is named with
  its owner;
- no open question that blocks estimation remains.

When that is reached, Claude offers the approval. The approval is
the principal's and is recorded as an integer version. The
stakeholders' sign-off is the organisation's act outside the forge.
It is recorded where the instance records it, and in `decisions.md`
where the principal wants it kept. The forge itself records only the
stakeholders' roles and involvement in the Stakeholders section.

## How it is found

A BRD is worked with `/forge brd` ([Write a
BRD](../use/write-a-brd.md)). With no BRD yet, there are two ways:

- **Found together.** Questions come first on what the parent does
  not answer: the stakeholders, the scope of the document and the
  phasing. Claude then makes the recast with the provenance map. A
  walkthrough follows (the principal decides each proposal in turn,
  one per message), by group, with the touched areas walked one per
  item.
- **Drafted automatically,** on the principal's word. Claude first
  builds the provenance map from the parent: every item of the
  parent listed as an ask, a question or an agreement. It then walks
  the Map of the definition alone and writes the items from the
  provenance map, so that nothing of the parent is lost in silence.
  What the parent does not answer it leaves as a TBC or as an ASM.
  It asks nothing. A step or a guarantee that no place of the parent
  gives is marked as Claude's reading. It returns the draft with the
  provenance map, the list of what it assumed and the list of what
  must be supplied from outside. Nothing is derived from the draft
  before the principal has judged it.

Either result lands where the principal says: in the chain as
`30-brd.md`, or as a work product in `work/` for a quick look.

### What the forge cannot know, it names

Much of a BRD is not in the intent or the assignment at all. It is
in the documentation of the supplier and of the systems touched, in
the standards and the regulation that apply, and in what the
operations know. The analyst brings it from outside.

Claude writes none of it from imagination:

- no value of a quality the stakeholders have not given;
- no behaviour of a system it has not read;
- no rule of a standard it has not been shown.

A DEP or a TBC with an owner stands in its place. An assumption
never settles an open question: what a TBC asks, no ASM answers.
The pass ends with the list of what must be supplied from outside,
said plainly as the analyst's work and divided in two:

- what the forge already holds, by path;
- what must be fetched.

Claude also copies nothing of the parent and invents no requirement
the parent does not carry. What it finds missing in the parent it
raises as a question. A change of substance goes to the intent
first.

### The reviewers

The BRD has no critic lens of its own:

- the `clarity` lens reads it with the BRD's Requirement style, as
  it reads an assignment;
- the `essence` lens compares it with its parent.

The challenger persona `business-analyst` hunts what belongs to the
world outside the parent ([Challenger
personas](../reference/challenger-personas.md)). It looks for:

- the inside written as if the system or the regulation had been
  consulted;
- the standard that applies and is missing;
- the quality that is silent;
- the process that already exists;
- the stakeholder not in the room;
- solving in the wrong layer;
- the assumption that is a decision;
- what cannot be known here.

It reads the resource indexes first.

The check `brd` verifies the mechanics ([Checks](../reference/checks.md)):

- traceability both ways;
- a parent on every item;
- the sections that may not be silent;
- terms and links;
- skeleton residue.

## Why

**Why a BRD at all.** It lets stakeholders review the rules of their
own area, lets the delivery estimate, and lets the solution design
start. It is built on the standards of the field: ISO/IEC/IEEE
29148, BABOK and IREB, and the standard of the instance's
organisation where it has one.

**Why the analyst is the principal of a project of his own.** A
subject project has one principal.

**Why the company's content lives in the instance's library.** The
roster of areas and which are mandatory, the roles, the systems and
the publishing convention live in the library of the instance. The
engine carries a generic Map. The reason is not recorded.

**Why a BRD from someone else's file is a work product.** The trunk
of the chain is the intent. What someone said in a meeting does not
become the principal's position by being run through a command. The
way into the chain is an intent handed over from the same file.

**Why an automatic draft, and why the provenance map first.** The
automatic draft serves a way of working where a BRD is pulled fast
out of a document to see what it shows. The provenance map comes
first because items written before it lose what the parent asks.

**Why the forge names what it cannot know.** A draft that does not
read what the forge holds calls it unknown. Without the rule, a
source's answers leak into rules and use cases.

**Why these prefixes.** The standards agree on the shape of a
requirement and know no prefix. Three additions were rejected:

- No prefix REF for a related document. The forge cites a document
  by its path, an item carries no link, and related documents are a
  list without IDs.
- No range of numbers for the qualities. A type is never told by a
  number: NFR is a prefix instead, and groups take the next hundred
  as every ID does.
- No FR beside BR and NFR. A BR carries the functional substance at
  the business level, and a functional specification belongs to the
  stage below the BRD. The line between a BR and an FR would be
  drawn at every item without ground in the content.

**Why no critic lens of its own.** The clarity and the essence
lenses read a BRD as they read an assignment. The mechanics belong
to a check and the substance to a persona. A fourth kind of reviewer
would say the same things in different words. One critic would do
three jobs, and the forge has three places for them.

**Why the sign-off is outside the forge.** The reason is not
recorded.

## See also

- [Write a BRD](../use/write-a-brd.md): iterating it with
  `/forge brd`.
- [The assignment](the-assignment.md): the usual parent of a BRD.
- [The user stories](the-user-stories.md): the layer that may follow
  a BRD.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [The work product](the-work-product.md): what a BRD from someone
  else's file becomes.
- [Sources and research](sources-and-research.md): why what someone
  said is never silently the principal's position.
- [Projects and the engine](projects-and-the-engine.md): the library,
  a project of its own, where an instance keeps its roster of areas.
- [Requirement style and Story style](../reference/requirement-style.md):
  the rule set of its items.
- [Challenger personas](../reference/challenger-personas.md): the
  business-analyst persona.
- [Checks](../reference/checks.md): the `brd` check.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
