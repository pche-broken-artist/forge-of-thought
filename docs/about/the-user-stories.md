---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 99c160e3c23c6eff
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

The user stories are an artefact of the chain that breaks the
requirements into behaviour seen from the outside, one story per
function. This page explains what the stories are, what one story
holds, how they are found and checked, and why the export the
stakeholders receive leaves the intent out. It is written for the
user who works the stories, the extender who changes the forge and
the evaluator who judges it.

## What it is

The user stories are the file `35-user-stories.md` of a project. They
stand below the [BRD](the-brd.md) and above the
[solution design](the-solution-design.md). They take their parent and
break it into behaviour seen from the outside. That is what the user
or the business sees happen, and under which conditions it is
accepted.

They serve three readers at once:

- the stakeholders, who approve the stories as a whole;
- the delivery, which makes its technical analysis and builds from
  them without an empty place;
- the testers, who write their test cases from them.

The relation to the parent is many to many. One item of the parent
may be served by several stories. One story may serve several items.
The solution design cites the stories, never the reverse.

```mermaid
flowchart TD
    BRD["BRD (30-brd.md), the usual parent"] --> US["User stories (35-user-stories.md)"]
    INT["Intent with its threads, for a small change"] -.-> US
    US --> SD["Solution design, which cites the stories"]
    US --> EXP["Export (a render of the genre user-stories-export)"]
```

The dotted line is the way in for a small change, taken only on the
principal's word.

## Who writes and reads it

The principal (whoever's thinking is being forged, the final
authority on its content) writes the stories with Claude. By default
the work is handed over: Claude works alone from the parent and
returns a proposal, which the principal then judges. The principal
decides which stories stand, their cut, the groupings, every value
and the owner of every question.

The stakeholders, the delivery and the testers read them. What they
receive is not the artefact itself but its export, described below.

### The export

The export the instance (one installation of the forge) hands over is
a [render](renders-and-recipes.md), that is a file generated from the
artefact and never edited by hand. It is made by `/render` from a
recipe of the [genre](../reference/recipe-genres.md)
`user-stories-export`, and that recipe is made from the skeleton
`templates/recipe-user-stories-export.md`. The export is a render and
never the artefact.

The layout of the export is fixed by that skeleton:

- a top heading, a second heading and a purpose line in italics, the
  second heading and the purpose line in the principal's words;
- then the stories one after another, in the order of the artefact,
  without the group headings of the artefact;
- each label on a line of its own with its items below it, and
  `**Reference:**` last with its IDs on the same line;
- no table;
- no line hard-wrapped, whatever its length;
- each question on one line: its ID, the question, `→ <owner>`, and
  `(blocker)` at the end where it blocks the delivery;
- every reference to a position of the intent (an ID with the prefix
  `POS`) left out.

A story whose Reference holds only such positions has no Reference
part in the export. Nothing of a story is reworded, shortened or
added. The front-matter, the history and the template's comments are
not carried.

## Made from

One parent, which the principal names when he asks for the stories.
The front-matter of the stories names it in `parent:`.

- **The BRD** (`30-brd.md`), the usual parent. It is read with the
  layers above it for the reasons it does not carry. A story cites the
  BR, NFR, UC or DEP it serves.
