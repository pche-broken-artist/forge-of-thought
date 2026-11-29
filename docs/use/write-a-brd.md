---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: b1d814f1149aa2e8
inputs:
  - .claude/skills/forge/states/brd.md
  - templates/brd.md
---

# Write a BRD

This page shows how you break an assignment, an intent or a document
someone gave you into business requirements with `/forge brd`. It is
for the principal (the person whose thinking is being forged), who
usually works as the analyst of the ask. What a BRD is and what it
holds is explained in [The BRD](../about/the-brd.md).

## When to use it

Use it when the stakeholders need rules, behaviour and qualities they
can review and the delivery teams can estimate. Use it also when
someone has handed you a transcript, an offer or a document and you
want a first draft of its requirements.

## The command

```
/forge brd <slug>
```

`<slug>` is the project. The command iterates `30-brd.md`.

When you ask, you name the parent of the BRD:

- the assignment, which Claude reads together with the intent and the
  threads for the reasons the assignment does not carry;
- the intent with its threads, where the project has no assignment.
  No assignment is invented for it.

Claude says whether the parent is stable enough to derive from
(approved, or your word). This is advice and never a gate.

A file someone else gave you is a third way in, not a parent. Register
it first (see [Register a source](register-a-source.md)). The draft it
yields is always a work product in `work/`, never `30-brd.md`, because
what someone said is never silently promoted to your own position.
Each item cites its place in the file. See
[Work a work product](work-a-work-product.md) for how you then work
that draft. To have such a BRD in the chain, an intent is first handed
over from the same file, and the BRD is re-parented on it.

Around the parent Claude reads these as well:

- the decisions and the ledger (the state of the project, made from
  its documents at read time);
- the resource indexes of the project and of every library it depends
  on, so that a standard, a regulation or a report the forge already
  holds is cited and never declared unknown;
- the instance's roster of areas: a library document, cited by path,
  that names the areas of the enterprise a BRD must consider and which
  of them are mandatory (see
  [Share material through a library](share-material-through-a-library.md)).

A project with no enterprise around it has no roster. The BRD then
says `Roster: none` and walks the areas against nothing.

## What happens

The way in decides what you see.

1. **Found together.** Claude asks questions up front, one per
   message, on the stakeholders, the scope of the document and the
   phasing, which the parent does not answer. You should now see each
   answer reflected back before the next question.
2. Claude then recasts the parent into the whole draft, with its
   provenance map (the list that shows where each item of the parent
   landed). You should now see every item of the parent carried, or
   named as delegated, phased later or open.
3. A walkthrough follows (items worked one per message, each closed
   with the verdict line), by group, with the touched areas of the
   enterprise one per item. You should now see one proposition at a
   time, each ending
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.

On your word the draft is made **automatically**. Claude asks
nothing and returns:

- the draft with the provenance map;
- what it assumed;
- the list of what must be supplied from outside, in two parts: what
  the forge already holds, by path, and what must be fetched.

You should now see every open question carrying an owner and a mark.
An open question with no owner is marked `owner: unassigned` until you
name a role. Every open question says by `blocker: yes` or
`blocker: no` whether it blocks estimation (see
[Open questions](../about/open-questions.md)). A step of a use case or
a guarantee that no place of the parent gives is marked as Claude's
reading, as the phasing is.

Two more ways in:

- **A parent that moved.** The pass runs on what changed.
- **A wording fix.** It is made directly.

Where a draft of the first two ways lands is your word when you ask:
in the chain as `30-brd.md`, or as a quick look in `work/`.

The round ends with Claude naming what changed, what stays open and
what must come from outside. You should now see the offer of the
approval, which is yours. The stakeholders' sign-off is your
organisation's act: it is recorded outside the forge, or as a decision
where you want it kept.

## What you have afterwards

- `30-brd.md` with its history, or a work product in `work/` where the
  draft came from a file or was a quick look.
- The list of what must be supplied from outside, with an owner for
  each item.
- The open questions, each marked as blocking estimation or not.

Rules of wording for the items are in
[Requirement style and Story style](../reference/requirement-style.md).
The stories that may be broken out of a BRD next are the subject of
[Write user stories](write-user-stories.md).

## Reviewers

These are offered for a BRD. You run them by hand.

- `/critique essence`: drift from the parent.
- `/critique clarity`: the wording against the requirement style.
- `/challenge business-analyst`: what was written from the parent
  though it belongs to the world outside it (see
  [Challenge the thinking](challenge-the-thinking.md)).
- `/check brd`: the mechanics (see
  [Check conformance](check-conformance.md)).

## If something goes wrong

- A matter the forge cannot know, such as a value of a quality no
  stakeholder gave or the behaviour of a system Claude has not read, is
  never written from imagination. It stands as an open question or a
  dependency with an owner. That is the intended result, not a fault.
- The BRD is complete only when no open question that blocks
  estimation remains. An open question marked `blocker: yes` means you
  are not there yet.
- What Claude finds missing in the parent it raises as a question. A
  change of substance goes to the intent first.

## A worked example

You have an approved assignment in the project `<slug>` and want its
BRD.

```
/forge brd <slug>
```

You name the assignment as the parent. Claude asks who approves and
who reviews, what this document will not cover, and what each phase
delivers, one question per message. It returns the whole draft with
its provenance map. You walk the groups, and the touched areas one per
item, answering with a letter each. At the end Claude lists what
changed, which open questions remain and what the analyst must fetch
from outside, and offers the approval.

## See also

- [The BRD](../about/the-brd.md): what a BRD is, what it holds and why the forge names what it cannot know.
- [Work a work product](work-a-work-product.md): the work product a BRD from someone else's file becomes.
- [Register a source](register-a-source.md): registering the file put in.
- [Share material through a library](share-material-through-a-library.md): the library a roster of areas is kept in and cited from.
- [Write user stories](write-user-stories.md): the stories that may be broken out of a BRD next.
- [Open questions](../about/open-questions.md): how an open question is written and what its mark of blocking is for.
- [Challenge the thinking](challenge-the-thinking.md): running the business-analyst persona.
- [Check conformance](check-conformance.md): running the `brd` check.
- [Requirement style and Story style](../reference/requirement-style.md): the rule set of a BRD's items.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
