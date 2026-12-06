---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 3cacce00e4406b81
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

A first result is a new project with an approved brief and a first
intent, saved in git, reached in one sitting. This page is for you,
the principal (the person whose thinking is forged), when the forge
is set up and you want to go from nothing to a saved intent. Every
act outside Claude is a step of its own here. That way you always
know who does what.

## When to use it

Use it the first time you work with the forge, or whenever you start
a new idea from nothing.

Before you start, the forge must be set up on this machine.
[Set up the forge](setup.md) is the first run that comes before.
Start `claude` from the engine root (the folder you cloned).

Every teaching video is a real session of the forge, and the course
page shows this sitting on real work:
https://pche-broken-artist.github.io/forge-of-thought/videos/.

## The command

```
/new-project my-idea
```

`my-idea` is a placeholder. Use a slug of your own, in lowercase
with hyphens and no spaces.

### If the project already exists

When the project already lives in a git repository, bring it in
instead of creating it:

```
/import-project <git-url>
/forge <project-slug>
```

`/import-project` clones the repository into `projects/` on your
word, under the repository's name. It writes nothing into the
project. It reports the commit identity git resolves for it. Then
`/forge <project-slug>` selects the project, and the slug is the
repository's name. Name the project before any work, because the
engine does not track it and cannot guess it. The full job is
[Bring in an existing project](../use/bring-in-an-existing-project.md).

## What happens

1. **Scaffold the project.** Type `/new-project my-idea`. Claude
   creates `projects/my-idea/` from the forge's templates. It holds:
   - the project file, `project.md`;
   - the folders for sources, reviews, challenges, research and
     threads;
   - the decisions file;
   - the recipes of the project's README and release notes.

   Claude asks which language the project's documents are written
   in when your words leave it open. English is the default. It
   mentions once that a `logo.png` is yours to supply if you want
   one. The command writes files only and never touches git. The
   full job is [Start a project](../use/start-a-project.md).
   You should now see Claude asking you to paste or dictate the
   brief.

2. **Give the brief.** The **brief** is your idea put together in
   your own words (see the [Glossary](../reference/glossary.md) for
   this and every other term). Paste it whole, for example the
   sample brief below. Claude stores it verbatim and asks whether
   the text is finished. Say that it is, and Claude approves it at
   once.
   You should now see Claude name the state of the brief, propose
   `/forge intent` as the next step and remind you that the project
   is not under git yet.

   "Not under git" is a fact about the project until step 4, not an
   error.

3. **Forge the intent.** Type `/forge intent`. The **intent** is
   the document the brief is worked into, and the further layers of
   a project follow from it. With no intent yet, Claude
   consolidates the brief into the first one through an interview.
   It asks one question per message. It acknowledges your answer
   before it asks the next. It works one theme at a time. Your
   answers are carried in the conversation and are not written one
   by one. Until the write, everything agreed is nowhere yet, and
   Claude says so. When the round looks finished, say `write`.
   Claude reflects the whole round back to you. On your yes it
   writes everything as one round. The full job is
   [Forge the intent](../use/forge-the-intent.md).
   You should now see Claude name what changed and what stays open.

   Whatever remains unsettled is kept in a thread (an open question
   kept in a file of its own under `threads/`).

4. **Make the project a git repository.** In your own terminal, at
   the engine root, type:

   ```
   git -C projects/my-idea init -b main
   ```

   This is a one-off act, and it is yours. Claude writes nothing
   into git itself. Add a remote afterwards if you want one. The
   remote is optional.
   You should now see git confirm that it initialised the
   repository in `projects/my-idea/`.

5. **Save.** Back in Claude, type `/save`. The save runs the light
   check on the project and lays its findings before you. It never
   waits on a finding you have not asked to fix. Claude then drafts
   a commit message from what the round changed and proposes it to
   you. On your confirmation it commits, and it pushes. After a push
   it says how what ran on the remote ended. What a save does and
   asks is described in [Save your work](../use/save-your-work.md).
   You should now see the summary of the commit's files, printed by
   the save.

### A sample brief

Five lines like these, pasted whole at step 2, are enough to begin:

```
Our team answers the same questions from new colleagues again and again.
I want a short, shared way of onboarding that people actually read.
It should take a newcomer less than a week to find their feet.
Nobody has time to write a long handbook.
I am not sure yet who should own it.
```

## What you have afterwards

- `projects/my-idea/`, a git repository of its own that the engine
  does not track.
- `00-brief.md`, the brief, approved.
- `10-intent.md`, the first intent, written once at the end of the
  interview round.
- The threads the round left open, one file each.
- One commit holding all of it, pushed where a remote exists.

You may also find `projects/forge/` beside your project. It is the
forge's own project, and you never need to open it.

## If something goes wrong

- **`/new-project` stops at once.** The slug is not lowercase with
  hyphens, or `projects/my-idea/` already exists. The command never
  overwrites a project. Choose another slug.
- **`/save` commits nothing.** The save names its cause. There are
  two usual causes:
  - No repository. The project is still "not under git", and the
    save names it and leaves it alone. Run step 4, then `/save`
    again.
  - No git identity for the host. Git has no name and e-mail to
    sign commits with on this machine. The login that cloned a
    repository is a different thing. The save commits nothing until
    git resolves one. The usual causes and the ways out are in the
    identity step of [Set up the forge](setup.md).
- **`/import-project` stops.** The directory
  `projects/<repository name>` already exists. Nothing is cloned
  over it.
- **The save stops in a conflict.** A rebase or a merge stands in
  conflict. The conflict is left standing, not aborted. Claude lays
  both sides out, you decide, and the save runs again.
  [Save your work](../use/save-your-work.md) covers it.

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
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
