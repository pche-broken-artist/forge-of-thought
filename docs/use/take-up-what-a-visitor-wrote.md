---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: e1b422c196661202
inputs:
  - .claude/skills/github/SKILL.md
  - scripts/forge-github.py
  - projects/forge/10-intent.md#POS.2060
---

# Take up what a visitor wrote on GitHub

This page is for the principal (the person whose thinking is forged) and for anyone who extends the forge. It shows how `/github` takes up one issue, discussion or pull request of a repository on GitHub: how Claude reads it, registers it as a source, opens a thread from it and answers it.

For what the forge reads on GitHub, what it posts and why nothing else, see [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

## When to use it

Use it when someone has written on GitHub to the repository of the engine, or of one of your projects, and you want to read it, keep it, think about it or answer it. The repository is the engine's. With a project slug it is that project's.

## The command

```
/github [number] [slug]
```

- Bare, `/github` says what waits, as the status script prints it on its `github:` lines. Nothing is written. The map lists the same, see [See where a project stands](see-where-a-project-stands.md).
- With a number, `/github <number>` takes up that item. Add `<slug>` to take it up in the repository of that project.

## What happens

With a number, the work goes step by step. Every step after the reading runs on your word alone.

1. **Reading.** Claude reads the item with its comments through `python scripts/forge-github.py read <number> [--project <slug>]`. It says in a few sentences what the item asks and who wrote it, and it raises anything that does not fit. Nothing is written.
   - Of a pull request the script also prints its branch, its counts of commits, files and lines, whether GitHub can merge it and how its checks ended, and its reviews.
   - It brings the commits of the pull request's head into the repository here, under a ref that is no branch. Nothing is checked out.
   - It prints whether a merge into the base as it stands here would be clean, or which files would conflict, and the two git commands that read the change.
   - Claude reads the change, and any pull request of another repository that the text names, before it says anything of either.
2. **A source, when you say so.** The script makes a source file named by the kind of the item (a pull request is written `pull-request`), its number and a short slug. The file goes into the growing bundle `sources/github-issues/` of the project the repository belongs to. A growing bundle is a set of related source files that takes new files as they come. For the engine this is the forge's own project, which must therefore be cloned beside the engine. The file is registered there as `/ingest` registers a file of a growing bundle, see [Register a source](register-a-source.md). It holds the item as it stood that day.
3. **A thread, when you say so.** Claude opens a thread through `/thread`, with the path of that file as its origin. A thread is the place where an open matter is kept, see [Set a matter aside as a thread](set-a-matter-aside.md).
4. **A reply, when you say so.** Claude drafts the reply in the language of the item and shows it whole. When you approve it, Claude posts it through `python scripts/forge-github.py reply <number> -F <file> [--project <slug>]` and says the address the script prints. One reply takes one word. A reply that says what the forge did, such as a thread opened or a fix on main, is posted after that is done and saved.

The script joins the lines of a reply before it goes out, because GitHub keeps every line break. The file you approve may therefore stay wrapped.

## What it does on GitHub

It posts one comment, under the login GitHub's tool is signed in with. It edits, closes, deletes and merges nothing. Closing an issue is yours, on GitHub. A pull request is merged with git by the integrator, see [Working together on one project](../about/working-together.md).

The same script also posts the release of the engine on GitHub. That is made by `/release` and not by this command, see [Release a version](release-a-version.md).

## What you have afterwards

- After the reading: nothing written, and Claude's account of the item.
- After step 2: a source file in the growing bundle, registered.
- After step 3: a thread whose origin is that file.
- After step 4: one comment on the item on GitHub.

## If something goes wrong

The script stops with exit code 1, the reason printed, and nothing written or posted. For a reading and a reply it refuses:

- a project that does not exist
- an origin that is not on GitHub
- a number that is no issue, discussion or pull request there
- whatever kept GitHub's tool from answering, in its own words
- a file for the source that exists already, or whose directory does not exist
- a reply file that does not exist, is not UTF-8 or is empty
- a comment with more replies, or a review with more comments, than one request returns. The script refuses and writes nothing, so that a file is never cut.

A pull request whose head could not be fetched, or a git too old to try a merge in memory, is said in a line, and the item is printed all the same.

The script needs Python 3.8 or newer, git, and GitHub's tool installed and logged in. See [Scripts](../reference/scripts.md) for the script, its three operations and what it refuses.

## A worked example

You see on the map that item `<number>` waits.

1. You type `/github <number>`. Claude reads the item and says in a few sentences what it asks and who wrote it.
2. You say: register it. The script writes `sources/github-issues/<kind>-<number>-<short-slug>.md` in the project and Claude registers it in the bundle.
3. You say: open a thread. Claude opens one through `/thread` with that file as its origin.
4. You ask for an answer. Claude shows a draft in the language of the item. You approve, and the script posts it and prints the address of the comment.

For an item of another project, type `/github <number> <slug>`.

## See also

- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): what the forge reads on GitHub, what it posts and why nothing else.
- [See where a project stands](see-where-a-project-stands.md): the map, which lists what waits.
- [Register a source](register-a-source.md): the ingest, whose growing bundle the file enters.
- [Set a matter aside as a thread](set-a-matter-aside.md): the thread opened from the file.
- [Release a version](release-a-version.md): the release, which posts the engine's release on GitHub through the same script.
- [Working together on one project](../about/working-together.md): how the integrator merges a contributor's branch with git.
- [Scripts](../reference/scripts.md): `forge-github.py`, its three operations and what it refuses.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
