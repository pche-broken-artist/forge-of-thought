---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 0259c781f953a68a
inputs:
  - .claude/skills/github/SKILL.md
  - scripts/forge-github.py
  - projects/forge/10-intent.md#POS.2060
---

# Take up what a visitor wrote on GitHub

This page shows how to take up one issue or discussion that a visitor
wrote in a repository on GitHub, with the command `/github`. It is for
the principal (the person whose thinking is forged) who finds such an
item waiting, and for the one who extends the forge and wants to know
what the command may do there.

## When to use it

Use it when an issue or a discussion waits in the repository of the
engine, or in the repository of one of your projects, and you want to
read it, keep it as a source, set it aside as a thread or answer it.
The page
[What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md)
says what the forge reads there, what it posts and why nothing else.

## The command

```
/github [number] [slug]
```

Typed bare, `/github` says what waits. With a number it takes up that
issue or discussion of the engine's repository. With a number and a
project slug it takes up an item of that project's repository, for
example:

```
/github <number> <slug>
```

## What happens

Bare, Claude prints the `github:` lines of the status script,
`python scripts/forge-status.py [slug] --remote`, as the script prints
them. Nothing is written. The map, described in
[See where a project stands](see-where-a-project-stands.md), lists the
same.

With a number, the item is taken up in steps. Each step after the
reading runs on your word alone.

1. Claude reads the item with its comments through
   `python scripts/forge-github.py read <number> [--project <slug>]`.
   It says in a few sentences what the item asks and who wrote it. If
   something does not fit, it raises that as a question.
   You should now see a short statement of what the item asks and who
   wrote it. Nothing is written yet.
2. When you say so, the script makes a source file. The file is named
   by the kind (issue or discussion), the number and a short slug. It
   goes into the growing bundle `sources/github-issues/` of the project
   the repository belongs to. For the engine's repository that is the
   forge's own project, so that project must be cloned beside the
   engine. The file is registered there as `/ingest` registers a file
   of a growing bundle, described in
   [Register a source](register-a-source.md). The file holds the item
   as it stood that day. What is said later is read from GitHub again
   and never written into the file.
   You should now see the new file in the bundle and its entry in the
   bundle's index.
3. When you say so, Claude opens a thread through `/thread`, with the
   path of that file as the thread's origin. How a thread works is
   described in [Set a matter aside as a thread](set-a-matter-aside.md).
   You should now see the new thread naming the source file as its
   origin.
4. When you say so, Claude drafts a reply in the language of the item
   and shows it whole. On your word the text is written to a file in
   the engine's `tmp/` and posted through
   `python scripts/forge-github.py reply <number> -F <file> [--project <slug>]`.
   Claude says the address of the comment that the script prints. One
   reply takes one word. A reply that says what the forge did, such as
   a thread opened or a fix on `main`, is posted after that is done and
   saved.
   You should now see the address of your comment on GitHub.

The script can show a reply first: with `--dry-run` it prints where the
text would go, under which login, and the text, and posts nothing.

## What you have afterwards

- A source file in `sources/github-issues/`, registered in the
  bundle's index, if you asked for it.
- A thread whose origin is that file, if you asked for it.
- One comment on the item, if you approved a reply.

The command posts the comment under the login that GitHub's command-line
tool (`gh`) is signed in with. It edits, closes, deletes and merges
nothing. Closing an issue is yours to do on GitHub. A pull request is
merged with git.

## If something goes wrong

The script writes or posts nothing and prints the reason when:

- the origin of the repository is not on GitHub
- the number is neither an issue nor a discussion there, a pull request
  among them
- `gh` is missing or not signed in, or GitHub does not answer; the
  script then says so in `gh`'s own words
- the file for the source already exists, or its directory does not
- the reply file does not exist, is not UTF-8 or is empty
- a comment has more replies than one request returns; the script
  refuses rather than write a file that is cut
- the project named by the slug does not exist

The operations and refusals of the script are listed in
[Scripts](../reference/scripts.md).

## A worked example

You type `/github <number> <slug>` for an item of one of your projects.

1. Claude reads it and says that a discussion, opened by a visitor,
   asks whether the project can be run on a second machine. You say
   to register it.
2. The script writes
   `sources/github-issues/discussion-<number>-<short-slug>.md` in the
   project `<slug>`, and Claude registers it in the bundle's index.
3. You say to open a thread. Claude opens it through `/thread` with
   the path of that file as its origin.
4. You ask for a reply. Claude shows the draft whole, in the language
   of the discussion. You say to post it, and Claude says the address
   the script printed.

## See also

- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): what the forge reads on GitHub, what it posts and why nothing else.
- [See where a project stands](see-where-a-project-stands.md): the map, which lists what waits.
- [Register a source](register-a-source.md): the ingest, whose growing bundle the file enters.
- [Set a matter aside as a thread](set-a-matter-aside.md): the thread opened from the file.
- [Scripts](../reference/scripts.md): `forge-github.py`, its two operations and what it refuses.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
