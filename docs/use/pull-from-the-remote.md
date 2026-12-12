---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 049c2ce24cfe740d
inputs:
  - .claude/skills/pull/SKILL.md
  - scripts/forge-pull.py
  - scripts/forge-status.py
---

# Pull from the remote

`/pull` looks at the remote of the engine and of your projects, says
what it sees, and brings in the changes of every repository that is
clean and behind. This page is for you, who keep the engine or a
project on GitHub and want to bring in what others have published.

## When to use it

- You want to know where a repository stands against its origin (the
  remote it was cloned from).
- You want to see what waits on GitHub: open pull requests, open
  issues and discussions nobody has answered.
- You want to bring in a new release of the engine or the work of
  others on a project.

Claude never pulls or merges on its own. It looks and offers, and
pulls only when you run `/pull`.

## The command

```
/pull [slug]
```

- Bare `/pull`: the engine and every project that has an origin.
- `/pull forge`: the engine and the forge's own project cloned beside
  it.
- `/pull my-project`: that one project.

## What happens

1. Claude looks at each repository in scope against its origin. It
   reports one state per repository, as a fact:
   - up to date
   - behind
   - ahead
   - diverged (your history and the origin's have each moved on)
   - no upstream (the origin has no such branch)
   - unreachable
   - no origin
   - not under git

   You should now see one state line for each repository.

2. Beside each state, Claude shows what waits on GitHub outside git:
   the open pull requests, the open issues and the discussions nobody
   has answered. It also shows how what GitHub ran on the origin's
   head ended. Where it cannot read any of this, it says so in one
   line with the reason. Nothing of it is pulled, merged, answered or
   fixed here. To take up an issue, a discussion or a pull request,
   you run `/github <number>` (see
   [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)).

   You should now see a GitHub line under the state, or one line
   saying why it could not be read.

3. Claude stops at the repositories it must not pull into, and the
   others go on:
   - A repository with unsaved changes or a diverged history stops
     with one offer and nothing pulled. The offer is `/save` first, or
     a merge by hand, or `/save`, which rebases your commits onto the
     remote. See [Save your work](save-your-work.md).
   - A repository whose origin could not be reached is named with
     git's own reason and left. Mend the way to the origin (network,
     proxy, access) and look again.

   You should now see, for each stopped repository, the reason and its
   one offer.

4. For each repository that is clean and behind, the pull script
   fast-forwards it. It reports where the repository moved from and to,
   and the commits between.

   You should now see "pulled" with the two positions, and the
   subjects of the commits between them.

5. Of every origin it reaches, the script also fetches every tag and
   names the new ones, so that a release tagged on GitHub reaches your
   clone. An existing tag is never moved. A tag the origin has
   elsewhere is said with git's reason and left.

   You should now see a "tags fetched" line where there were new tags.

6. After a pull of the engine, Claude shows the Action required lines
   of the releases the pull crossed. It then offers two checks for each
   of your projects, `/check light <slug>` and `/check project <slug>`,
   and runs them only on your word. Where an Action required line names
   a migration, it offers `/migrate <slug>` for each project of the old
   shape. See [Upgrade the engine](upgrade-the-engine.md) and
   [Migrate a project](migrate-a-project.md).

   You should now see the Action required lines, followed by the
   offers.

## What you have afterwards

- Every clean repository that was behind stands at its origin's
  newest commit.
- New tags of the origin are in your clone.
- Repositories with unsaved or diverged work are unchanged, each with
  its offer.
- Nothing is merged, answered or fixed on GitHub's side of the look.

## If something goes wrong

- **"has unsaved changes"**: the repository is skipped when you ran
  `/pull` bare, and refused when you named it. Run `/save` first, then
  pull.
- **"diverged"**: nothing is pulled, and the run stops with "local and
  remote history diverged". Merge by hand, or run `/save`, which
  rebases your commits onto the remote. If the save meets a conflict,
  see [Settle a conflict](settle-a-conflict.md).
- **"unreachable"**: the origin could not be reached. The repository is
  named with git's reason and nothing is pulled there, while the others
  are pulled as if it were not there. The run ends with an error naming
  every repository it could not reach. Mend git's way to the origin
  (network, proxy, access) and pull again.
- **"no origin - skipped"**: the repository has no origin. A bare
  `/pull` skips it, and a named one is refused.
- **"no upstream"**: the origin has no such branch, so there is nothing
  to pull. This is no error.
- **"Pull failed ... though its origin was reached"**: the repository
  was behind and clean, but the fast-forward did not go through. The
  message says "nothing pulled", and git says why above it.
- **"tags not all fetched"**: a tag the origin has elsewhere was left,
  with git's reason. The pull itself is not undone.
- **The GitHub line says it could not read**: gh (GitHub's command-line
  tool) is missing or not logged in, the origin is not GitHub, or there
  is no network. The state against the origin is still reported.

## A worked example

You keep a project `my-project` with an origin, and a colleague has
published new commits.

You type:

```
/pull my-project
```

Claude reports the project as behind, with its clean state, and lists
one open pull request and one unanswered discussion under the GitHub
line. It runs the pull script, which prints that `my-project` was
pulled from one commit to another and lists the three commits between
them. No tag is new. Claude then closes with the two numbers of the
waiting items and says that `/github <number>` takes either up. You
decide whether to do so.

## See also

- [Upgrade the engine](upgrade-the-engine.md): what to do after a pull of the engine.
- [Migrate a project](migrate-a-project.md): the migration a release may ask for.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue, a discussion or a pull request the look lists.
- [Save your work](save-your-work.md): the save that must come first on unsaved work.
- [Settle a conflict](settle-a-conflict.md): what to do when the save of a diverged repository meets a conflict.
- [Persistence in git](../about/persistence-in-git.md): why the forge looks at the remote and offers.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
