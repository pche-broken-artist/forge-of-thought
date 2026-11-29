---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 1412ee07d4e783f7
inputs:
  - .claude/skills/forge/states/user-stories.md
  - templates/user-stories.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - templates/recipe-user-stories-export.md
  - CLAUDE.md#Working methods
---

# Write user stories

This page shows how you break a BRD (the business requirements
document of a project), or a small change of the intent, into user
stories with `/forge user-stories`, and how you hand the stakeholders
their export. It is for the principal, the person whose thinking is
being forged and who has the final word on every story. What a story
is and what it holds is explained in [The user
stories](../about/the-user-stories.md).

## When to use it

Use it when the requirements are settled enough to be broken into
behaviour that the stakeholders approve as a whole, the delivery
builds from and the testers test from. The usual parent of the stories
is the BRD ([Write a BRD](write-a-brd.md)).

Use the intent as the parent only where the change is small, the ask
is precise and it has no further impact. In that case you say so when
you ask. Whether the ask suffices is your word. Claude may say why it
thinks the ask does not suffice, but it does not decide.

If the requirements are a document of someone else, register it first
with `/ingest`. The stories made from it are a work product in
`work/`, never `35-user-stories.md` ([Work a work
product](work-a-work-product.md)). Each such story cites its place in
the source.

## The command

```
/forge user-stories <slug>
```

You name the parent when you ask: the BRD, read together with the
layers above it, or the intent. The slug may be left out where the
project is clear.

## What happens

The default way is handing over: Claude works the layer alone and
returns a proposal for your judgement ([The working
methods](../about/working-methods.md)). Nothing is derived from the
draft before you have judged it.

1. Claude walks the layer's areas alone and returns the cut first.
   The cut is the name of every story with a short description of
   what it covers, and the items of the parent that no story serves,
   named by what they say.
   You should now see a list of stories and a list of unserved items,
   and no drafted story yet.
2. You give your word on the cut. You may change it.
   You should now see Claude hold the draft until the cut is agreed.
3. On the cut agreed, Claude drafts the whole stories. It asks
   nothing and returns the draft.
   You should now see every story of the cut in full.
4. The stories are walked story by story, one per message, each
   closed with the verdict line ([Walk through a
   list](walk-through-a-list.md)).
   You should now see one story and the line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.
5. Where the parent does not suffice for a story, the walk turns into
   an interview on that story, one question at a time.
   You should now see a single question about that story.
6. A question that stays open becomes a TBC item inside its story,
   with its owner and its mark: `blocker: yes` where it blocks the
   delivery and `blocker: no` where it does not ([Open
   questions](../about/open-questions.md)).
   You should now see the question under `Questions` in the story.
7. The round ends with Claude naming what changed and what stays
   open. When the stories are complete it offers the approval.
   You should now see that summary and the offer.

Two cases run differently. When the parent has moved, the pass runs
only on what changed. A wording fix is made directly.

The stakeholders' approval of the whole is your organisation's act.
It is recorded in the decisions where you want it kept.

The reviewers you may call on the result:

- `/check user-stories` for the mechanics ([Check
  conformance](check-conformance.md))
- `/critique clarity`, read against the Story style ([Requirement
  style and Story style](../reference/requirement-style.md))
- `/critique essence`, for drift from the parent

## Hand the stakeholders their export

The export is a render and never the artefact. Its recipe is made
once, then the render is repeated whenever the stories change.

```
/recipe user-stories-export
/render user-stories-export
```

1. `/recipe user-stories-export` composes the recipe through a short
   interview ([Compose a recipe](compose-a-recipe.md)). It asks for
   the input (`35-user-stories.md`, or the work product where the
   stories came from a source), the section heading and the purpose
   line, in the words of the export you hand over.
   You should now see a recipe for the export in `recipes/`.
2. `/render user-stories-export` writes the export ([Render an
   output](render-an-output.md)).
   You should now see `renders/user-stories-export.md`.

The export has one heading per story with its parts on lines of their
own. It has no table and no wrapped line, so that it can be pasted
into a wiki or a tracker without a story running into one paragraph.
Each question stands on one line with its ID and its owner, and
`(blocker)` at the end where it blocks. Every reference to a position
of the intent is left out, because the stakeholders never see the
intent. The reason for this is in [The user
stories](../about/the-user-stories.md).

## What you have afterwards

- `35-user-stories.md` with its history, the stories you judged, each
  with its Reference.
- The questions that remain as TBC items, each with an owner and a
  mark of blocking.
- After the render, `renders/user-stories-export.md`, ready to paste.

## If something goes wrong

- A story the parent cannot support is not filled by assumption. It
  stands as a question with an owner, and the walk turns into an
  interview on it.
- A change of substance goes to the parent first, then the stories
  follow. Only wording is fixed in the stories directly.
- A word that names a quality without a value ("fast", "suitable") is
  not accepted in a criterion. It becomes a value, or a question with
  an owner where nobody gave one.

The terms are in the [Glossary](../reference/glossary.md).

## A worked example

The project is `<slug>`. Its BRD asks for a way to hand a monthly
report to a manager. The names below are generic.

The cut Claude returns first:

```
Stories
- Send the monthly report: a clerk sends the finished report to the
  manager who approves it.
- See the state of a report: a manager sees whether a report is
  waiting, approved or returned.

Items no story serves
- "Reports are kept for the audit": no story serves it yet.
```

You give your word: keep both stories, and add one for the audit
item. Claude drafts the stories and walks them. One story, as it
stands in `35-user-stories.md`:

```
### US.0010 — Send the monthly report
A clerk sends the finished report to the manager, so that the manager
can approve it.
- The clerk chooses the manager from the list of managers.
- The system shows the report as "waiting" after it is sent.

**Edge cases:**
- The report has no attachment → the system refuses to send it and says so.

**Questions:**
- **TBC.0010** (owner: the head of finance; blocker: yes) How many days may a report wait before a reminder is sent?

**Reference:** BR.0010
```

The export of that story in `renders/user-stories-export.md`:

```
### US.0010 — Send the monthly report

A clerk sends the finished report to the manager, so that the manager can approve it.
- The clerk chooses the manager from the list of managers.
- The system shows the report as "waiting" after it is sent.

**Edge cases:**
- The report has no attachment → the system refuses to send it and says so.

**Questions:**
- TBC.0010 How many days may a report wait before a reminder is sent? → the head of finance (blocker)

**Reference:** BR.0010
```

## See also

- [The user stories](../about/the-user-stories.md): what the stories are, what a story holds and why the export leaves the intent out.
- [Write a BRD](write-a-brd.md): the usual parent of the stories.
- [Work a work product](work-a-work-product.md): the work product stories from someone else's document become.
- [Walk through a list](walk-through-a-list.md): the walk of the draft, one story per message.
- [Open questions](../about/open-questions.md): how an open question is written and what its mark of blocking is for.
- [The working methods](../about/working-methods.md): handing over, the way of composing in which Claude works an artefact alone and returns a proposal for the principal's judgement.
- [Compose a recipe](compose-a-recipe.md): the genre interview every recipe runs through.
- [Render an output](render-an-output.md): the render that makes the export.
- [Check conformance](check-conformance.md): running the `user-stories` check.
- [Requirement style and Story style](../reference/requirement-style.md): the Story style of a story's parts.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
