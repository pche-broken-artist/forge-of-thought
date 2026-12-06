---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 2024002eeb1cbec0
inputs:
  - .claude/skills/forge/states/brief.md
  - templates/brief.md
---

# Write a brief

This page shows how to compose or finish a brief with `/forge brief`.
A [brief](../about/the-brief.md) is the first document of a project:
your idea put together, rough on purpose. It is written for the
principal, the person whose thinking is being forged. Terms of the
forge are in the [Glossary](../reference/glossary.md).

## When to use it

- You have an idea and no text yet.
- You have a text, whole or half written, and want it stored or
  finished as a brief.
- A later whole of thinking is born during the life of a project, and
  you want it kept apart from the first brief.

## The command

```
/forge brief my-project
```

The full form is `/forge brief [name] [slug]`. Without a name the
command works on `00-brief.md`. With a name it works on
`00-brief-<name>.md`, the brief of a later whole, for example
`/forge brief pilot my-project`. The slug names the project. If you
leave it out, Claude resolves the project first.

## What happens

1. Claude finds the project and the file. If the brief does not exist,
   it creates the brief with its history companion. The new file
   starts with a small header (project, title, author, version 0.1,
   status draft), and everything below the header is free form.

   You should now see the brief file in the project, at version 0.1.

2. The text arrives in one of three ways.

   - Pasted whole: Claude stores the text verbatim and asks whether it
     is finished. If you say it is, the brief is approved at once.
   - Begun outside: Claude stores what came and works from where the
     text stops.
   - Born in the forge: you open with a rough idea, and Claude is
     active from the first word. It inspires, brings how the same
     thing is done elsewhere, checks what can be checked, confronts
     the idea and draws out what you want, why, and what you do not
     want.

   You should now see your text stored as you gave it, or the first
   round of talk under way.

3. While the brief is born, Claude may propose research or ingest of
   outside material. Research is described in
   [Research a topic](research-a-topic.md), and ingest in
   [Register a source](register-a-source.md). Each runs only on your
   word. After a research step Claude says what it changed in the
   thought, what stays uncertain and whether more research is likely
   to change anything. Whether to go on is yours to say.

   You should now see new notes in `research/` or new entries in
   `sources/`. Nothing of them is in the brief yet, because you decide
   what enters it.

4. Claude writes once per round, after you confirm. It condenses long
   talk and words the result so that it is understood, and it reflects
   back anything it formulated before it is written. A summary or a
   structured proposal you ask it to record is stored as shown.

   You should now see one new version of the brief, with its change
   recorded in the history companion.

5. When you think the brief is complete, Claude goes once through the
   areas the finding looked at, and asks whether each was considered.
   An area may leave nothing in the brief. The walk asks and does not
   mend: a tension or a vague boundary may stay as it is.

   You should now see the offer to approve the brief.

6. You approve the brief by saying so explicitly. Claude never
   approves it on its own. It ends by naming the state of the brief
   and, if you want the brief mined, proposing `/forge intent`.

   You should now see the brief at an integer version with status
   approved.

## What you can ask for

- A structure. At any time you can have Claude gather the text under
  headings in a logical order, point out what repeats and mend the
  grammar. It adds nothing, drops nothing and rewords no thought. It
  shows you the structure before it is written, and the headings are
  yours to rename. The step is never a condition of the approval.
- Its opinion. `??` alone at the end of your message, or as your whole
  message, asks for Claude's honest opinion of what you have just
  written. What does not fit, such as a wrong assumption, a
  contradiction or a risk, Claude says at once and unasked, in one
  sentence.

If the talk turns to taking the idea apart piece by piece (definitions,
blocks, wording), Claude says in one sentence that this is the work of
the intent. It offers once to go on there. You decide whether the
matter stays in the brief as one open line or is let go.

## What you have afterwards

- A brief in free form: any headings, tables or lists you find useful,
  and no IDs. It is kept in the language it is written in.
- A history companion beside it, which records each change.
- Where a source supports, limits or contradicts a thought, the text
  carries `(source: <path>)`. Where a reservation must stay visible, it
  carries a short `(remark: ...)`. Nothing in the brief marks who
  said what.
- An approved brief, if you gave your explicit word. An approved brief
  is changed like any other document, and a new whole of thinking is a
  new brief.

The brief is mined into the intent by `/forge intent` when you say so,
approved or not. How far each brief has been mined is shown in the
Briefs table of the ledger, the forge's record of state, made from the
documents each time it is read.

## A worked example

You type:

```
/forge brief my-project
```

You then send a rough idea: "I want to cut the time a new colleague
needs to get access to our tools. I do not want a new portal."

Claude answers with what it understood, one thing that does not fit
(for example that the idea names no one who grants the access), and
asks whether it should look at how others solve it. You say yes. It
runs a research step on your word, and tells you what it changed in the
thought and what stays uncertain.

You say "write". Claude shows the condensed text, you confirm, and it
writes version 0.2 of the brief with the research cited beside the
topic it limits.

Later you send `??` and get Claude's opinion in a few points, marked as
its own, with nothing written. When you are satisfied you say "approve
it". Claude names the state, approved, and proposes `/forge intent` if
you want the brief mined.

## See also

- [The brief](../about/the-brief.md): what a brief is and why it is
  rough on purpose.
- [Research a topic](research-a-topic.md): the research step the
  brief's finding uses.
- [Register a source](register-a-source.md): the ingest step the
  brief's finding uses.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
