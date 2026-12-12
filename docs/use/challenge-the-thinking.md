---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 4345940a1ff69507
inputs:
  - .claude/skills/challenge/SKILL.md
  - .claude/skills/challenger-contract/SKILL.md#Output
---

# Challenge the thinking

`/challenge` has an isolated reviewer, a challenger persona, attack the
substance of your thinking and return what it finds. This page is for
the principal (the person whose thinking is being forged) who wants
that attack on an artefact, on a file or on the whole chain.

## When to use it

Run it before the next layer is first derived from the target. For the
intent, that means before the first layer below it. An accepted
challenge is still cheap to absorb at that point.

Run it again after any major shift of direction. Running it on a
near-final artefact is late but not useless.

A challenge judges the substance of the thinking, never the quality of
a document.

## The command

```
/challenge [persona] [artefact|path] [slug]
```

Bare `/challenge` lists the personas and recommends which one fits the
project's subject. The recommendation is never a gate.

With a persona, the command runs the attack:

```
/challenge cto intent my-project
```

- `persona` is one of the roster (see
  [Challenger personas](../reference/challenger-personas.md)).
- `artefact` is an artefact named as `/forge` names it, or `path` is
  any file of the project. Without either, the target is the whole
  chain.
- `slug` is the project. Claude infers it from context and asks if it
  is ambiguous.

## What happens

1. Claude makes the project's ledger first (the single record of
   state, built from the documents).
   You should now see the run start on the project you meant.
2. One isolated agent (a subagent that sees nothing of your
   conversation) attacks the substance of the target. It writes no
   file and returns its report to Claude. The report holds an overall
   read, three to seven challenges ordered by severity, what is
   strong, and the questions the agent cannot answer from the
   documents.
   You should now see Claude hold the report.
3. Claude gives each challenge its `CHL` number and files the report
   in `challenges/` under a dated name that a script completes.
   You should now see a new file in `challenges/`.
4. Claude presents it: the overall read first, then each challenge
   compressed to two or three sentences. It does not defend earlier
   drafting choices. Where it disagrees with a challenge, it says so
   separately and marks the view as its own.
   You should now see the read, the challenges and, apart from them,
   any disagreement of Claude's marked as its own.
5. Where the answer to one of the agent's open questions exists in
   your conversation but not in the documents, Claude answers it and
   flags it to you. Such a gap usually means something true is
   missing from the intent.
   You should now see those flags, if any answers existed.
6. Claude offers a walkthrough of the challenges (a list worked one
   item per message; see [Walk through a list](walk-through-a-list.md)).
   You should now see the offer. If you decline it, the challenges
   wait.

## What you have afterwards

- A report in `challenges/`, dated, with each challenge numbered.
- After a walkthrough, each challenge carries your verdict. `accept`
  means the challenge is mended through `/forge` in the artefact it
  concerns, and it is marked accepted.
- The other verdicts are those of the walkthrough.

A rejected challenge is a normal, healthy outcome. So is a challenge
that survives three rounds unresolved: park it and move on. The
challenger can be wrong; see [The challenger](../about/the-challenger.md)
for what it judges and why.

## If something goes wrong

- The project is ambiguous: Claude asks which one.
- No persona is named: you get the roster, not a run. Name one.

The owners record no other stop condition for this command.

## A worked example

You have an intent at version 0.3 and no layer below it yet.

1. You type `/challenge architect intent my-project`.
2. Claude makes the ledger and launches the agent on the intent.
3. The report comes back and Claude files it as
   `challenges/<date>-challenge-architect.md`, numbering its challenges.
4. Claude tells you the overall read, then each challenge in a few
   sentences. It adds one line of its own: "My view: the second
   challenge misses the constraint you gave me earlier."
5. You take the walkthrough. You accept one challenge, so Claude
   mends it through `/forge intent`. You reject another, and that
   is the end of it.

## See also

- [Challenger personas](../reference/challenger-personas.md): the personas of today.
- [Walk through a list](walk-through-a-list.md): settling the challenges one by one.
- [The challenger](../about/the-challenger.md): what the challenger judges and why it may be wrong.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
