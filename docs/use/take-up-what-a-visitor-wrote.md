---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: a4a5715f5efcdefe
inputs:
  - .claude/skills/github/SKILL.md
  - scripts/forge-github.py
  - projects/forge/10-intent.md#POS.2060
---

# Take up what a visitor wrote on GitHub

This page shows how to read an issue or a discussion that someone wrote
on a repository on GitHub, register it as a source, open a thread from
it and answer it, all with the command `/github`. It is for the
principal (the person whose thinking is forged) and for anyone who
extends the forge. The command works on one item of one repository: the
engine's, or with a slug that project's.

## When to use it

Use it when someone has written an issue or started a discussion on the
repository of the engine or of one of your projects, and you want it
read, kept, set aside as a matter to work or answered. Use it bare to
see what is waiting.

## The command

Bare, to see what waits:

```
/github
```

With the number of an issue or a discussion:

```
/github <number>
```

With the number and the slug of a project, when the repository is that
project's and not the engine's:

```
/github <number> <slug>
```

Claude runs the scripts for you. The one it reads and posts with is
`scripts/forge-github.py`; what it refuses and needs is listed in
[Scripts](../reference/scripts.md).

## What happens

Bare, Claude says what waits, as the status script prints it
(`python scripts/forge-status.py [slug] --remote`, the lines that begin
with `github:`). Nothing is written. The map lists the same, see
[See where a project stands](see-where-a-project-stands.md).

You should now see the lines of what waits, and no file changed.

With a number, the steps run one after another. Every step after the
reading waits for your word alone.

1. Claude reads the item with its comments:
   `python scripts/forge-github.py read <number> [--project <slug>]`.
   It says in a few sentences what the item asks and who wrote it, and
   it raises anything that does not fit. Nothing is written.
   You should now see a short statement of what the item asks and who
   asked it.

2. When you say so, the source is made. The script writes the file
   `sources/github-issues/<kind>-<number>-<short-slug>.md` in the
   growing bundle of the project the repository belongs to. For the
   engine that is the forge's own project, which therefore must be
   cloned beside the engine. The file is registered as `/ingest`
   registers a file of a growing bundle, see
   [Register a source](register-a-source.md). The file holds the item
   as it stood that day. What is said on GitHub later is read from
   GitHub again and is never written into it.
   You should now see the new file in the bundle and its entry in the
   bundle's index.

3. When you say so, a thread is opened through `/thread`, with the path
   of that file as its origin. A thread is one matter set aside to be
   taken up later, see [Set a matter aside as a
   thread](set-a-matter-aside.md).
   You should now see a new thread whose origin is the file.

4. When you say so, a reply is posted. Claude drafts it in the language
   of the item and shows it whole. On your word the text is written to
   a file in the engine's `tmp/` folder and posted:
   `python scripts/forge-github.py reply <number> -F <file> [--project <slug>]`.
   One reply takes one word. A reply that says what the forge did, such
   as a thread opened or a fix on the main branch, is posted after that
   is done and saved.
   You should now see the address of the comment that the script
   prints, and Claude says it to you.

## What you have afterwards

- A source file in `sources/github-issues/` that records the item as it
  was on the day it was read, if you asked for it.
- A thread that points to that file, if you asked for it.
- One comment on GitHub, if you asked for it, posted under the login
  that GitHub's tool is signed in with.

Nothing else changes on GitHub. The script edits, closes, deletes and
merges nothing. Closing an issue is yours to do on GitHub, and a pull
request is merged with git. For what the forge reads and posts and why
it goes no further, see [What the forge reads on GitHub, and what it
posts](../about/what-the-forge-reads-on-github.md).

## If something goes wrong

The script stops, prints the reason after `forge-github:`, and writes
or posts nothing. It stops for these reasons:

- The project does not exist.
- The origin of the repository is not on GitHub.
- The number is neither an issue nor a discussion of that repository. A
  pull request is among these: it is not read.
- `gh`, GitHub's command-line tool, is missing or not signed in. The
  script then prints what `gh` itself said.
- The file for the source already exists, or its directory does not.
  Nothing is overwritten.
- The text file of a reply does not exist, is not UTF-8 or is empty.
- A comment carries more replies than one request returns. The script
  writes no file rather than a file that is cut.

To see where a reply would go before it is posted, and under which
login, add `--dry-run` to the `reply` command. It prints that and the
text and posts nothing.

## A worked example

You are told that a discussion or an issue is waiting, and you give
Claude its number.

```
/github <number>
```

Claude reads it and says that, for instance, the visitor asks for a
change and who the visitor is. You answer "register it". The script
makes `sources/github-issues/<kind>-<number>-<short-slug>.md` and the
file is registered in the bundle. You answer "open a thread". Claude
opens one through `/thread` with the path of that file as its origin.
Later the matter is done and saved. You ask for a reply: Claude drafts
it in the language of the item, shows it whole, and you say "post it".
The script runs

```
python scripts/forge-github.py reply <number> -F tmp/reply-<number>.md
```

and prints the address of the comment. If the issue should be closed,
you close it on GitHub yourself.

## See also

- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): what the forge reads on GitHub, what it posts and why nothing else.
- [See where a project stands](see-where-a-project-stands.md): the map, which lists what waits.
- [Register a source](register-a-source.md): the ingest, whose growing bundle the file enters.
- [Set a matter aside as a thread](set-a-matter-aside.md): the thread opened from the file.
- [Scripts](../reference/scripts.md): `forge-github.py`, its two operations and what it refuses.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