- **The intent with its threads** (`10-intent.md`, the trunk of the
  chain, where the principal's positions stand), where the change is
  small, the ask precise and without further impact, and the principal
  says so. A story then cites the position of the intent it serves.
  Whether the ask suffices is the principal's word, never Claude's.
  Claude may say why it thinks the ask does not suffice.

A requirements document written by someone else is first registered
as a source and cited by path. The stories it yields are a
[work product](the-work-product.md) in `work/`, never
`35-user-stories.md`. Each such story cites its place in the source.

Around the parent Claude reads:

- `decisions.md`;
- the ledger (the project's table of state, built from its documents
  by a script);
- the indexes of the project's resources;
- sources and research, as the principal directs.

## What it holds

The file holds stories only, under one prefix of its own, `US`. Groups
are optional plain headings without IDs. There is no section of
notes, of dependencies or of introduction. Its skeleton is
`templates/user-stories.md`, listed among the
[templates](../reference/templates.md).

A story has this shape, in this order:

- a heading `US.NNNN — <name>`;
- a free sentence carrying who or what wants it, what happens and why.
  The form "As a… I want… so that…" is neither required nor forbidden;
- its acceptance criteria as bullets in the indicative, one behaviour
  each;
- then only the parts it has, under fixed English labels:
  - `Edge cases`: each "situation → what happens";
  - `Risks`: each with its mitigation or its consequences, never alone;
  - `Note`: a link to an attachment or a technical analysis, with what
    lies behind it;
  - `Questions`: each an [open question](open-questions.md) with its
    own ID under the prefix `TBC`, its owner and its mark
    `blocker: yes` or `blocker: no`, saying whether it blocks the
    delivery;
  - `Reference`: the BR, NFR, UC or DEP the story serves, or in a
    small change the position of the intent.

`Reference` is the one part every story has. The other parts are left
out where a story has nothing for them, never left empty. A dependency
is a DEP in the Reference, or a question. The labels are English; the
content is in the project's language.

What one story is:

- One story is one function as the one who uses it meets it: one actor
  doing or seeing one thing.
- Its variants by condition, its qualities and its transitions are its
  acceptance criteria and edge cases, never stories of their own.
- The usual course is a criterion. A situation at the border of the
  behaviour (a failure, a missing datum, a change during use) is an
  edge case.
- A new story begins where another actor does something else, or the
  same actor reaches a different function.
- A quality that cuts across the whole is a story of its own. A
  quality that concerns one function is a criterion of its story.

What a story never carries:

- a vague word in a criterion, that is a word naming a quality without
  a value: a value stands there, or a question with an owner;
- a priority;
- an estimate;
- a technical solution (no component, interface, data model or detail
  of the design).

The rules of the wording, one by one, are the
[Story style](../reference/requirement-style.md) of the definition.

## Complete when

The stories are complete when all of this holds:

- every in-scope item of the parent is served by at least one story,
  or said not to be, with the reason;
- every acceptance criterion can be tested;
- no two stories contradict each other or describe one function twice;
- every open question has an owner;
- no question that blocks the delivery is open.

When that holds, Claude offers the principal's approval, as the
versioning of the forge has it. The stakeholders' approval of the
whole is the instance's act. It is recorded in `decisions.md` where
the principal wants it kept.

## How it is found

The stories are worked with `/forge user-stories`, whose steps are on
[Write user stories](../use/write-user-stories.md). Claude first says
whether the parent is stable enough to be derived from (approved, or
the principal's word). This is said, never used as a gate.

The ways in:

- **No stories yet** (the default, handed over). Claude walks the Map
  of the definition alone. It returns first the cut: the name of every
  story with a short description of what it covers, and the items of
  the parent that no story serves, named by what they say. Only on the
  cut agreed does it draft the whole stories, asking nothing. The
  draft is then walked story by story in a walkthrough (one item per
  message, each closed with the principal's verdict).
- **A story whose parent does not suffice.** The walk turns into an
  interview on that story, one question at a time.
- **A requirements document put in.** The default way runs on it, into
  `work/`.
- **A parent that moved.** The pass runs on what changed.
- **A wording fix.** It is made directly.

The Map of the definition is what the stories must find: the coverage,
the behaviour, the edge cases, the qualities, the dependencies, the
risks, the references outward, the contradictions and what stays open.
It is walked before the draft, to see what the parent does not answer,
and again at the end.

Claude writes no behaviour the parent does not carry and no value
nobody gave. What is missing stands as a question with an owner, never
as an assumption. An answer that changes substance goes to the parent
first, and the stories follow from it.

### The reviewers

The stories have no critic lens and no challenger persona of their
own. A lens, a persona and a check are each a reviewer run as a
subagent (a separate Claude agent that sees nothing of the
conversation).

- The critic lens `clarity` reads the stories against their Story
  style.
- The critic lens `essence` compares them with their parent.
- A challenger persona already in the roster may be sent where the
  principal wants the substance tried.
- The [check](../reference/checks.md) `user-stories` verifies the
  mechanics.

The check verifies:

- that every in-scope item of the parent is served or said not to be,
  counted and never judged;
- that every story has a Reference to an item that exists;
- the shape and the order of the parts, none present and empty;
- questions as `TBC` items with an owner and their mark of blocking;
- risks with a mitigation or consequences, notes with a link;
- no vague word or conditional in a criterion;
- no residue of the template.

## Why

- **Why the stories exist.** They let the stakeholders approve the
  behaviour as a whole. They also let the delivery build and the
  testers test from one text.
- **Why the draft comes after the cut.** A draft cut by condition
  splits one function into variants that the stakeholders read as
  one. Agreeing the cut first prevents that split.
- **Why substance goes to the parent first.** The walk of the stories
  answers open questions of the parent. Those answers go up before the
  stories are written.
- **Why the shape is fixed.** It is the shape of the export the
  instance hands over, kept by the render, and the principal's word.
- **Why a question has an ID.** The shape of the export binds the
  render, not the source. A question without an ID could not be cited
  by the item of the parent that takes its answer. Nor could the
  ledger see it.
- **Why there is no section of dependencies.** It was rejected, since
  the Reference carries the dependencies.
- **Why no persona of its own.** What a story can get wrong
  mechanically is what the check finds. What a persona would hunt in
  stories, the business-analyst persona already hunts in the BRD above
  them. The cost is that the substance of a story is tried only by the
  principal's walk.
- **Why the export is a render of its own genre.** It is not a format
  of the artefact. This way the artefact keeps its references to the
  intent, and the export changes without touching the artefact. The
  cost is one more genre.
- **Why the export leaves the intent out.** The stakeholders never see
  the intent.
- **Why the export has no table.** A Markdown table cannot break a
  line inside a cell. A paste into a wiki or a tracker would run a
  story into one paragraph.
- **Why no line of the export is wrapped.** The wiki or tracker it is
  pasted into may break a wrapped line where it stands.
- **Why `Reference` is the one part every story has.** The reason is
  not recorded.
- **Why the stakeholders' approval is the instance's act.** The reason
  is not recorded.

## A worked example

One generic story as it stands in `35-user-stories.md`, served from a
BRD:

```markdown
### US.0010 — Reset a forgotten password
A registered customer who has forgotten the password asks for a new
one from the sign-in page, so that the customer can sign in again
without help.
- The sign-in page shows a link "Forgot password".
- The system sends a reset link to the address of the account within
  5 minutes of the request.

**Edge cases:**
- The address entered belongs to no account → the page shows the same
  confirmation as for a known address, and nothing is sent.

**Questions:**
- **TBC.0010** (owner: security officer; blocker: yes) How long does a reset link stay valid?

**Reference:** BR.0040
```

The same story as the export shows it:

```markdown
### US.0010 — Reset a forgotten password

A registered customer who has forgotten the password asks for a new one from the sign-in page, so that the customer can sign in again without help.
- The sign-in page shows a link "Forgot password".
- The system sends a reset link to the address of the account within 5 minutes of the request.

**Edge cases:**
- The address entered belongs to no account → the page shows the same confirmation as for a known address, and nothing is sent.

**Questions:**
- TBC.0010 How long does a reset link stay valid? → security officer (blocker)

**Reference:** BR.0040
```

In the export the sentence follows a blank line, no line is wrapped,
and the question loses its brackets: its owner follows the arrow and
`(blocker)` closes it. Had the Reference also named a position of the
intent, that ID would be missing from the export. Had it named only
such positions, the export would have no Reference line for this
story.

## See also

- [Write user stories](../use/write-user-stories.md): iterating them
  with `/forge user-stories` and making the export.
- [The BRD](the-brd.md): the usual parent of the stories.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [The solution design](the-solution-design.md): the layer that cites
  the stories.
- [The work product](the-work-product.md): what stories from someone
  else's document become.
- [Renders and recipes](renders-and-recipes.md): the render, which the
  export is and the artefact is not.
- [Requirement style and Story style](../reference/requirement-style.md):
  the Story style, rule by rule.
- [Checks](../reference/checks.md): the `user-stories` check.
- [Recipe genres](../reference/recipe-genres.md): the export genre and
  its checklist.
- [Templates](../reference/templates.md): the stories' skeleton and the
  export recipe's skeleton among the templates.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
