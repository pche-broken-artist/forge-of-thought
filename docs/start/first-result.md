---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 2cd220d937119eb9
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
intent, saved to git, made in one sitting. This page is for you, the
principal (the person whose thinking is being forged), when the forge
is set up and you want to go from nothing to a saved intent. Each
act outside Claude is a step of its own and is marked as such. Every
term used here has one line in the [Glossary](../reference/glossary.md).

## When to use it

Use it the first time you work with the forge, or whenever you start a
new idea from scratch. You need a finished first run of the forge on
this machine; see [Set up the forge](setup.md).

Every teaching video is a real session of the forge. This sitting is
shown on real work on the course page:
https://pche-broken-artist.github.io/forge-of-thought/videos/

If your project already lives in a git repository of its own, take the
other door instead of starting one:

```
/import-project <git-url>
/forge <project-slug>
```

`/import-project` clones the repository into `projects/`. The slug is
the repository's name. Then select the project with
`/forge <project-slug>` before any work. The forge does not track your
project and cannot guess it, so you name it.

## What you do

Start `claude` at the engine root (the folder of the forge you cloned)
and type these in order. The third line is typed in your own terminal,
not to Claude.

```
/new-project my-idea
/forge intent
git -C projects/my-idea init -b main
/save
```

`my-idea` is a placeholder slug: use your own, lowercase, with hyphens
and no spaces.

```mermaid
flowchart LR
    N["/new-project my-idea"] --> B["paste the brief, say it is finished"]
    B --> I["/forge intent, then write"]
    I --> G["git init in your own terminal"]
    G --> S["/save"]
```

## What happens

1. **Scaffold the project.** Type `/new-project my-idea`. Claude
   creates the folder `projects/my-idea/` with its files: the project
   file, the indexes of sources and research, the decisions file, the
   recipes and empty folders for reviews, challenges and threads. The
   project's language is English unless you name another; Claude asks
   when your words leave it open. It does not touch git.
   You should now see the folder `projects/my-idea/` and a request to
   paste or dictate your brief.

2. **Give the brief.** The brief is your idea as you put it together,
   in your own words. Paste it whole. A brief can be as short as this
   generic sample:

   ```
   Our team loses a week every time someone new joins.
   Knowledge sits in people's heads and in old chat threads.
   I want a way for a newcomer to be productive in two days.
   It must not add work for the people already on the team.
   I do not yet know whether this is a tool, a habit or both.
   ```

   Claude stores the text verbatim in `00-brief.md` and asks whether
   it is finished. Say that it is: the brief is approved at once.
   Approval happens only on your explicit word.
   You should now see the brief named as approved and `/forge intent`
   proposed as the next step, with a reminder that the project is not
   under git until you initialise its repository.

3. **Forge the first intent.** Type `/forge intent`. The intent is the
   trunk of the chain: what is to be achieved and why, as items with
   stable IDs. With no intent yet, Claude mines your brief into the
   first one through an interview. It asks one question per message
   and acknowledges your answer before it asks the next. It works one
   theme at a time. Nothing is written while you answer: everything
   agreed is carried in the conversation and is nowhere yet. When the
   round looks finished, type `write`. Claude reflects the whole round
   back, and on your yes it writes everything as one round.
   You should now see `10-intent.md` in the project, and Claude naming
   what changed and what stays open. Whatever remains unsettled is
   saved into a thread (a matter set aside to be taken up later).

4. **Put the project under git.** In your own terminal, at the engine
   root, type `git -C projects/my-idea init -b main`. This is a
   one-off act that Claude does not run: Claude writes nothing into
   git itself. Adding a remote is optional and also yours. Until this
   step the project is "not under git", and that is a fact about the
   project, not an error.
   You should now see that the next save no longer names the project
   as "not under git".

5. **Save.** Type `/save`. Claude runs the light check and settles its
   report with you. A save never waits on a finding you have not asked
   to fix. Claude then drafts a commit message from the records of the
   round and proposes it; you confirm or adjust it. It commits and
   pushes. After a push it says how the runs on the remote ended.
   You should now see the commit's file summary in the report.

## What you have afterwards

- A project folder `projects/my-idea/` that is a git repository of its
  own.
- An approved brief, `00-brief.md`.
- A first intent, `10-intent.md`, with its history beside it.
- Threads for whatever you did not settle, to be taken up at the next
  `/forge intent`.

## If something goes wrong

- **The folder already exists.** `/new-project` stops and reports. It
  never overwrites a project. Choose another slug. `/import-project`
  stops and reports in the same way.
- **The save commits nothing.** A save that commits nothing names its
  cause. There are two causes:
  - no repository: the project is "not under git". The save names it
    in its report and otherwise leaves it alone. Do step 4 and save
    again.
  - no git identity for the host: git has no name and e-mail to sign
    commits on this machine. The login that cloned a repository is a
    different thing. The save commits nothing until git resolves an
    identity. The ways out are in the identity step of
    [Set up the forge](setup.md).
- **The reflected round is not what you meant.** Before the write
  Claude reflects the whole round back and writes only on your yes.
  Say what is wrong instead of yes.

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

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
