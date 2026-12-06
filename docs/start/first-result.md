---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 6a3d5881df461923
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

Getting a first result means going from nothing to a saved intent in
one sitting. This page is for you, the principal (the person whose
thinking is forged), once the forge is set up. It takes you through
five steps. You make a project, you hand Claude a brief, Claude
interviews you into a first intent, you put the project under git,
and you save. Every act outside Claude is a step of its own. Terms
of the forge are explained in one line each in the
[Glossary](../reference/glossary.md).

## When to use it

Use it the first time you work with the forge, after
[Set up the forge](setup.md). Start `claude` from the engine root,
the folder you cloned.

If your project already exists as a git repository, there is another
door. Clone it with `/import-project <git-url>`. It lands in
`projects/<repository name>`. Then select it with
`/forge <project-slug>` before any work, because Claude cannot guess
it. The slug is the repository's name. That whole job is
[Bring in an existing project](../use/bring-in-an-existing-project.md).

Every teaching video is a real session of the forge, nothing staged.
The course page at
https://pche-broken-artist.github.io/forge-of-thought/videos/ shows
this sitting on real work.

## The command

```
/new-project my-idea
```

`my-idea` is a placeholder. Use your own slug, in lowercase letters
with hyphens and no spaces.

## What happens

1. **Make the project.** Type `/new-project my-idea`. Claude creates
   the folder `projects/my-idea/` and the files a project starts
   with. It writes files only and never touches git. It may ask in
   which language the project's documents are to be written. English
   is the default unless you name another.
   You should now see Claude asking you to paste or dictate the
   brief.

2. **Hand over the brief.** A brief is your idea put together in your
   own words. Paste it whole. A brief can be as short as this
   invented sample:

   ```
   Our team answers the same customer questions again and again.
   I want one place where the answers are kept and kept current.
   Anyone on the team should find an answer in under a minute.
   It must work with the tools we already use.
   I do not yet know who should own the answers.
   ```

   Claude stores the text as it came and asks whether it is
   finished. Say that it is, and Claude approves the brief at once.
   It then proposes `/forge intent` as the next step. It also says
   once that the project is not under git yet.
   You should now see `projects/my-idea/00-brief.md`, approved, and
   the proposal of `/forge intent`.

   "Not under git" is a fact about the project at this point, not an
   error. It stays true until step 4.

3. **Forge the intent.** Type `/forge intent`. The intent is the
   statement of what is wanted and why, kept as items with stable
   IDs. With no intent yet, Claude mines the brief into the first
   one through an interview. It works one theme at a time and asks
   one question per message. It acknowledges each answer before it
   asks the next question. If you send one thought in several
   messages, Claude asks nothing until your closing word.

   Nothing is written while the interview runs. Everything agreed is
   carried in the conversation, and Claude says that it is nowhere
   yet. When the round looks finished, say `write`. Claude reflects
   the whole round back to you, and on your yes it writes everything
   as one round. It ends by naming what changed and what stays open.
   You should now see `projects/my-idea/10-intent.md` with its
   history companion `projects/my-idea/10-intent.history.md` beside
   it.

4. **Put the project under git.** In your own terminal, at the engine
   root, type:

   ```
   git -C projects/my-idea init -b main
   ```

   Claude writes nothing into git itself. Initialising the
   repository is your one-off act. A remote is optional, and adding
   one is your act as well.
   You should now see that `projects/my-idea` is a git repository on
   the branch `main`.

5. **Save.** Back in Claude, type `/save`. Claude first runs the light
   check (a check of the forge's conventions) and settles its report
   with you. A save never waits on a finding you have not asked to
   fix. Claude then drafts a commit message from the records of the
   round and proposes it to you. On your word it commits and pushes.
   After a push it says how the runs on the remote ended.
   You should now see the summary of the commit's files that the
   save prints.

## What you have afterwards

You have a project in `projects/my-idea/` with an approved brief and
a first intent, committed to the project's own git repository. From
here you go on with the intent in
[Forge the intent](../use/forge-the-intent.md). The whole job of
starting a project is [Start a project](../use/start-a-project.md).
What a save does and asks is [Save your work](../use/save-your-work.md).

## If something goes wrong

- **The folder already exists.** `/new-project` stops and reports it.
  It never overwrites. Choose another slug.
- **The save commits nothing.** The save names its cause. There are
  two:
  - no repository: the project is not under git yet, so do step 4;
  - no git identity for the host: git has no name and e-mail to sign
    commits on this machine, so follow the identity step of
    [Set up the forge](setup.md).
- **The save names a project "not under git".** A project without a
  repository that has changes is named in the report and otherwise
  left alone. This is a property of the project, not a defect. Do
  step 4 and save again.
- **The ledger script fails during the light check.** The ledger is
  the forge's record of state, made from the documents when it is
  read. When its script fails, the check reads the ledger as it
  lies. The save goes on, and Claude says so.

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
