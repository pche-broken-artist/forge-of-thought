---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 55d34f79f869df08
inputs:
  - .claude/skills/pull/SKILL.md
  - scripts/forge-pull.py
  - scripts/forge-status.py
---

# Pull from the remote

`/pull` looks at the remote of the engine and of your projects, says where each stands against it, and brings in what is clean and behind. This page is for you, the one who runs the forge (the principal, the person whose thinking is forged), when you want the latest engine or the latest of a project from its origin. Terms of the forge are explained in the [Glossary](../reference/glossary.md).

## When to use it

- You want the latest engine, for instance because a release was published.
- You work on a project from more than one machine and want what the other machine saved.
- You want to know where each repository stands against its origin, and what waits on GitHub.

Claude never pulls or merges on its own. It looks and offers; the pull runs because you typed `/pull`.

## The command

```
/pull [slug]
```

- Bare `/pull`: the engine and every project that has an origin.
- `/pull forge`: the engine and the forge's own project cloned beside it.
- `/pull <slug>`: that one project.

## What happens

1. Claude looks at each repository in scope. It reports the state against its origin as a fact, in one of these words:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream (the origin has no such branch)
   - unreachable
   - no origin
   - not under git

   You should now see one state for every repository in scope.

2. Beside the state, Claude says what waits on GitHub outside the repository:
   - the open pull requests
   - the open issues
   - the discussions nobody has answered

   It also says how what GitHub ran on the origin's head ended. Where it cannot read these, you see one line saying so and why. Nothing of this is pulled, merged, answered or fixed by `/pull`. An issue or a discussion is taken up with `/github <number>`, described in [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md). You should now see a "github" line, and a "ci" line where GitHub ran anything, under each repository that has an origin.

3. A repository that cannot go on stops here, with one offer, and nothing is pulled from it:
   - Unsaved changes: run `/save` first, described in [Save your work](save-your-work.md).
   - A diverged history: merge by hand, or run `/save`, which rebases your commits onto the remote.
   - An origin that could not be reached: Claude says git's reason and the offer is to mend git's way to the origin and look again. The other repositories go on.

   You should now see the offer next to each repository that stopped.

4. For what is clean and behind, the pull script brings the repository forward and only forward, never by a merge. It reports where each repository moved from and to, and the subjects of the commits between. You should now see "pulled" with the two hashes, a "before" and an "after" line, and the commits between.

5. Of every origin it reaches, the script also fetches every tag and names the new ones, so that a release tagged on GitHub reaches your clone. An existing tag is never moved. A tag the origin has elsewhere is said with git's reason and left. You should now see "tags fetched" with the names of any new tags.

6. After a pull of the engine, Claude reads the release notes and shows the Action required lines of every release the pull crossed. It then offers two checks on each project you keep:
   - `/check light <slug>`
   - `/check project <slug>`

   Where an Action required line names a migration, Claude offers `/migrate <slug>` for each project of the old shape. The checks and the migration run only on your word. You should now see the Action required lines, and the offers. What to do next is in [Upgrade the engine](upgrade-the-engine.md) and [Migrate a project](migrate-a-project.md).

7. After a pull of a project, Claude reports what the script printed.

## What you have afterwards

- Every repository that was clean and behind now stands at its origin's head.
- New tags of the origin are in your clone.
- Repositories that were up to date, ahead, without upstream, without origin or not under git are as they were.
- Nothing was merged, answered on GitHub or fixed.

## If something goes wrong

- **"has unsaved changes"**: the repository is not touched. Bare `/pull` skips it and goes on. `/pull <slug>` stops with "Run scripts/forge-save.py first, then pull." Run `/save`, then pull again.
- **"local and remote history diverged; nothing pulled"**: your commits and the origin's both moved. Merge by hand, or run `/save`, which rebases your commits onto the remote. If that save meets a conflict, see [Settle a conflict](settle-a-conflict.md).
- **"unreachable"**: the origin could not be reached, and nothing is pulled there. The run ends with an error naming every repository it could not reach: "Mend git's way to the origin (network, proxy, access) and pull again." The others are pulled as usual.
- **"no origin - skipped"**: the project has no origin. Bare `/pull` skips it; `/pull <slug>` fails with this message.
- **"no upstream"**: the origin has no such branch, so there is nothing to pull. This is no error.
- **"Pull failed ... though its origin was reached"**: the branch was behind and the forward move still failed. Nothing is pulled; git says why above the message.
- **"tags not all fetched"**: a tag the origin has elsewhere than your clone is left; git's reason follows.
- **No "github" line content**: where GitHub cannot be read (no `gh` tool, an origin that is not GitHub, no login, no network), one line says so. The pull itself is not affected.

## A worked example

You have the engine and one project, `my-project`, with origins. You type:

```
/pull
```

Claude reports the engine as behind and `my-project` as up to date. Under the engine it says that one issue is open and that GitHub's runs on the origin's head passed. The engine is clean, so the script moves it forward:

```
pulled a1b2c3d -> e4f5a6b
   before: a1b2c3d <subject>
   after:  e4f5a6b <subject>
   commits between:
    <subject>
    release <version>
```

It also prints "tags fetched" with the new tag. Claude reads the release notes, shows the Action required line of the release the pull crossed, and offers `/check light my-project` and `/check project my-project`. The line names no migration, so no `/migrate` is offered. You answer on the checks; nothing runs before that.

## See also

- [Upgrade the engine](upgrade-the-engine.md): what to do after a pull of the engine.
- [Migrate a project](migrate-a-project.md): the migration a release may ask for.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue or a discussion the look lists.
- [Save your work](save-your-work.md): the save that must come first on unsaved work.
- [Settle a conflict](settle-a-conflict.md): what to do when the save of a diverged repository meets a conflict.
- [Persistence in git](../about/persistence-in-git.md): why the forge looks at the remote and offers.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
