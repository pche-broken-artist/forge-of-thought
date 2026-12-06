---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 2407a924d65dc77a
inputs:
  - .claude/skills/github/SKILL.md
  - scripts/forge-github.py
  - projects/forge/10-intent.md#POS.2060
---

# Take up what a visitor wrote on GitHub

This page is for the principal (the person whose thinking is forged) and for anyone who extends the forge. It shows how `/github` reads one issue or discussion of a repository on GitHub, registers it as a source, opens a thread from it and answers it. The repository is the engine's, or, with a slug, that of one project.

## When to use it

- A visitor has written an issue or a discussion on the repository, and you want to read it, keep it and answer it without leaving the forge.
- You want to see what waits on GitHub before you decide what to take up.

## The command

```
/github [number] [slug]
```

Bare, `/github` says what waits, as the status script prints it (the `github:` lines of `python scripts/forge-status.py [slug] --remote`). Nothing is written.

With a number, `/github <number>` takes up that one item. Add a project slug to take up an item of that project's repository instead of the engine's.

```
/github <number> <slug>
```

## What happens

Each step after the reading runs on your word alone. Claude proposes the step and waits.

1. Claude reads the item with all its comments: `python scripts/forge-github.py read <number> [--project <slug>]`. It says in a few sentences what the item asks and who wrote it, and it raises what does not fit. Nothing is written.

   You should now see a short summary of the item and its author, and nothing changed on disk.

2. When you say so, the script makes the source file. The file is named by the kind (issue or discussion), the number and a short slug. It lands in the growing bundle `sources/github-issues/` of the project the repository belongs to. For the engine's own repository that project is the forge's own project, which must therefore be cloned beside the engine. The file is registered there as `/ingest` registers a file of a growing bundle. It holds the item as it stood that day: what is said later is read from GitHub again, never written into the file.

   You should now see the new file in the bundle and its entry in the bundle's index.

3. When you say so, Claude opens a thread through `/thread`. The origin of the thread is the path of that file.

   You should now see a new open thread that names the file as its origin.

4. When you say so, Claude drafts a reply in the language of the item and shows it whole. On your word the text is written to a file in the engine's `tmp/` and posted: `python scripts/forge-github.py reply <number> -F <file> [--project <slug>]`. Claude says the address of the comment that the script prints. One reply takes one word. A reply that says what the forge did (a thread opened, a fix on main) is posted after that is done and saved.

   You should now see the address of your comment on GitHub.

Before posting you can ask for a dry run, `--dry-run`, which prints where the text would go, under which login, and the text, and posts nothing.

## What you have afterwards

- A source file in `sources/github-issues/`, registered, if you took step 2.
- A thread opened from it, if you took step 3.
- One comment on the item, if you took step 4.

The reply is posted under the login that GitHub's command-line tool is signed in with. The forge keeps no credential of its own.

## What it never does on GitHub

It reads, and it posts one comment. It edits, closes, deletes and merges nothing. Closing an issue is yours, on GitHub. A pull request is merged with git. The script reaches no repository but one cloned here.

## If something goes wrong

The script stops with exit code 1, prints `forge-github:` and the reason, and writes or posts nothing. It refuses:

- a project that does not exist;
- an origin that is not on GitHub;
- a number that is neither an issue nor a discussion there, a pull request among them;
- whatever kept GitHub's tool from answering, in the tool's own words;
- a file for `-o` that already exists or whose directory does not exist;
- a file for `-F` that does not exist, is not UTF-8 or is empty;
- a comment that carries more replies than one request returns, since the file would be cut.

The script needs Python 3.8 or newer, git, and GitHub's command-line tool (`gh`) on the path and logged in.

## A worked example

You type:

```
/github <number>
```

Claude reads the item and says: "This is a discussion by its author, asking whether ... ; two comments follow." You answer that it should be registered. The script writes `sources/github-issues/discussion-<number>-<short-slug>.md` in the forge's own project and Claude registers it. You ask for a thread, and Claude opens one with that file as its origin. You ask for a reply. Claude shows the draft whole, you accept it, and the script posts it. Claude says the address of the comment. Closing the item, if it is to be closed, is left to you on GitHub.

## See also

- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): what the forge reads on GitHub, what it posts and why nothing else.
- [See where a project stands](see-where-a-project-stands.md): the map, which lists what waits.
- [Register a source](register-a-source.md): the ingest, whose growing bundle the file enters.
- [Set a matter aside as a thread](set-a-matter-aside.md): the thread opened from the file.
- [Scripts](../reference/scripts.md): `forge-github.py`, its two operations and what it refuses.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
