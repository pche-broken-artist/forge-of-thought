---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 77386a3879f19bfa
inputs:
  - .claude/skills/research/SKILL.md
  - templates/research-plan.md
  - templates/research.md
  - templates/index.md
  - scripts/forge-engine.py
  - scripts/forge-cite.py
---

# Research a topic

This page shows how to get a planned, checked and indexed research
with `/research`. It is for you as the principal, the person whose
thinking is being forged, when you want the world's answer to a
question before you write it into an artefact. The research can be
quick or deep, and on one model family or on two.

## When to use it

Use it when you do not want to reinvent what the world has already
solved, and you want the answer cited and filed for later. The reasons
a research is planned before it is searched are on
[How a research is made](../about/the-research.md). What research is
for and why it stays unchanged once filed is on
[Sources and research](../about/sources-and-research.md).

Choose the depth by the weight of the question:

- Quick: one question is to be answered and cited.
- Deep: a position, a layer of the chain or a design will rest on the
  answer.

## The command

```
/research --deep <topic> <project-slug>
```

The full form is:

```
/research [--quick | --deep [--engine <name>]] <topic> [slug]
```

- `--deep` is a plan of several cards and a bundle (a folder of
  notes) `research/YYYY-MM-DD-<topic>/`. The plan and the synthesis
  are at its head, and there is one note per card per engine. A card
  is one question with its own search.
- `--deep --engine antigravity` adds a second engine of another model
  family. It reads the draft plan and answers every card on the same
  packet. What the engine is and how its independence is measured is
  on [Another model family](../about/another-model-family.md). What it
  needs on the machine is on
  [Install what the forge needs](../start/install.md).
- `--quick` is one card answered on the session model alone (the model
  Claude runs on in this conversation, the session) and filed as one
  note. It takes no `--engine`.
- Without the depth word, Claude proposes a depth with its reason, and
  you decide.
- The last word is the project slug, if it names a project of the
  forge.

## What happens

1. Claude asks what the research serves and what you already know or
   want left out. It asks one question per message, and nothing is
   searched. It reads the research and source indexes of the project
   and names the notes and sources it will build on.

   You should now see a list of the notes and sources the plan builds
   on, after your answers.

2. Claude drafts the plan. It holds:
   - the purpose
   - the perspectives
   - the assumptions, with a premortem (Claude's answer to "the
     research is done and missed the most interesting thing: what was
     it?")
   - what is left out
   - the cards

   Each card is one question, with why it matters, what would answer
   it, where to look, a disconfirming query (a search written to find
   the opposite of what is expected) and a stop rule.

   You should now see the draft plan, and, where you gave no depth, a
   proposed depth with its reason.

3. With a second engine, Claude says the models and the size of the
   run, and the engine reads the draft plan. Its additions are shown
   beside the draft, marked as the engine's.

   You should now see the engine's additions beside the draft, none
   taken into the plan on Claude's own judgement.

4. Claude walks you through the plan as a walkthrough: one item per
   message, perspectives first, then the cards, then the rest. Every
   item closes with the verdict line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`, and
   `(m)odify` is the normal verdict on a card. Nothing is searched and
   nothing is written until you confirm. On your word the bundle is
   born with its plan.

   You should now see the bundle folder with the plan at its head.

5. Claude tells you the models and the number of runs, then dispatches
   the cards. Each card is searched apart from the conversation, and
   with two engines both answer the same packet.

   You should now see one note per card per engine returning.

6. Every note is checked before it is filed:
   - It is checked against its shape.
   - It is scanned for facts of your instance.
   - Every URL it cites is opened by `python scripts/forge-cite.py <note>`.

   A note with a dead or mismatched citation goes back once. With two
   engines, how independent the two notes of each card are is measured
   by `python scripts/forge-cite.py --independence <bundle>`.

   You should now see a report per note, and for two engines a verdict
   per card on whether the second note was written from the first.

7. Claude writes the synthesis from the notes alone, with its own view
   last and apart. A second round runs only for gaps the notes name,
   and only on your word. There is no third round.

   You should now see the synthesis under the plan in the head of the
   bundle.

8. Claude makes one index entry for the bundle and remakes the ledger
   (the state file the forge builds at read time).

   You should now see the bundle in the research index of the project.

A quick research is shorter. Claude shows you its one card with the
verdict line before anything is searched. There is no plan review, no
second engine and no synthesis.

## What you have afterwards

- A bundle `research/YYYY-MM-DD-<topic>/`: the plan and the synthesis
  at its head, one note per card per engine. A quick research leaves
  one note `research/YYYY-MM-DD-<topic>.md`.
- One entry in `research/00-INDEX.md`, with the question, the answer in
  short and when to consult it.
- A report that leads with what the research says and where the
  engines differ.
- A proposed change to an artefact, if the research suggests one. It
  comes through `/forge <state>` and is never made silently.
- The run folder `tmp/research/<run>/`, kept for inspection. It is no
  source of truth.

The shape of a note, a bundle and its plan is on
[Research note and bundle](../reference/research-bundle.md).

## If something goes wrong

- An engine you named is unusable (not on PATH, not signed in, quota
  spent). Claude says so in one sentence with the script's reason, and
  the research goes on without it. The bundle records the deviation.
  It does not ask you in the middle of the run.
- An engine run fails on one card. Claude says the reason, and that
  card goes on with the session model's note alone.
- A note fails the shape check, for example a finding that rests on a
  snippet alone without saying so, a quote without its place or an
  empty search record. It goes back to its agent as a failed run and
  is not filed.
- A note still has a dead or mismatched citation after the one return.
  It is filed as it is, and the synthesis names every finding that
  rests on it as without support. A page that refused the check (a
  403, for instance) is not counted as a failure.
- The independence check marks a second engine's note as written from
  the first engine's. The note goes back once, or the synthesis says
  it is no second voice.
- The topic is too wide. Past about seven cards Claude groups them, and
  if the groups still exceed that, the topic is several researches.

## A worked example

You type:

```
/research --deep --engine antigravity <topic> my-project
```

1. Claude asks what the research serves. You answer that it feeds a
   design you are drafting, and that one approach is already excluded.
2. Claude drafts a plan of four cards. The first asks whether a
   synthesis of the field already exists and in what words the field
   speaks.
3. The second engine reads the draft and says one perspective has no
   card. It is shown beside the draft, marked as the engine's.
4. You walk through the plan: you accept the perspectives, modify
   card 2 and accept the rest. You confirm, and the bundle is born.
5. Claude says the models and eight runs, four cards on two engines,
   then dispatches.
6. The notes return and are checked. One has a dead citation and goes
   back once. The independence check finds the two notes of each card
   separate.
7. Claude writes the synthesis and indexes the bundle. The report
   opens with what the research says, then where the two engines
   differ, then a proposed change to your design through
   `/forge <state>`.

## See also

- [How a research is made](../about/the-research.md): why a research is planned before it is searched and how what it found is kept honest.
- [Another model family](../about/another-model-family.md): what the second engine is, how it is reached and how its independence is measured.
- [Research note and bundle](../reference/research-bundle.md): the shape of a note, a bundle and its plan.
- [Sources and research](../about/sources-and-research.md): what research is for and why it is immutable.
- [Install what the forge needs](../start/install.md): what a second engine needs on the machine.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
