---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 6ff846e4f567bdfd
inputs:
  - .claude/skills/forge/states/intent.md
  - templates/intent.md
  - templates/thread.md
---

# Forge the intent

This page shows how you iterate the intent, the file `10-intent.md` of a project, with `/forge intent`, round by round. It is for the principal, the person whose thinking is being forged, who works the intent with Claude. A project is the folder that holds one subject's documents, and a thread is one open matter kept in its own file.

## When to use it

Use it when the project has briefs that are not yet mined into the intent. Use it also when you want to start a round from an open thread, from a new word of yours or from what the recipients sent back. The intent is never finished, so you come back to it as often as the thinking moves. What the intent holds is described in [The intent](../about/the-intent.md).

## The command

```
/forge intent my-project
```

The slug is optional where the project is already clear. Claude reads the briefs you say to mine, the decisions record, the ledger and the intent as it stands. The ledger is the state table Claude builds from the documents at read time. Claude reads the open threads together with the intent. They are files in `threads/`, one per thread.

## What happens

1. Claude finds the way in.
   - With no intent yet, the briefs are consolidated into the first one.
   - With a brief pending or partly mined, the briefs are mined whole by whole, one brief at a time.
   - With an open thread, a new word of yours or what the recipients sent back, the round starts there.
   - Briefs are offered before threads.

   You should now see Claude name where the round starts.

2. The round runs one theme at a time. Claude probes contradictions, gaps and unstated assumptions. It asks of an idea whether it is good and whether it is feasible, as two separate questions. It offers options with their trade-offs and proposes research where a thread needs outside grounding. Research runs only on your word. You decide the substance, Claude composes the wording.

   You should now see one theme in the conversation, not the whole intent at once.

3. The reality check comes last. Claude goes through it with you before any lower layer is proposed. `/challenge <persona> intent` is offered as the independent reality check, once the joint one is done. It never runs on Claude's own judgement. How it runs is in [Challenge the thinking](challenge-the-thinking.md).

   You should now see an offer of the independent check, not a run.

4. Your answers are carried in the conversation and nothing is written yet. At the round's natural end Claude reflects the round back, so that the write confirms what you meant and does not surprise you. The working methods behind this are in [The working methods](../about/working-methods.md).

   You should now see the round restated as structure, with the new wording.

5. You say `write`. Claude writes once for the whole round, as one version of the intent with its changes recorded in the history. Resolved threads move into positions or rejections and are closed. A position that is written or rewritten carries one date and no trial, count or plan. The way to it goes into the record. Claude marks every brief it touched as mined and remakes the ledger.

   You should now see Claude name the file and section it wrote.

6. The round ends with what changed and what stays open. When nothing blocks the next layer, Claude names the layers that can follow. Where the project takes no approval step, it offers the approval instead. Both are a recommendation, never a gate.

   You should now see a closing statement of what changed and what stays open.

How a thread is born, taken up and closed is told in [Set a matter aside as a thread](set-a-matter-aside.md).

## What you have afterwards

- A rewritten `10-intent.md`, coherent and with nothing said twice.
- Its history companion with the round's changes.
- Resolved threads closed, and the unsettled matters saved in threads.
- The briefs you touched marked as mined.
- A remade ledger.

## If something goes wrong

- A thread blocks the next layer: the intent is not yet complete for now. Take the thread up in a further round.
- Something is unsettled when you stop: Claude saves it into its thread before the session ends. Nothing is left only in the conversation.
- A new fact or new wording lands on text written moments ago: it belongs to the round that wrote it and is carried like any other answer.

## A worked example

You type `/forge intent my-project`. The project has one brief, mined in part, and one open thread about who the recipients are.

1. Claude offers the brief first and names the theme it would take: the essence. You answer in a few sentences.
2. Claude takes the next theme, the ground. It asks on whose word one stated fact stands, and you name a source. It also notes that two of your statements contradict each other, and you settle which one holds.
3. Claude takes the open thread. You decide the matter, and Claude proposes that it become a position.
4. Last, the reality check. Claude asks whether the idea is feasible and where the wheel already exists, and offers `/challenge <persona> intent` as the independent check.
5. Claude reflects the round back: the essence reworded, one new fact, one position taken over from the thread, one idea deferred. You say `write`.
6. Claude writes one version, closes the thread, remakes the ledger and ends: what changed is the essence, the fact and the position, and what stays open is one thread on the success criteria.

## See also

- [The intent](../about/the-intent.md): what the intent holds and why it is rewritten for coherence.
- [Set a matter aside as a thread](set-a-matter-aside.md): how a thread is born, taken up and closed with `/thread`.
- [The working methods](../about/working-methods.md): the named ways the conversation runs.
- [Challenge the thinking](challenge-the-thinking.md): running the independent reality check.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
