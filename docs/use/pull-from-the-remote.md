---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 7810b34678fab45e
inputs:
  - .claude/skills/pull/SKILL.md
  - scripts/forge-pull.py
  - scripts/forge-status.py
---

# Pull from the remote

`/pull` looks at the remote copy of the engine and of your projects,
says how each repository stands against it, and pulls what is clean and
behind. This page is for you, the principal (the person whose thinking
is forged), when you want the latest engine or a project that others
also work on.

The remote copy a repository was cloned from is called its origin.
Terms of the forge are in the [Glossary](../reference/glossary.md).

## When to use it

- You want the newest release of the engine.
- You want what a colleague saved to a project you share.
- You want to know whether anything is waiting on GitHub for you.

## The command

```
/pull [slug]
```

- Bare `/pull`: the engine and every project that has an origin.
- `/pull forge`: the engine and the forge's own project cloned beside it.
- `/pull my-project`: that project only.

## What happens

1. Claude looks at each repository in scope against its origin and
   reports one state for each:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream (the origin has no such branch)
   - unreachable
   - no origin
   - not under git

   You should now see one state line per repository.

   Beside the state the same look says what waits on GitHub outside
   git:
   - the open pull requests
   - the open issues
   - the discussions nobody has answered

   It also says how what GitHub ran on the origin's latest commit
   ended. Where it cannot read any of this, it prints one line saying
   so and why. Nothing of it is pulled, merged, answered or fixed by
   `/pull`. An issue or a discussion is taken up with `/github <number>`
   (see [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)).

   You should now see, under each repository with an origin, its
   GitHub line and the line for the runs, or the one line saying why
   they could not be read.

2. A repository that cannot go on stops here with one offer, and
   nothing is pulled from it.
   - Unsaved changes: Claude offers `/save` first
     (see [Save your work](save-your-work.md)).
   - A diverged history: Claude offers a merge by hand, or `/save`,
     which rebases your commits onto the remote. If the save meets a
     conflict, see [Settle a conflict](settle-a-conflict.md).
   - An origin that could not be reached: Claude says it with git's own
     reason and offers to mend git's way to the origin (network, proxy,
     access) and look again. The other repositories go on.

   You should now see, for each repository that stopped, the reason and
   the one offer.

3. For what is clean and behind, Claude runs the pull. It only
   fast-forwards, so it never creates a merge.

   You should now see, for each repository that moved, where it moved
   from and to (the commit before and the commit after) and the
   subjects of the commits between.

4. After a pull of the engine, Claude reads the release notes and shows
   the "Action required" lines of every release the pull crossed. It
   then offers two checks for each project you keep: `/check light
   <slug>` and `/check project <slug>`. They run only on your word.
   Where an "Action required" line names a migration, Claude offers
   `/migrate <slug>` for each project still of the old shape. What to do
   next is on [Upgrade the engine](upgrade-the-engine.md) and
   [Migrate a project](migrate-a-project.md).

   You should now see the Action required lines and the offers.

5. After a pull of a project, Claude reports what the script printed.

   You should now see the same from-and-to report for that project.

The forge never pulls or merges on its own. Why it looks and offers
instead is in [Persistence in git](../about/persistence-in-git.md).

## What you have afterwards

- Every clean repository that was behind stands at its origin's latest
  commit.
- Repositories that were up to date, ahead, without an origin or
  without an upstream are left as they were.
- Repositories that stopped are untouched, each with its one offer.
- Nothing on GitHub is changed.

## If something goes wrong

These are the messages the scripts print and what they mean.

- `has unsaved changes:` followed by the changed files. A bare `/pull`
  skips that repository and goes on. `/pull <slug>` stops with "Run
  scripts/forge-save.py first, then pull." Save, then pull again.
- `no origin - skipped`: the repository has no origin, so there is
  nothing to pull. With a slug this stops the run.
- `unreachable` with git's reason, then `nothing pulled`: the origin
  could not be reached. The run goes on with the others and ends with
  an error naming every repository it could not reach: "Mend git's way
  to the origin (network, proxy, access) and pull again."
- `no upstream - the origin has no such branch; nothing to pull`: no
  error, only a note.
- `Pull failed in <name> - local and remote history diverged; nothing
  pulled.`: merge by hand, or save, which rebases your commits onto the
  remote.
- `Pull failed in <name>, though its origin was reached and the branch
  is <state>; nothing pulled.`: git says why just above the message.
- `not under git`, or `inside the engine's repository`: the project has
  no repository of its own, so there is nothing to look at. In the
  second case its changes belong to the engine.
- A github line that begins "could not": no GitHub reader is installed
  or logged in, the origin is not GitHub, or there is no network. The
  state against the origin is still valid.

## A worked example

You return to a project after a colleague has saved to it.

```
/pull my-project
```

Claude reports that `my-project` is behind the origin by two commits.
Beside it the GitHub line lists one open pull request and one
unanswered discussion, and the run line says the latest commit passed.
The repository is clean, so Claude pulls it and reports:

```
my-project: pulled 1a2b3c4 -> 5d6e7f8
   before: 1a2b3c4 <subject of the old last commit>
   after:  5d6e7f8 <subject of the new last commit>
   commits between:
     <subject of the first new commit>
     <subject of the second new commit>
```

You should now see the project at the new commit. The discussion is
still unanswered. You take it up when you wish, with `/github <number>`.

## See also

- [Upgrade the engine](upgrade-the-engine.md): what to do after a pull of the engine.
- [Migrate a project](migrate-a-project.md): the migration a release may ask for.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue or a discussion the look lists.
- [Save your work](save-your-work.md): the save that must come first on unsaved work.
- [Settle a conflict](settle-a-conflict.md): what to do when the save of a diverged repository meets a conflict.
- [Persistence in git](../about/persistence-in-git.md): why the forge looks at the remote and offers.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
