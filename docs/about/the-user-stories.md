---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: e7979a64e3e6de6c
inputs:
  - .claude/skills/forge/states/user-stories.md
  - templates/user-stories.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - templates/recipe-user-stories-export.md
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.2000
  - projects/forge/10-intent.md#POS.2010
  - projects/forge/10-intent.md#POS.2020
  - projects/forge/40-solution-design.md#SOL.0920
---

# The user stories

The user stories are an artefact of the chain: they break the
requirements into behaviour that can be seen from the outside. This
page explains what the stories are and what one story holds. It also
explains why the export the stakeholders get is a separate render
that leaves the intent out. It is written for the person who uses
the forge, the person who extends it and the person who evaluates
it.

## What it is

The user stories are the file `35-user-stories.md` of a project. In
the chain they stand below [the BRD](the-brd.md) and above
[the solution design](the-solution-design.md). They break their
parent into behaviour seen from the outside. That means what the
user or the business sees happen, and under which conditions it is
accepted.

The stories serve three readers:

- the stakeholders: they approve the stories as a whole;
- the delivery: it makes its technical analysis and builds from
  them, without an empty place;
- the testers: they write their test cases from them.

The relation to the parent is many-to-many. One item of the parent
may be served by several stories. One story may serve several
items. The solution design cites the stories, never the reverse.

```mermaid
flowchart TD
    I[10-intent.md] --> B[30-brd.md]
    B --> U[35-user-stories.md]
    I -. small change, on the principal's word .-> U
    U --> S[40-solution-design.md cites the stories]
    U --> E[the export: a render for the stakeholders]
```

## Who writes and reads it

The principal writes the stories with Claude. The principal is the
person whose thinking is being forged, and the final authority on
the content. By default the stories are handed over: Claude works
them alone from the parent and returns a proposal for the
principal's judgement.

The stakeholders, the delivery and the testers read them. What they
receive in practice is the export described below, not the file
itself.

### The export the stakeholders get

The instance (one installation of the forge) hands the stories over
as an export, pasted into a wiki or a tracker. The export is a
render: an output made for an audience from a recipe, never a source
of truth (see [Renders and recipes](renders-and-recipes.md)). It is a
render of the genre `user-stories-export`, made from the skeleton
`templates/recipe-user-stories-export.md`. The export is never the
artefact.

The export has this layout:

- the heading "User stories", a section heading and a purpose line
  in italics;
- the stories one after another, in the order of the artefact,
  without the group headings;
- each story with its sentence on a line of its own, its criteria as
  items below it, and each label on a line of its own;
- no table;
- no line wrapped, whatever its length;
- each question on one line: its ID, the question, its owner after
  an arrow, and `(blocker)` at the end where it blocks the delivery.

The export carries the BR, NFR, UC and DEP references. It leaves out
every reference to a POS item of the intent. A story whose Reference
holds only POS items has no Reference part in the export. Nothing
else of a story is reworded, shortened or added. The section heading
and the purpose line are the only parts the recipe fills with its
own words, in the render's language; the labels stay in English.

## Made from

A story has one parent, named by the principal when the stories are
asked for. There are three ways in:

- The BRD, `30-brd.md`, read with the layers above it for the
  reasons it does not carry. A story then cites the BR, NFR, UC or
  DEP item it serves. This is the usual way.
- The intent, `10-intent.md`, with its threads, where the change is
  small, the ask precise and without further impact. This happens
  only on the principal's word. A story then cites the POS item it
  serves. Whether the ask suffices is the principal's decision;
  Claude may say why it thinks it does not.
- A requirements document of someone else, registered with
  `/ingest` and cited by path. It yields stories that are
  [a work product](the-work-product.md) in `work/`, never
  `35-user-stories.md`. Each story then cites its place in the
  source.

Around the parent Claude reads the decisions, the ledger (the file
that holds the state of a project, made by a script at read time)
and the indexes of the project's resources. Sources and research are
read as the principal directs.

## What it holds

The file holds stories and nothing else. The stories have a prefix
of their own, US. Groups are plain headings without IDs, and they
are optional. The front-matter names the parent in `parent:`.

A story has this shape, in this order:

- a heading `US.NNNN — <name>`;
- a free sentence carrying who or what wants it, what happens and
  why ("..., so that..."). The form "As a... I want... so that..."
  is neither required nor forbidden;
- its acceptance criteria as bullets in the indicative, one
  behaviour each;
- then only the parts it has, under fixed English labels.

The parts after the criteria are these:

- `Edge cases`: a situation at the border of the behaviour, written
  as "situation → what happens".
- `Risks`: each with its mitigation or its consequences, never
  alone.
- `Note`: a link to an attachment or a technical analysis, with what
  lies behind it.
- `Questions`: each a TBC item with its owner and whether it blocks
  the delivery (see [Open questions](open-questions.md)).
- `Reference`: the BR, NFR, UC or DEP item the story serves, or in a
  small change the POS item.

`Reference` is the one part every story has. The reason is not
recorded. The other parts are left out where a story has nothing for
them, never left empty. The labels are in English; the content is in
the project's language.

A story is one function as the one who uses it meets it: one actor
doing or seeing one thing. Its variants by condition, its qualities
and its transitions are its acceptance criteria and edge cases,
never stories of their own. A quality that cuts across the whole is
a story of its own. A quality that concerns one function is a
criterion of its story.

Some things never stand in the stories:

- a vague word in a criterion (a word that names a quality without a
  value);
- a priority;
- an estimate;
- a technical solution;
- a section of notes, dependencies or an introduction.

The full rules of wording are the Story style
([Requirement style and Story style](../reference/requirement-style.md)).
The skeleton of the file is `templates/user-stories.md`, listed with
the other skeletons in [Templates](../reference/templates.md).

