---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 570c9e4d53d5209a
inputs:
  - .claude/skills/forge/states/user-stories.md
  - templates/user-stories.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - templates/recipe-user-stories-export.md
  - CLAUDE.md#Working methods
---

# Write user stories

This page shows how you break a BRD, or a small change of the intent,
into user stories with `/forge user-stories`, and how you hand the
stakeholders their export. It is for you as the principal, the person
whose thinking is being forged. What a story is and why the export
leaves the intent out is explained in
[The user stories](../about/the-user-stories.md).

## When to use it

Use it when the requirements are settled enough to be cut into
behaviour that the stakeholders approve as a whole, the delivery
builds from and the testers test from. The usual parent of the
stories is the BRD ([Write a BRD](write-a-brd.md)).

You name the parent when you ask for the stories:

- The BRD. Claude reads it with the layers above it, for the reasons
  the BRD does not carry.
- The intent. Choose it where the change is small, the ask is
  precise and it has no further impact, and say so.

Whether the ask suffices is your word. Claude may say why it thinks
it does not.

A requirements document of someone else is a different case. You
register it first with `/ingest`. The stories made from it are a
work product in `work/`, never `35-user-stories.md`
([Work a work product](work-a-work-product.md)).

## The command

```
/forge user-stories [slug]
```

The command iterates `35-user-stories.md`. Without a slug it works
on the project at hand.

## What happens

The default way is handing over: Claude works the artefact alone and
returns a proposal for your judgement
([The working methods](../about/working-methods.md)). Nothing is
derived from the draft before you have judged it.

1. Claude walks the Map of the definition alone. It returns first the
   cut: the name of every story with a short description of what it
   covers, and the items of the parent that no story serves, named by
   what they say. You give your word on the cut.
   You should now see a list of story names with descriptions, and
   the unserved items of the parent beside it.
2. Only on the cut agreed, Claude drafts the whole stories. It asks
   nothing while it drafts and returns the draft.
   You should now see every story in full, with its parts.
3. You walk the stories one per message, each closed with the verdict
   line ([Walk through a list](walk-through-a-list.md)).
   You should now see one story at a time, waiting for your verdict.
4. A story whose parent does not suffice turns the walk into an
   interview on that story, one question at a time.
   You should now see a single question, not the next story.
5. A question of a story is kept as a TBC item inside it, with its
   owner and its mark: `blocker: yes` where it blocks the delivery,
   `blocker: no` where it does not
   ([Open questions](../about/open-questions.md)).
   You should now see the question under `Questions` in its story.
6. The round ends. Claude names what changed and what stays open, and
   offers the approval.
   You should now see the list of changes, the list of open
   questions and the offer.

Two other ways in exist. A parent that moved runs the pass on what
changed only. A wording fix is made directly.

The style of a story's parts is described in
[Requirement style and Story style](../reference/requirement-style.md).

## What you have afterwards

- `35-user-stories.md` with its history beside it, or the stories as
  a work product where they came from someone else's document.
- Every question with an owner and a mark of blocking.

The approval of the whole by the stakeholders is your organisation's
act. It is recorded in the decisions where you want it kept.

## Reviewers

Three reviewers are offered, each run by hand:

- `/check user-stories` for the mechanics
  ([Check conformance](check-conformance.md)).
- `/critique clarity`, read with the Story style.
- `/critique essence`, for drift from the parent.

## The export for the stakeholders

The export is a render and never the artefact: the stories stay the
source. It is made in two commands.

1. `/recipe user-stories-export` composes its recipe through a short
   interview ([Compose a recipe](compose-a-recipe.md)). It asks for
   the input, the section heading and the purpose line.
   You should now see the recipe written for the project.
2. `/render user-stories-export` writes
   `renders/user-stories-export.md`
   ([Render an output](render-an-output.md)).
   You should now see that file.

The export has these properties:

- One heading per story, with its parts on lines of their own.
- No table, and no line wrapped.
- Each question on one line with its ID, its owner and `(blocker)`
  at the end where it blocks.
- Every reference to the intent left out, since the stakeholders
  never see the intent.
- Ready to be pasted into a wiki or a tracker.

## If something goes wrong

- The ask does not suffice for the parent. Claude says why and turns
  the walk into an interview on that story. The decision stays
  yours.
- Something is missing in the parent. It stands as a question with
  an owner, never as an assumption.
- A story whose Reference holds only items of the intent has no
  Reference line in the export.

## A worked example

You ask for the stories of a project with the slug `<slug>`, naming
the BRD as the parent.

```
/forge user-stories <slug>
```

Claude returns the cut:

- Reset a forgotten password: a registered visitor gets back into
  the account without help.
- Change the e-mail address: a logged-in user replaces the address
  the account is tied to.
- Not served by any story: "the old accounts are archived after a
  year", for your word.

You agree the cut. Claude drafts, and the first story is walked:

```
### US.0010 — Reset a forgotten password
A registered visitor who forgot the password asks for a reset, so
that they get back into the account without help.
- The login page offers a link "Forgot password".
- The visitor receives a reset link at the registered address.

**Edge cases:**
- The address is not registered → the page gives the same answer as
  for a registered one.

**Questions:**
- **TBC.0010** (owner: product owner; blocker: yes) How long does the
  reset link stay valid?

**Reference:** BR.0010
```

You answer with a verdict on the story. The export of that story
reads:

```
### US.0010 — Reset a forgotten password

A registered visitor who forgot the password asks for a reset, so that they get back into the account without help.
- The login page offers a link "Forgot password".
- The visitor receives a reset link at the registered address.

**Edge cases:**
- The address is not registered → the page gives the same answer as for a registered one.

**Questions:**
- TBC.0010 How long does the reset link stay valid? → product owner (blocker)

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

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
