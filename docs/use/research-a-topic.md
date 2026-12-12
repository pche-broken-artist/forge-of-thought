---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: d2220adcaf04e72b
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
with `/research`, quick or deep, on one model family or on two. It is
for you as the principal, the person whose thinking is being forged.
The plan is made and confirmed by you before anything is searched, and
every note is checked before it is filed. Why it is built so is in
[How a research is made](../about/the-research.md).

## When to use it

Use it when you want grounding or inspiration for an artefact and do
not want to reinvent what the world has already solved.

- Choose `--quick` when one question is to be answered and cited.
- Choose `--deep` when a position, a layer of the chain or a design
  will rest on the answer.
- Add `--engine antigravity` to a deep research when you want a second
  engine of another model family to read the plan and answer every
  card. What that engine is and how it is reached is in
  [Another model family](../about/another-model-family.md); what it
  needs on the machine is in
  [Install what the forge needs](../start/install.md).

If you give no depth, Claude proposes one with its reason and you
decide.

## The command

```
/research [--quick | --deep [--engine <name>]] <topic> [slug]
```

`<topic>` is the subject in your words. `[slug]` is the project, and
it is needed only when it is not already clear from where you work.
A line you can type as it stands:

```
/research --deep --engine antigravity retry strategies for message queues my-project
```

`--quick` takes no `--engine`.

## What happens

1. **Claude asks what the plan needs.** It asks what the research
   serves and what you already know or want left out, one question per
   message. It reads the research and sources already filed and names
   the notes and sources it will build on. Nothing is searched.
   You should now see your answers reflected back and a list of the
   notes and sources the plan will rest on.

2. **Claude drafts the plan.** The plan holds:
   - the purpose
   - the perspectives
   - the assumptions, with a premortem that Claude answers and marks
     as its own
   - what is left out
   - the cards

   A card is one question answered by one kind of evidence from one
   kind of source. Each card carries why it matters, what would answer
   it, where to look, a disconfirming query and a stop rule. For a
   topic new to the project, the first card asks whether a synthesis
   already exists and in what words the field speaks. A quick research
   shows its one card with the verdict line before anything is
   searched, and goes on from step 5.
   You should now see a draft plan, or for a quick research one card.

3. **The second engine reads the draft.** This step runs only with
   `--engine`. The engine's additions to the plan are shown beside the
   draft and marked as the engine's, and Claude takes nothing of them
   into the plan by its own judgement. Claude says the models and the
   size of the run first.
   You should now see the engine's additions beside the draft, each
   marked as the engine's.

4. **You walk through the plan.** The plan is worked as a walkthrough:
   one item per message, each closing with the verdict line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`. Perspectives
   come first, then the cards, then the rest. `modify` is the normal
   verdict on a card. Nothing is written until you confirm. On your
   word the bundle is born with the plan at its head.
   You should now see the confirmed plan filed as the head of the
   bundle, `research/YYYY-MM-DD-<topic>/00-plan.md`.

5. **Claude dispatches the cards.** Before it dispatches, it tells you
   the models and the number of runs. Each card is then searched apart
   from the conversation, so that no card sees what you and Claude
   said. With a second engine, that engine answers the same card on
   the same packet. If an engine is named but unusable, Claude says so
   in one sentence with the script's reason and the research goes on
   without it. The bundle's Deviations section records it.
   You should now see the notes returning, one per card per engine.

6. **Every note is checked before it is filed.** Each note is checked
   against its shape and scanned for facts of your installation.
   Then every URL it cites is opened by:

   ```
   python scripts/forge-cite.py <note>
   ```

   A note with a dead or mismatched citation goes back to its agent
   once. A note that comes back still failing is filed as it is, and
   the synthesis names every finding that rests on it as without
   support. With two engines, how independent the two notes of each
   card are is measured by:

   ```
   python scripts/forge-cite.py --independence <bundle>
   ```

   A note it marks as written from the other engine's goes back to its
   agent, or the synthesis says it is no second voice.
   You should now see each note filed and, with two engines, an
   independence verdict per card.

7. **Claude writes the synthesis.** It makes the synthesis from the
   notes alone, with the independence of each card stated and Claude's
   own view last and apart. A second round is run only for gaps the
   notes name, on your word.
   You should now see the synthesis under the plan in `00-plan.md`.

8. **Claude files the index entry.** The bundle gets one entry in
   `research/00-INDEX.md`, with its question, a short answer and when
   to consult it. Claude then remakes the ledger, the file that
   records the state of every document of the project.
   You should now see the new entry in the index.

9. **Claude reports.** The report leads with what the research says
   and where the engines differ. What it suggests for an artefact is
   proposed through `/forge <state>`, never made silently.
   You should now see the report and, if it suggests a change, a
   proposal for you to judge.

## What you have afterwards

- A bundle `research/YYYY-MM-DD-<topic>/` with the plan and the
  synthesis in `00-plan.md` at its head, and one note per card per
  engine named `<card>.<engine>.md`. A quick research is one note,
  `research/YYYY-MM-DD-<topic>.md`.
- One entry in `research/00-INDEX.md`.
- A remade ledger.
- A run folder `tmp/research/<run>/` kept for inspection. It is no
  source of truth.

The bundle is immutable once the synthesis is filed. The shape of a
note, a bundle and its plan is in
[Research note and bundle](../reference/research-bundle.md). Why
research is immutable is in
[Sources and research](../about/sources-and-research.md).

## If something goes wrong

- **An engine is named but cannot be used.** Claude says so in one
  sentence with the script's reason, and the research goes on without
  that engine. The Deviations of the bundle record it.
- **A second engine's run fails for one card.** Claude says the reason
  and the card goes on with the note of the first engine alone.
  The Deviations record it.
- **A note fails its shape check.** It goes back to its agent as a
  failed run and is not filed.
- **A citation is dead or mismatched.** The note goes back once with
  the report. If it still fails, it is filed as it is and the
  synthesis marks the findings that rest on it as without support.
- **A second engine's note is marked as written from the first's.**
  It goes back once, or the synthesis says it is no second voice.

## A worked example

You want to know how others handle retries in a queue, before you
write a design.

```
/research --deep retry strategies for message queues my-project
```

1. Claude asks what the research serves. You answer that a design
   will rest on it and that you want vendor comparisons left out. It
   names two notes it will build on.
2. It drafts a plan of four cards. The first asks whether a synthesis
   of retry strategies already exists and in what words the field
   speaks.
3. You walk through the plan. You modify card three to name the kind
   of source you trust, and reject one card as out of scope.
4. You confirm. The bundle
   `research/YYYY-MM-DD-retry-strategies/00-plan.md` is born.
5. Claude says the models and the number of runs, and dispatches.
   Three notes return, each checked and each URL opened.
6. Claude writes the synthesis, files one index entry and reports. It
   proposes a change to the design through `/forge <state>`, and you
   judge it there.

## See also

- [How a research is made](../about/the-research.md): why a research
  is planned before it is searched and how what it found is kept
  honest.
- [Another model family](../about/another-model-family.md): what the
  second engine is, how it is reached and how its independence is
  measured.
- [Research note and bundle](../reference/research-bundle.md): the
  shape of a note, a bundle and its plan.
- [Sources and research](../about/sources-and-research.md): what
  research is for and why it is immutable.
- [Install what the forge needs](../start/install.md): what a second
  engine needs on the machine.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
