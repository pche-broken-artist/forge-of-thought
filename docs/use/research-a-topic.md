---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 913f01f549e55690
inputs:
  - .claude/skills/research/SKILL.md
  - templates/research-plan.md
  - templates/research.md
  - templates/index.md
  - scripts/forge-engine.py
  - scripts/forge-cite.py
---

# Research a topic

`/research` gets you a planned, checked and indexed research on a topic.
It is for you as the principal, the person whose thinking is being
forged. The research is planned and confirmed by you before anything is
searched, and every note it files has its citations opened by a script.
It runs quick or deep, and deep runs on one model family or on two.

## When to use it

- You need inspiration or grounding for an artefact and do not want to
  reinvent what the world has already solved.
- You have one question to answer and cite: use `--quick`.
- A position, a layer of the chain or a design will rest on the answer:
  use `--deep`.
- You want a second voice from another model family: add
  `--engine antigravity` to `--deep`.

## The command

```
/research --deep --engine antigravity <topic> <slug>
```

The full form is:

```
/research [--quick | --deep [--engine <name>]] <topic> [slug]
```

- `--deep` is a plan of several cards and a bundle
  `research/YYYY-MM-DD-<topic>/`. The plan and the synthesis are at its
  head, and it holds one note per card per engine.
- `--deep --engine antigravity` adds a second engine of another model
  family. It reads the draft plan and answers every card on the same
  packet, the text that is the whole context of a run. The option can
  be repeated for a third engine.
- `--quick` is one card answered on the session model alone, filed as
  one note. It takes no `--engine`.
- The last word is the project slug, when it names a project.
- Without `--quick` or `--deep`, Claude proposes the depth with its
  reason, and you decide. It proposes quick where one question is to be
  answered and cited, and deep where a position, a layer or a design
  will rest on the answer.

A card is one question answered by one kind of evidence from one kind of
source. The session is the one conversation you are having with Claude.

## What happens

1. **Claude asks what the plan needs.** It asks what the research serves
   and what you already know or want left out, one question per
   message. It reads the research and source indexes and names the notes
   and sources the plan will build on. Nothing is searched.
   You should now see the question about what the research serves,
   then the list of notes and sources it will build on.

2. **Claude drafts the plan.** The plan holds the purpose, the
   perspectives, the assumptions with a premortem, what is left out and
   the cards. Each card is one question with why it matters, what would
   answer it, where to look, a disconfirming query and a stop rule.
   For a topic new to the project, the first card asks whether a
   synthesis already exists and in what words the field speaks. A
   quick research shows its one card with the verdict line before
   anything is searched.
   You should now see the draft plan, or for `--quick` the one card.

3. **The second engine reads the draft** (only with `--engine`). Claude
   says the model and the size of the run first. The engine's additions
   to the plan are shown beside the draft and marked as the engine's.
   Claude takes nothing into the plan by its own judgement.
   You should now see the engine's additions beside the draft.

4. **A walkthrough of the plan.** A walkthrough is one item per message,
   each closed with the verdict line `(a)ccept / (m)odify / (q)uestion /
   (r)eject / (p)ark`. Perspectives come first, then the cards, then the
   rest. `(m)odify` is the normal verdict on a card. Nothing is searched
   and nothing is written until you confirm the plan. On your word the
   bundle is born with the plan as confirmed.
   You should now see the bundle's head file holding the confirmed plan.

5. **Claude dispatches the cards.** First it tells you the models and the
   number of runs. Each card is then searched apart from the
   conversation, so that nothing of it reaches the search. With two
   engines the cards go to both in parallel. If the second engine's run
   fails, it is said with the script's reason, and the card goes on with
   the session model's note alone.
   You should now see the notes returning, one per card per engine.

6. **Every note is checked before it is filed.** Three checks run:
   - The note is checked against its shape.
   - It is scanned for instance facts.
   - Every URL it cites is opened by `python scripts/forge-cite.py <note>`.

   With two engines, how independent the two notes of each card are is
   measured by `python scripts/forge-cite.py --independence <bundle>`.
   You should now see for each note a report that its citations open,
   and for two engines a verdict on independence per card.

7. **The synthesis follows.** Claude writes it from the notes alone. It
   states the independence measure per card and puts Claude's own view
   last and apart, marked as its own. A second round runs only for gaps
   the notes name, listed first and run on your word. There is no third.
   You should now see the synthesis in the bundle's head file.

8. **Index and ledger.** The bundle gets one entry in the research
   index, with its question, the answer in short and when to consult it.
   The ledger, the file that is the single source of truth for state and
   is made when read, is remade by `python scripts/forge-ledger.py <slug>`.
   You should now see one new entry for the bundle in the research
   index.

9. **Claude reports.** The report leads with what the research says and
   where the engines differ, not with a literature review.
   You should now see that report.

## What you have afterwards

- A bundle `research/YYYY-MM-DD-<topic>/` that is immutable once the
  synthesis is filed. A quick research is a single note
  `research/YYYY-MM-DD-<topic>.md` instead.
- One entry for it in the research index.
- A change to an artefact, if the research suggests one. Claude
  proposes it through `/forge <state>` and never makes it silently.
- The run folder `tmp/research/<run>/`, kept for inspection. It is no
  source of truth.

The research is written in English.

## If something goes wrong

- **A second engine is named but unusable** (not on PATH, no login,
  quota spent, an envelope that cannot be read). Claude says so in one
  sentence with the script's reason. The research goes on as without
  `--engine`, and the bundle records the deviation. It does not ask you
  in the middle of the run. What the engine needs on the machine is on
  [Install what the forge needs](../start/install.md).
- **A note fails the shape check.** It goes back as a failed run and is
  not filed. Examples are a finding resting on a snippet alone without
  saying so, a quote without its place, and an empty search record.
- **A citation is dead or mismatched.** The note goes back once with
  the report. A note that comes back still failing is filed as it is,
  and the synthesis names every finding resting on it as without
  support.
- **A note is marked as written from the other engine's.** It goes back
  once, after the other note is out of its reach. Otherwise the
  synthesis says it is no second voice.

## A worked example

You want to know how teams keep decision records, for a project
`my-project`:

```
/research --deep --engine antigravity how teams keep decision records my-project
```

1. Claude asks what the research serves. You answer that a layer of the
   chain will rest on it, and that you know the common templates already.
2. Claude drafts a plan of four cards. The first asks whether a
   synthesis of the field exists. The plan states that its return may
   rewrite the others.
3. The second engine reads the draft and suggests a perspective with no
   card. It is shown beside the draft, marked as the engine's. You
   accept it in the walkthrough and modify one card.
4. You confirm. The bundle `research/YYYY-MM-DD-decision-records/` is
   born with the plan.
5. Claude says the models and the number of runs, eight with four cards
   on two engines, and dispatches.
6. The notes return. Seven pass their checks. One cites a dead link,
   goes back once and returns clean.
7. The independence measure shows the two notes of every card as
   separate voices. Claude writes the synthesis with its own view last.
8. The bundle is indexed and the ledger is remade. The report says what
   the research found and where the two engines differ, and proposes one
   change to the intent through `/forge intent`.

## See also

- [How a research is made](../about/the-research.md): why a research is
  planned before it is searched and how what it found is kept honest.
- [Another model family](../about/another-model-family.md): what the
  second engine is, how it is reached and how its independence is
  measured.
- [Research note and bundle](../reference/research-bundle.md): the shape
  of a note, a bundle and its plan.
- [Sources and research](../about/sources-and-research.md): what
  research is for and why it is immutable.
- [Install what the forge needs](../start/install.md): what a second
  engine needs on the machine.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
