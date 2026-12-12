---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: b16acd2a8e7ee143
inputs:
  - projects/forge/recipes/readme.md#Instructions
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
  - .claude/skills/new-project/SKILL.md
  - .claude/skills/forge/states/brief.md#Course
  - .claude/skills/forge/states/intent.md#Course
  - .claude/skills/walkthrough/SKILL.md#The elicitation interview
  - .claude/skills/walkthrough/SKILL.md#From verdicts to the write
  - .claude/skills/save/SKILL.md
  - .claude/skills/import-project/SKILL.md
---

# Get a first result

A first result is one sitting that takes you from nothing to a saved
intent: a new project, its brief approved, its first intent written
and the whole committed to git. This page is for you, the principal
(the person whose thinking is forged), once the forge is set up on
your machine. Every act you do outside Claude is a step of its own.
Every term of the forge used here has one line in the
[Glossary](../reference/glossary.md).

## When to use it

Use it when you have an idea and no project for it yet. Before it, the
first run on your machine must be done: see
[Set up the forge](setup.md). Start `claude` from the engine root.

If you already have a project in a git repository, take the other
door instead:

```
/import-project <git-url>
/forge <project-slug>
```

The first command clones the project into `projects/`, on your word,
and writes nothing into it. The slug is the name of the repository.
The second command selects the project before any work. Claude needs
the project named first. The reason is that the engine does not track
the project and cannot guess it. The full job is
[Bring in an existing project](../use/bring-in-an-existing-project.md).

To see this sitting before you do it, watch the teaching videos at
the course page,
https://pche-broken-artist.github.io/forge-of-thought/videos/, where
it is shown on real work. Every video there is a real run of the
forge, nothing staged.

## The command

```
/new-project my-idea
```

`my-idea` is a placeholder: use your own slug, in lowercase, with
hyphens and no spaces.

## What happens

1. **You scaffold the project.** You type `/new-project my-idea`.
   Claude creates `projects/my-idea/` from the templates: the folders
   `sources/`, `reviews/`, `challenges/`, `research/` and `threads/`,
   the project file `project.md`, `decisions.md` and the recipes of
   the project's README and release notes. It writes files only and
   never touches git. Where your words leave it open, it asks the
   language of the project's documents.
   You should now see Claude asking you to paste or dictate the brief.

2. **You paste the brief and say it is finished.** The brief is the
   text of your idea that the project starts from. Paste it whole;
   the worked example below shows the shape. Claude stores it verbatim
   as `00-brief.md` with its history companion and asks whether the
   text is finished. You say it is, and Claude approves the brief at
   once. It never approves without your explicit word.
   You should now see Claude naming the brief's state, proposing
   `/forge intent` and reminding you that the project is not under git
   until you initialise its repository.

3. **You forge the intent.** You type `/forge intent`. The intent is
   the document that says what holds for the project; the brief is
   mined into the first one. Claude runs an interview: one question
   per message, your answer acknowledged before the next question.
   Your answers are carried in the conversation and nothing is written
   yet. When the round looks finished, you type `write`. Claude
   reflects the whole round back and, on your yes, writes everything
   as one round.
   You should now see `10-intent.md` in the project, with its history
   companion, and Claude naming what changed and what stays open.

4. **You put the project under git, in your own terminal.** At the
   engine root, outside Claude, you type:

   ```
   git -C projects/my-idea init -b main
   ```

   This is a one-off act that Claude does not run: it writes nothing
   into git itself. A remote is optional; add one if you want it.
   You should now see git's own confirmation in your terminal.

5. **You save.** In Claude, you type `/save`. Claude runs the light
   check of conformance and settles its report with you. The save
   never waits on a finding you have not asked to fix. Claude drafts a
   commit message from what the round recorded and proposes it; you
   confirm or adjust it. Then it commits and pushes. After a push it
   says how the runs on the remote ended.
   You should now see the commit's file summary, as the save script
   prints it.

Until step 4, Claude says the project is "not under git". That is a
fact about the project, not an error.

## What you have afterwards

- `projects/my-idea/` as a git repository of its own, which the
  engine does not track.
- An approved brief, `00-brief.md`.
- The first intent, `10-intent.md`, with its history companion and
  its `threads/` for what is still being worked.
- One commit holding all of it, pushed where you added a remote.

From here, the full jobs are
[Start a project](../use/start-a-project.md),
[Forge the intent](../use/forge-the-intent.md) and
[Save your work](../use/save-your-work.md).

## If something goes wrong

- **`/new-project` stops at once.** The folder `projects/my-idea/`
  already exists. Claude never overwrites it: choose another slug.
- **`/save` commits nothing.** The save names its cause. Either there
  is no repository yet: do step 4 and save again. Or git has no
  identity on this machine, that is, no name and e-mail to sign
  commits with. The login that cloned a repository is a different
  thing. Nothing is committed until git resolves an identity; the
  ways out are in [Set up the forge](setup.md).
- **A rebase stands in conflict after a save.** Claude leaves it
  standing and lays both sides out for you to decide, then saves
  again.
- **You stop the interview before `write`.** What was agreed only in
  the conversation is nowhere yet. Say `write` before you stop.

## A worked example

A brief of the kind you might paste at step 2, invented for the
shape:

```
Our team decides things in meetings and nobody can find them later.
I want one place where every decision is written with its reason.
It must cost less than ten minutes a week to keep.
Whoever joins the team should read it in an afternoon.
I am not sure yet whether it lives in the wiki or in the code.
```

At step 3 the interview works from this text. Whatever stays
unsettled at the end of the round is kept in a thread of the intent.

## See also

- [Set up the forge](setup.md): the first run that comes before.
- [Start a project](../use/start-a-project.md): the full job of
  starting a project.
- [Bring in an existing project](../use/bring-in-an-existing-project.md):
  a project you already have, cloned into `projects/`.
- [Forge the intent](../use/forge-the-intent.md): the full job of
  iterating the intent.
- [Save your work](../use/save-your-work.md): what a save does and
  asks.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
