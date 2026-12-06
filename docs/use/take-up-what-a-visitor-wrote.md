---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: e622565db80bb233
inputs:
  - .claude/skills/github/SKILL.md
  - scripts/forge-github.py
  - projects/forge/10-intent.md#POS.2060
---

# Take up what a visitor wrote on GitHub

`/github` takes up one issue or one discussion that a visitor wrote in
a repository on GitHub: it reads the item, registers it as a source,
opens a thread from it and posts an answer, each step on the word of
the principal (the person whose thinking is forged). This page is for
the principal and for whoever extends the forge, and it shows how to
run those steps.

## When to use it

Use it when someone has written an issue or a discussion in the
repository of the engine or of one of your projects, and you want to
read it, keep it, work on it or answer it. Use it bare when you only
want to know what is waiting.

## The command

```
/github [number] [slug]
```

- Without a number, the command says what waits and writes nothing.
- With a number, it takes up that one item.
- Without a slug, the repository is the engine's. With a slug, it is
  the repository of that project.

A line that can be typed as it stands:

```
/github <number> <slug>
```

## What happens

**Bare.** Claude says what waits, as the status script prints it on
the lines that begin with `github:`. The same lines appear in the map
of a project; see [See where a project stands](see-where-a-project-stands.md).
Nothing is written.

You should now see the `github:` lines for the repository, and no file
changed.

**With a number.** The steps run in order. After the reading, each
step runs on your word alone.

1. Reading. Claude reads the item with its comments through
   `python scripts/forge-github.py read <number> [--project <slug>]`.
   It says in a few sentences what the item asks and who wrote it, and
   it raises anything that does not fit. Nothing is written.

   You should now see a short statement of what the item asks, and
   no file changed.

2. A source, when you say so. The script makes a file named by the
   kind of the item, its number and a short slug. The file lies in the
   growing bundle `sources/github-issues/` of the project the
   repository belongs to. For the engine that is the forge's own
   project, which therefore has to be cloned beside the engine. The
   file is registered there as `/ingest` registers a file of a growing
   bundle; see [Register a source](register-a-source.md). The file
   holds the item as it stood that day. What is said later is read
   from GitHub again and never written into it.

   You should now see the new file in the bundle and its entry in the
   bundle's index.

3. A thread, when you say so. Claude opens a thread through
   `/thread`, and the origin of the thread is the path of the file
   from step 2; see [Set a matter aside as a thread](set-a-matter-aside.md).

   You should now see a new thread whose origin is that file.

4. A reply, when you say so. Claude drafts it in the language of the
   item and shows it to you whole. On your word it posts the reply
   through
   `python scripts/forge-github.py reply <number> -F <file> [--project <slug>]`
   and says the address of the comment that the script prints. One
   reply takes one word. A reply that says what the forge did, such
   as a thread opened or a fix on `main`, is posted after that is done
   and saved.

   You should now see the address of your comment on GitHub.

The reply goes out as one comment under the login that GitHub's tool is
signed in with. GitHub keeps every line break of a comment, so the
script joins the lines of each paragraph before the reply goes out.
The file you approve may therefore stay wrapped.

## What you have afterwards

- After step 2, a source file in the growing bundle and its entry in
  the index.
- After step 3, a thread of the project that points to the source.
- After step 4, one comment on the item on GitHub.

On GitHub the command reads and posts that one comment and nothing
else. It edits, closes, deletes and merges nothing. Closing an issue
is yours to do on GitHub, and a pull request is merged with git. The
release of the engine on GitHub is posted by the same script but made
by `/release`, not by this command; see
[Release a version](release-a-version.md).

## If something goes wrong

The script writes nothing and posts nothing, prints `forge-github:`
with the reason and ends with exit 1, in these cases:

- The project does not exist.
- The origin of the repository is not on GitHub.
- The number is neither an issue nor a discussion there. A pull
  request is among those the script does not read.
- GitHub's tool could not answer. The script gives its words.
- The file of the source already exists, or its directory does not.
  An existing file is never overwritten.
- A comment carries more replies than one request returns. The script
  writes no file rather than a file that is cut.
- The reply file does not exist, is not UTF-8 or is empty.

What the script needs is Python 3.8 or newer, git and GitHub's
command-line tool on the path and logged in. The full list is under
`forge-github.py` in [Scripts](../reference/scripts.md).

## A worked example

You want to answer issue `<number>` in the project `<slug>`.

1. You type `/github <number> <slug>`. Claude reads the item and says
   that someone asks for a change and who wrote it.
2. You say to register it. The file
   `projects/<slug>/sources/github-issues/issue-<number>-<short-slug>.md`
   appears and is entered in the bundle's index.
3. You say to open a thread. A thread appears with that file as its
   origin.
4. You say to reply. Claude shows the draft, in the language of the
   issue. You say to post it, and Claude prints the address of the
   comment.
5. Closing the issue, if it is to be closed, you do on GitHub.

## See also

- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): what the forge reads on GitHub, what it posts and why nothing else.
- [See where a project stands](see-where-a-project-stands.md): the map, which lists what waits.
- [Register a source](register-a-source.md): the ingest, whose growing bundle the file enters.
- [Set a matter aside as a thread](set-a-matter-aside.md): the thread opened from the file.
- [Release a version](release-a-version.md): the release, which posts the engine's release on GitHub through the same script.
- [Scripts](../reference/scripts.md): `forge-github.py`, its three operations and what it refuses.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
