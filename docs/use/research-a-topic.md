---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: c49196d2839dd876
inputs:
  - .claude/skills/research/SKILL.md
  - templates/research-plan.md
  - templates/research.md
  - templates/index.md
  - scripts/forge-engine.py
  - scripts/forge-cite.py
---

# Research a topic

This page shows how you get a planned, checked and indexed research
with `/research`, quick or deep, on one model family or two. It is
for you as the principal, the person whose thinking is being forged,
when an artefact of your chain needs grounding in what the world has
already solved.

## When to use it

Use it when a question, a position or a design should rest on sources
you can inspect, not on what Claude remembers. The quality of a
research is made by its plan, so the plan is shown and confirmed
before anything is searched.

There are two depths:

- `--quick`: one card, one question, answered on the session model
  alone and filed as one note. The session is the running
  conversation with Claude. Use it where one question is to be
  answered and cited.
- `--deep`: a plan of several cards and a bundle with a synthesis.
  Use it where a position, a layer of the chain or a design will rest
  on the answer.
- `--deep --engine antigravity`: the same, with a second engine of
  another model family, which reads the draft plan and answers every
  card on the same packet. A packet is the whole context one run
  receives.

If you give no depth, Claude proposes one with its reason, and you
decide.

## The command

```
/research --deep --engine antigravity <topic> [slug]
```

The whole form is `/research [--quick | --deep [--engine <name>]]
<topic> [slug]`. The last word is the project slug, if it names one of
your projects. `--quick` takes no `--engine`. The option `--engine`
can be repeated for a third engine.

For a quick research:

```
/research --quick <topic>
```

## What happens

1. Claude asks what the research serves and what you already know or
   want left out. It asks one question per message. It reads the
   indexes of your sources and research and names the notes and
   sources the plan will build on. You should now see a list of those
   notes and sources, and nothing has been searched.

2. Claude drafts the plan. The plan holds a purpose, the perspectives
   it is read from, the assumptions with a premortem (an answer to
   "the research is done and missed the most interesting thing: what
   was it?", marked as Claude's own), what is left out, and the cards.
   Each card is one question with why it matters, what would answer
   it, where to look, a disconfirming query (a search written to find
   the opposite of what is expected) and a stop rule. You should now
   see the draft plan.
   A quick research shows its one card with the verdict line before
   anything is searched, and goes on at step 6.

3. With a second engine, that engine reads the draft plan and says
   what it misses. Claude says the models and the size of the run
   before it starts. You should now see the engine's additions beside
   the draft, marked as the engine's. Nothing is taken into the plan
   by Claude's own judgement.

4. You walk through the plan: the perspectives first, then the cards,
   then the rest, one item per message. Each closes with the verdict
   line `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.
   `(m)odify` is the normal verdict on a card. Nothing is written
   until you confirm. On your word the bundle
   `research/YYYY-MM-DD-<topic>/` is born with its plan, as
   `00-plan.md`. You should now see that file with the status
   `draft`.

5. Claude tells you the models and the number of runs before it
   dispatches. Each card is then searched apart from the
   conversation: the run sees only its packet. With two engines, the
   cards run on both. You should now see the notes come back, one per
   card per engine.

6. Every note is checked before it is filed. Claude checks it against
   its shape and scans it for facts of your own installation. Then
   every URL it cites is opened with:

   ```
   python scripts/forge-cite.py <note>
   ```

   A note with a dead or mismatched citation is sent back once. A
   note that comes back still failing is filed as it is, and the
   synthesis names every finding that rests on it as without support.
   You should now see a count of ok, dead, unverifiable and mismatched
   links for each note.

7. With two engines, the independence of the two notes of each card
   is measured with:

   ```
   python scripts/forge-cite.py --independence <bundle>
   ```

   A second note that shares most of its sources or a third of its
   longer sentences with the first was written from it, not from the
   web. It goes back once, or the synthesis says it is no second
   voice. You should now see a verdict for each card.

8. Claude writes the synthesis from the notes alone, in the second
   part of `00-plan.md`. It states the independence per card and puts
   Claude's own view last and apart, marked as its own. You should now
   see the synthesis, and the bundle is closed as immutable. A second
   round happens only for gaps the notes name, on your word. There is
   no third.

9. Claude adds one entry for the bundle to `research/00-INDEX.md`,
   with the question, the answer in short and when to consult it, and
   remakes the ledger. You should now see the entry in the index.

## What you have afterwards

- A bundle `research/YYYY-MM-DD-<topic>/`. Its head is `00-plan.md`
  with the plan and the synthesis. Beside it stands one note per card
  per engine, named `<card>.<engine>.md`. A quick research is a
  single note `research/YYYY-MM-DD-<topic>.md`. The shape of both is
  on the page [Research note and bundle](../reference/research-bundle.md).
- One entry in the research index.
- A report in the conversation. It leads with what the research says
  and where the engines differ, not with a literature review. A
  change it suggests to an artefact is proposed through
  `/forge <state>`, never made silently.
- The run folder `tmp/research/<run>/`, kept for inspection. It is no
  source of truth.

Everything is written in English.

## If something goes wrong

- An engine you named cannot be used (not on PATH, not signed in,
  quota spent). Claude says so in one sentence with the script's
  reason, and the research goes on without it. The bundle records the
  deviation in its plan, and Claude does not stop to ask. What a
  second engine needs on the machine is on
  [Install what the forge needs](../start/install.md).
- A second engine's run fails for one card. Claude says the reason,
  and that card goes on with the session model's note alone.
- A note has a dead or mismatched citation. It goes back once. If it
  still fails, it is filed as it is and the synthesis names the
  findings that rest on it as without support.
- A second note is marked as written from the first. It goes back
  once, or the synthesis says it is no second voice.
- A link that answers 401, 403, 429, a timeout or a network error is
  reported as unverifiable. It is not counted as a failure.

## A worked example

You type:

```
/research --deep --engine antigravity how small teams keep a decision log
```

Claude asks what the research serves. You answer that it feeds the
design of a log in your own project, and that you already know one
article and want tools left out. Claude names the notes it will build
on and drafts a plan of four cards. Card 1 asks whether a synthesis of
the field already exists and in what words the field speaks. The
second engine reads the draft and says that one perspective has no
card. Its addition appears beside the draft, marked as the engine's.

You walk through the perspectives, accept the engine's addition, and
choose `(m)odify` on card 3 to narrow its question. You confirm, and
`research/2026-11-29-decision-log/00-plan.md` is born. Claude tells
you the models and that eight runs will go out. The eight notes
return, and the citation check sends one back once. The independence
measure passes for three cards and flags one, which the synthesis
calls no second voice. The synthesis follows, Claude's view last. You
read the report, which opens with what the research says and where
the two engines differ, and you decide whether to bring a change to
your intent through `/forge intent`.

## See also

- [How a research is made](../about/the-research.md): why a research is planned before it is searched and how what it found is kept honest.
- [Another model family](../about/another-model-family.md): what the second engine is, how it is reached and how its independence is measured.
- [Research note and bundle](../reference/research-bundle.md): the shape of a note, a bundle and its plan.
- [Sources and research](../about/sources-and-research.md): what research is for and why it is immutable.
- [Install what the forge needs](../start/install.md): what a second engine needs on the machine.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
