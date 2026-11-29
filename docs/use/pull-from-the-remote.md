---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: a918825730e5119a
inputs:
  - .claude/skills/pull/SKILL.md
  - scripts/forge-pull.py
  - scripts/forge-status.py
---

# Pull from the remote

`/pull` looks at the remote of the engine and of your projects, says
where each repository stands against it, and brings in what is clean and
behind. It is for you, the principal (the person whose thinking is
forged), when you want the latest engine or the latest of a project
that has an origin (the remote repository it was cloned from). The
forge never pulls or merges on its own: it looks, offers, and pulls only
on your command.

## When to use it

- You want a newer engine, which is how the engine is upgraded.
- A project is kept on a remote and someone else may have added to it.
- You want to know what waits on GitHub before you start work.

## The command

```
/pull [slug]
```

- Bare `/pull`: the engine and every project that has an origin.
- `/pull forge`: the engine and the forge's own project cloned beside it.
- `/pull my-project`: that one project (replace the placeholder with
  the slug of one of yours).

## What happens

1. Claude looks at each repository in scope against its origin and
   says the state as a fact. You should now see one of these for each
   repository:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream (the origin has no such branch)
   - unreachable (with git's own reason)
   - no origin
   - not under git

   Beside it you see what waits on GitHub outside git: the open pull
   requests, the open issues and the discussions nobody has answered,
   one line each. You also see how what GitHub ran on the origin's
   latest commit ended: passing, failing or running, and for a failure
   the job, the step it stopped at and what says why. Where this cannot
   be read (no GitHub tool, an origin that is not GitHub, no login, no
   network), you see one line saying that and why. Nothing of it is
   pulled, merged, answered or fixed here. An issue or a discussion is
   taken up by `/github <number>` (see
   [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)).

2. A repository that cannot be pulled stops here with one offer, and
   nothing is pulled from it. You should now see the reason and the
   offer:
   - Unsaved changes: save first (see [Save your work](save-your-work.md)).
   - A diverged history: save, which rebases your commits onto the
     remote, or merge by hand. If the save meets a conflict, see
     [Settle a conflict](settle-a-conflict.md).
   - An origin that could not be reached: the reason is said as git
     gave it, the repository is left, and the other repositories go
     on. The offer is to mend git's way to the origin (network, proxy,
     access) and look again.

3. For what is clean and behind, the pull moves it forward without
   creating a merge. You should now see, for each repository, where it
   moved from and to (a short hash and subject before and after) and
   the subjects of the commits between.

4. After a pull of the engine, Claude reads the release notes and shows
   the Action required lines of every release the pull crossed. You
   should now see those lines, and the offer of two checks per project
   you keep: `/check light <slug>` and `/check project <slug>`. They
   run only on your word. Where an Action required line names a
   migration, Claude also offers `/migrate <slug>` for each project of
   the old shape (see [Migrate a project](migrate-a-project.md)). What
   to do after an engine pull is on
   [Upgrade the engine](upgrade-the-engine.md).

5. After a pull of a project, Claude reports what the script printed.

## What you have afterwards

Every clean repository that was behind stands at its origin's latest
commit, and you have seen where it moved from and to. Repositories that
were up to date, ahead, without upstream or without origin are
unchanged. Nothing was merged, answered or fixed on GitHub.

## If something goes wrong

- With a slug, a project without an origin is refused: "no origin -
  skipped". Bare, it is reported and skipped.
- With a slug, unsaved changes stop the pull with "Run
  scripts/forge-save.py first, then pull." Bare, the repository is
  listed with its changes and skipped.
- A diverged history stops the run with "Pull failed in <name> - local
  and remote history diverged; nothing pulled. Merge by hand, or
  scripts/forge-save.py rebases your commits onto the remote."
- An unreachable origin is said as "unreachable" with git's reason and
  "nothing pulled". The others are pulled, and the run ends with an
  error naming every repository that could not be reached: "Mend git's
  way to the origin (network, proxy, access) and pull again."
- A branch the origin does not have is said as "no upstream" and is no
  error: there is nothing to pull.
- If the pull fails though the origin was reached and the branch is
  behind, the message says "nothing pulled" and git's own explanation
  appears above it.

## A worked example

You run `/pull my-project`. Claude shows the project as behind, with one
open issue waiting on GitHub and the last run on the origin passing. The
project is clean, so the pull runs and Claude reports:

```
my-project: pulled abc1234 -> def5678
   before: abc1234 <subject of the commit you had>
   after:  def5678 <subject of the newest commit>
   commits between:
  <subject of each commit, oldest first>
```

You then decide whether to take up the open issue with `/github <number>`.

## See also

- [Upgrade the engine](upgrade-the-engine.md): what to do after a pull of the engine.
- [Migrate a project](migrate-a-project.md): the migration a release may ask for.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue or a discussion the look lists.
- [Save your work](save-your-work.md): the save that must come first on unsaved work.
- [Settle a conflict](settle-a-conflict.md): what to do when the save of a diverged repository meets a conflict.
- [Persistence in git](../about/persistence-in-git.md): why the forge looks at the remote and offers.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