### An example

One generic story, as it stands in `35-user-stories.md`:

```markdown
### US.0010 — Reset a forgotten password
A registered customer who has forgotten the password asks for a new one from the login page, so that they can sign in again without calling support.
- The login page shows the link "Forgotten password".
- The customer receives a reset link at the registered e-mail address within 5 minutes.

**Edge cases:**
- The e-mail address is not registered → the page shows the same confirmation as for a registered address.

**Questions:**
- **TBC.0010** (owner: security officer; blocker: yes) How long does a reset link stay valid?

**Reference:** BR.0040
```

The same story as the export shows it:

```markdown
### US.0010 — Reset a forgotten password

A registered customer who has forgotten the password asks for a new one from the login page, so that they can sign in again without calling support.
- The login page shows the link "Forgotten password".
- The customer receives a reset link at the registered e-mail address within 5 minutes.

**Edge cases:**
- The e-mail address is not registered → the page shows the same confirmation as for a registered address.

**Questions:**
- TBC.0010 How long does a reset link stay valid? → security officer (blocker)

**Reference:** BR.0040
```

Had the story cited a POS item beside BR.0040, the export would show
only BR.0040. Had it cited only a POS item, the export would have no
Reference line.

## Complete when

The stories are complete when all of this holds:

- every in-scope item of the parent is served by at least one story,
  or said not to be, with the reason;
- every acceptance criterion can be tested;
- no two stories contradict each other or describe one function
  twice;
- every open question has an owner;
- no question that blocks the delivery is open.

The principal then approves the stories, as the house scheme of
versions has it. The stakeholders' approval of the whole is the
instance's act. It is recorded in the decisions where the principal
wants it kept. The reason it lies with the instance is not recorded.

## How it is found

By default the stories are handed over. Claude first goes through
what the stories must find, alone:

- the coverage of the parent;
- the behaviour of each story;
- the edge cases;
- the qualities;
- the dependencies;
- the risks;
- the references outward;
- the contradictions;
- what stays open.

Claude then returns the cut first. The cut is the name of every
story with a short description of what it covers, and the items of
the parent no story serves. Only on the cut agreed does Claude draft
the whole stories, without asking, and return the draft. The draft
is then gone through in a walkthrough: one story per message, each
with the principal's verdict. Where the parent does not suffice for
a story, the walkthrough turns into an interview on that story, one
question at a time.

Claude writes no behaviour, value, technical solution, priority or
estimate that the parent does not carry. What is missing stands as a
question with an owner, never as an assumption. An answer that
changes substance goes to the parent first, and the stories follow.

Other ways in are a parent that moved, where the pass runs on what
changed, and a wording fix, made directly. Iterating the stories
with `/forge user-stories` and making the export is the how-to
[Write user stories](../use/write-user-stories.md).

### The reviewers

The stories have no critic and no challenger persona of their own.
The reviewers already in the forge read them:

- the critic lens `clarity` reads the stories with their Story
  style;
- the critic lens `essence` compares the stories with their parent;
- a challenger persona already in the roster may be sent where the
  principal wants the substance tried;
- the check `user-stories` verifies the mechanics (see
  [Checks](../reference/checks.md)).

The check counts the coverage of the parent and never judges it. It
also verifies that every story has a Reference to an item that
exists, the shape and order of the parts with none present and
empty, the questions with an owner and their mark of blocking, the
risks with a mitigation or consequences, the notes with a link, no
vague word or conditional in a criterion, and no residue of the
skeleton.

## Why

**Why the draft is cut by function, not by condition.** A draft cut
by condition splits one function into variants. The stakeholders
read those variants as one.

**Why a change of substance goes to the parent first.** Going
through the stories answers open questions of the parent. Those
answers go up before the stories are written.

**Why a story has this shape.** The shape follows the export the
instance hands over, which the render keeps, and the principal's
word.

**Why a question is an item with an ID.** The export's shape binds
the render, not the artefact. A question without an ID could not be
cited by the item of the parent that takes its answer. It could not
be seen by the ledger either.

**Why there is no section of dependencies.** It was rejected because
the Reference carries the dependencies. A dependency is a DEP item
in the Reference, or a question.

**Why there is no persona of its own.** What a story can get wrong
mechanically is what the check finds. What a persona would hunt in
stories, the business-analyst persona already hunts in the BRD above
them. The cost is that the substance of a story is tried only by the
principal's walkthrough.

**Why the export leaves out the POS items.** The stakeholders never
see the intent.

**Why the export is a render of its own genre.** A format of the
artefact itself was the alternative. As a render, the artefact keeps
its POS references and the export changes without touching it. The
cost is one more genre (see
[Recipe genres](../reference/recipe-genres.md)).

**Why the export has no table.** A Markdown table cannot break a
line inside a cell. A paste into a wiki or a tracker would run a
story into one paragraph.

**Why no line of the export is wrapped.** The wiki or the tracker it
is pasted into may break a wrapped line where it stands.

## See also

- [Write user stories](../use/write-user-stories.md): iterating them
  with `/forge user-stories` and making the export.
- [The BRD](the-brd.md): the usual parent of the stories.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [The solution design](the-solution-design.md): the layer that
  cites the stories.
- [The work product](the-work-product.md): what stories from someone
  else's document become.
- [Renders and recipes](renders-and-recipes.md): the render, which
  the export is and the artefact is not.
- [Requirement style and Story style](../reference/requirement-style.md):
  the Story style, rule by rule.
- [Checks](../reference/checks.md): the `user-stories` check.
- [Recipe genres](../reference/recipe-genres.md): the export genre
  and its checklist.
- [Templates](../reference/templates.md): the stories' skeleton and
  the export recipe's skeleton among the templates.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
