---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: b72720b0f141c8ca
inputs:
  - .claude/skills/critique/SKILL.md
  - .claude/skills/critic-contract/SKILL.md#Output
---

# Critique the documents

`/critique` runs one critic lens, an isolated agent that judges the quality of a project's documents and never their substance. This page is for you as the principal (the person whose thinking is forged) who wants that judgement and wants to know what comes back.

## When to use it

Use it when you want the documents read for quality: wording, structure, how well they hold together. It does not judge whether the thinking is right. That is the job of the challengers, and the critic is blind to substance on purpose ([The critic](../about/the-critic.md)).

Nothing runs it for you. No lens runs at a save, and every run is your word. What a release offers is said on [Release a version](release-a-version.md).

## The command

```
/critique [lens] [artefact|path] [slug]
```

A line you can type as it stands, with a placeholder slug:

```
/critique essence my-project
```

All three arguments are optional.

- With no argument, the command lists the lenses and recommends which fits the project's state. The recommendation is never a gate.
- With a lens, it runs that lens. The lenses of today are in [Critic lenses](../reference/critic-lenses.md).
- With a target, the run narrows to that target. The target is either an artefact, named as `/forge` names it, or any file of the project, given by its path. A file is read with the chain around it. Without a target, the lens reads the whole chain.
- The slug names the project. If it is left out, Claude infers it from the context and asks when it is ambiguous.

## What happens

1. Claude launches the lens as one isolated agent on the project, with the target if you gave one.
   You should now see the agent at work, with the conversation waiting for its report.
2. The agent reads the documents through its lens and returns a report. It writes no file itself. Its findings (the reviewer's results) come back unnumbered.
   You should now see the report returned to Claude.
3. Claude gives each new finding its own number and files the report in `reviews/` under a dated name. A script completes the name.
   You should now see the report filed in `reviews/`.
4. Claude presents the summary of the change since the last run: the new findings with their severity, those verified resolved, those still open, those newly obsolete, and what awaits your verdict. For the lens `essence` the distillations come first, because the findings rest on them.
   You should now see this summary in your language.
5. Claude offers a walkthrough (one item per message, each closed with the verdict line) of the open findings.
   You should now see the offer of a walkthrough.

## What you have afterwards

- A filed, immutable report in `reviews/`.
- Every new finding numbered, and known findings reported under the number they already have.
- Your verdicts, once you walk through the list: see [Walk through a list](walk-through-a-list.md). `accept` means an iteration of the artefact concerned through `/forge`. The other verdicts are the walkthrough's.

If you decline the walkthrough, the findings wait.

## If something goes wrong

- If the project is ambiguous, Claude asks which one you mean.
- No other stop condition or message is recorded for this command.

## A worked example

You have a project `my-project` and want its intent read for quality.

1. You type `/critique` and see the roster with a recommendation.
2. You type `/critique essence my-project`.
3. Claude launches the lens, files the report, and shows you the summary: the distillations, then the new findings with their severity.
4. Claude offers a walkthrough. You answer yes and settle the findings one by one. Each `accept` leads to an iteration of the artefact through `/forge`.

## See also

- [Critic lenses](../reference/critic-lenses.md): the lenses of today.
- [Walk through a list](walk-through-a-list.md): settling the findings one by one.
- [Release a version](release-a-version.md): the release, which offers the lens `essence` once.
- [The critic](../about/the-critic.md): what the critic judges and why it is blind.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
