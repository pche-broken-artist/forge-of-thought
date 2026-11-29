---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 859132d401e87e48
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

The first result is an idea of yours turned into a brief, mined into a
first intent and saved to git. This page takes you there in one
sitting. It is for a new user of the forge, who is here the principal
(the person whose thinking is being forged). Every term of the forge
is explained in one line in the [Glossary](../reference/glossary.md).

## When to use it

Use it for your first project, once the forge is installed and set up
on your machine. The first run that comes before is
[Set up the forge](setup.md).

Have an idea ready, even a rough one. To see such work before you do
it, open the
[course page of the teaching videos](https://pche-broken-artist.github.io/forge-of-thought/videos/):
every video on it is a real session (one working conversation with
Claude) of the forge.

## What you do

Start `claude` from the engine root (the folder you cloned the forge
into). The whole sitting is four commands to Claude and one act of
your own:

1. To Claude: `/new-project my-idea`
2. To Claude: `/forge intent`
3. In your own terminal, at the engine root:
   `git -C projects/my-idea init -b main`
4. To Claude: `/save my-idea`
5. To Claude, whenever you come back: `/forge my-idea`

`my-idea` is a placeholder. A slug (the project's short name) is in
lower case, with hyphens and no spaces.

## What happens

### 1. Scaffold the project

Type `/new-project my-idea`. Claude creates the folder
`projects/my-idea/` with the project's files. It asks for the kind or
the language of the project only where your words leave them open. It
also mentions once that you may add a picture, `logo.png`. The full
job is [Start a project](../use/start-a-project.md).

You should now see the folder `projects/my-idea/`, and Claude asking
you to paste or dictate the brief.

### 2. Paste the brief

The brief is your idea put together in your own words. Paste it as one
message. This invented one will do for a trial:

```
Our team answers the same questions from customers every week.
I want one place where the answers are kept and found.
It must be quick to update, or nobody will keep it current.
It should not become a second manual.
I do not know yet who should own it.
```

Claude stores the text word for word and asks whether it is finished.
Say that it is, and Claude approves it.

You should now see Claude name the brief as approved and propose
`/forge intent`. It also reminds you that the project is not under git
yet. That is a fact, not an error: step 5 changes it.

### 3. Answer the interview

Type `/forge intent`. The intent is the document that says what holds
in your idea, item by item. Claude mines the brief into the first
intent through an interview:

- It asks one question per message.
- It acknowledges your answer before it asks the next.
- It takes one theme at a time.

Until the write, what you have agreed is in the conversation only. The
full job is [Forge the intent](../use/forge-the-intent.md).

You should now see one question at the end of each message.

### 4. Write the round

When the round looks finished, Claude adds `write` to the line of
answers it offers you. Type `write`. Claude reflects the whole round
back to you, and on your yes it writes everything once. What is still
unsettled is kept in a thread (a file for one open matter).

You should now see the file `projects/my-idea/10-intent.md`, and Claude
naming what changed and what stays open.

### 5. Make the project a git repository

Open your own terminal at the engine root and type:

```
git -C projects/my-idea init -b main
```

You do this yourself, once per project. Claude writes nothing into git
itself. A remote (a copy of the repository on a server) is optional and
also yours to add.

You should now see git say that it has created an empty repository.

### 6. Save

Back in Claude, type `/save my-idea`. The save goes through these
steps:

1. Claude runs the light check, a reviewer of the conventions.
2. Claude goes through what the check found with you. The save does
   not wait on a finding you have not asked to fix.
3. Claude proposes a message for the commit, which you confirm or
   adjust.
4. The save commits and pushes.

The full job is [Save your work](../use/save-your-work.md).

You should now see the summary of the files that were committed. After
a push, Claude also says how what ran on the remote ended.

## What you have afterwards

- `projects/my-idea/00-brief.md`: your brief, approved.
- `projects/my-idea/10-intent.md`: the first intent.
- `projects/my-idea/threads/`: the matters left open, one file each.
- A git repository of its own in `projects/my-idea/`, which the engine
  does not track.

The folder `projects/forge`, if you ever hear of it, is the project of
the forge itself. A user never needs to open it.

### The other door: a project you already have

To start from a project that already lives in a repository, type
`/import-project <git-url>`, then `/forge <project-slug>`. The first
clones it into `projects/`, and the second selects it. The slug is the
name of the repository. The engine does not track the project and
cannot guess it, so you name it. The full job is
[Bring in an existing project](../use/bring-in-an-existing-project.md).

## If something goes wrong

- **`/new-project` stops.** The folder `projects/my-idea/` already
  exists, and it is never overwritten. Choose another slug.
- **The save commits nothing because there is no repository.** Claude
  says so. Do step 5, then type `/save my-idea` again.
- **The save commits nothing because git has no identity.** Git has no
  name and e-mail to sign commits with on this host. The login you
  clone with is a different thing. The usual causes and the ways out
  are in the identity step of `/setup`.
- **The save stops on a conflict.** Claude lays both sides out for you
  to decide, then saves again.
- **`/import-project` stops.** A directory with the repository's name
  already exists in `projects/`.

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

Generated on 2026-11-29 for version 7.26 from the files the front-matter
names; never edited by hand.
