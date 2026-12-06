---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 88efb118c188cbd8
inputs:
  - .claude/skills/pull/SKILL.md
  - scripts/forge-pull.py
  - scripts/forge-status.py
---

# Pull from the remote

`/pull` looks at the remote of the engine and of your projects, says how each repository stands against its origin, and pulls what is clean and behind. This page is for you, the user of the forge, when you want the latest engine or the latest of a project that someone else, or you on another machine, has changed. The principal (whoever's thinking is forged, here you) stays in charge: Claude looks and offers, and it never pulls or merges on its own.

## When to use it

- You want the newest engine, which is how the forge is upgraded.
- A project has an origin and you want to know whether it moved on without you.
- You want to see what waits on GitHub before you start work: open pull requests, open issues, unanswered discussions.

## The command

```
/pull [slug]
```

What the argument selects:

- Bare `/pull`: the engine and every project that has an origin.
- `/pull forge`: the engine and the forge's own project cloned beside it.
- `/pull my-project`: that one project.

## What happens

1. Claude looks at each repository in scope against its origin and reports one state per repository:
   - up to date
   - behind
   - ahead
   - diverged (both sides have commits the other lacks)
   - no upstream (the origin has no such branch)
   - unreachable
   - no origin
   - not under git

   You should now see one state line per repository, said as a fact of what was just looked at.

2. Beside each state Claude relays what waits on GitHub outside git: the open pull requests, the open issues and the discussions nobody of the repository has answered. It also relays how what GitHub ran on the origin's head ended. Where it cannot read them (no GitHub command-line tool, an origin that is not on GitHub, no login, no network), you see one line saying so and why. Nothing of this is pulled, merged, answered or fixed by `/pull`. An issue or a discussion is taken up with `/github <number>`, described in [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md). You should now see a github line, and a ci line where GitHub ran anything.

3. A repository that needs your decision stops here, with one offer, and nothing is pulled from it:
   - Unsaved changes or a diverged history: `/save` first, or a merge by hand, or `/save`, which rebases your commits onto the remote. See [Save your work](save-your-work.md); if the save meets a conflict, see [Settle a conflict](settle-a-conflict.md).
   - An origin that could not be reached: it is said with git's own reason and left, and the offer is to mend the way to the origin (network, proxy, access) and look again. The other repositories go on.

   You should now see the reason and the offer for each stopped repository.

4. For what is clean and behind, Claude pulls by fast-forward (the repository only moves forward onto the remote's commits, nothing is merged) and reports where each repository moved from and to, with the commits between. You should now see a line of the form "pulled <old> -> <new>", the old and the new last commit, and the subjects of the commits between.

5. After a pull of the engine, Claude shows the Action required lines of the releases the pull crossed. It then offers two checks for each project you keep, `/check light <slug>` and `/check project <slug>`, and runs them only on your word. Where an Action required line names a migration, it offers `/migrate <slug>` for each project of the old shape. You should now see the Action required lines and the offers. What to do next is described in [Upgrade the engine](upgrade-the-engine.md) and [Migrate a project](migrate-a-project.md).

6. After a pull of a project, Claude reports what the script printed. You should now see the same moved-from-and-to report.

## What you have afterwards

- Each clean repository that was behind stands at its origin's last commit.
- Every other repository is exactly as it was.
- You know where each repository stands against its origin and what waits on GitHub.

## If something goes wrong

Each of these stops the pull in the repository named and leaves its files as they were.

- "has unsaved changes:" followed by the list: in a bare pull the repository is skipped, and for a named slug the pull is refused with "Run scripts/forge-save.py first, then pull." Save first.
- "diverged ... nothing pulled": the local and remote histories diverged. Merge by hand, or let `/save` rebase your commits onto the remote.
- "unreachable ... nothing pulled": the origin could not be reached. The others are pulled, and at the end the run reports an error naming every repository it could not reach. Mend the way to the origin and pull again.
- "no upstream - the origin has no such branch; nothing to pull": the origin does not have your branch. This is not an error.
- "no origin - skipped": the repository has no origin. For a named slug this is an error.
- "not under git": the project is not a repository, so there is nothing to look at.
- "Pull failed in ... though its origin was reached and the branch is behind": the pull itself was refused by git, which says why above the message. Nothing is pulled.

## A worked example

You return to your machine and want the latest of one project.

```
/pull my-project
```

Claude reports that `my-project` is behind its origin, and under it a github line with one open pull request and one unanswered discussion. The repository is clean, so Claude pulls it and prints the move from the old last commit to the new one with the commit subjects between them. The pull request and the discussion are not touched. To take up the discussion you type `/github` with its number.

Had `my-project` held unsaved changes, Claude would have stopped after the first look with the offer to run `/save` first, and nothing would have been pulled.

## See also

- [Upgrade the engine](upgrade-the-engine.md): what to do after a pull of the engine.
- [Migrate a project](migrate-a-project.md): the migration a release may ask for.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue or a discussion the look lists.
- [Save your work](save-your-work.md): the save that must come first on unsaved work.
- [Settle a conflict](settle-a-conflict.md): what to do when the save of a diverged repository meets a conflict.
- [Persistence in git](../about/persistence-in-git.md): why the forge looks at the remote and offers.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
