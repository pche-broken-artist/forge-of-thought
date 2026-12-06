---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: d94193250d81e5ab
inputs:
  - projects/forge/10-intent.md#POS.2050
  - projects/forge/10-intent.md#REJ.0570
  - projects/forge/10-intent.md#REJ.0580
  - projects/forge/40-solution-design.md#SOL.0990
  - .claude/skills/save/SKILL.md
---

# The commit message

A commit message is the text git keeps with each commit: in the
forge it is a subject and, where the subject does not say all, a
body. This page explains what each part holds, how the message comes
about and why the first line holds nothing but the one thing the
commit does. It is for anyone who saves work with the forge, extends
it or judges it.

## What it is

A message is a subject, a blank line and a body.

- The subject: the one thing the commit does.
- The body: whatever else the work being saved holds.

A commit whose subject says all has no body.

## How it works

### The subject

The subject is one clause in the imperative. It opens in lower case
and ends without a full stop. It is short enough that a list of
commits does not cut it: at most about 72 characters. Such lists are
`git log --oneline` in a terminal and the lists of commits on GitHub.

The subject opens with what the commit does. No prefix names the
repository. No type or scope sorts the commit, such as `feat:` or
`docs:`.

The one fixed opening is the release's: `release <intent version>:`,
followed by what the release brings. The body of a release holds the
rounds since the last release. A round is the stretch of work that
one save closes. By that opening, the releases crossed are read off
a pull (the fetch of what others pushed to the remote). A release of
a library carries no version in its subject. A library is a term of
the forge, explained in the [Glossary](../reference/glossary.md).

### The body

The body follows the blank line. Its sentences are wrapped at about
72 columns, like the rest of the forge's prose. It has one paragraph
for each thing it says:

- what changed and why, with the items and their versions;
- what was built and what the tests said;
- where the matter came from (a source, a thread or a check).

### Who writes it

`/save` and `/release` draft the message. They draft it from the
records the round appended to the histories of the documents it
touched. A record is the entry that says why an item changed; see
[Versioning and history](versioning-and-history.md).

Claude (the AI assistant the forge runs in) proposes the draft to
the principal (the person whose thinking is being forged). The
principal confirms it word for word or adjusts it, and the commit
carries the confirmed wording. When you give a message yourself with
`-m`, no draft is made. The message the save script makes from the
list of files is used only if the principal says so. That message
has the same shape: the subject `save N file(s)` and the files in
the body, one to a line.

A message with a body is written to a file in the engine's `tmp/`
folder and handed to the save script with `-F <file>`. A subject
alone goes through `-m`. After the commit, the script prints the
subject alone. How a save runs is told in
[Save your work](../use/save-your-work.md), and how a release runs
in [Release a version](../use/release-a-version.md).

When more than one repository has changes, one message is drafted
for each repository, or the save is run once per project. With the
forge's own project, `forge`, one message serves both of its
commits.

Nothing checks the shape of a message. A commit made before the
rule keeps the message it has.

## Why

**Why a subject and a body.** The first line had come to hold the
whole round. Every list of commits (git's, GitHub's and the forge's
own) then showed a cut sentence or a wall of text. The rule
therefore names the kind of content each part holds, not a length.

**Why about 72 characters.** The length is the one the tools cut at.
It was chosen against the 50 characters of the common convention.
The reason is that the forge's own names outgrow 50 characters.

**Why no prefix.** Every list of commits already names the
repository beside the commit, so a prefix would say it twice.

**Why no type.** A type such as `feat`, `fix` or `docs` at the head
of the subject was not taken, for four reasons.

- Nothing would read it. The release notes come from the records
  and the version from the intent.
- A save is one round and holds changes of several kinds. The
  standard behind such types answers that by splitting the commit.
- The forge's rules are prose. Choosing between `docs`, `fix` and
  `feat` would be a judgement at every save.
- In a project of thought nearly every commit would carry the same
  type.

**Why no check.** A check of the shape, in `/save`, in the script or
by a linter, was not taken.

- The forge is kept thin and bound to no further tool.
- A check would come after the commit or stop the save.
- A check could read the length alone. It could never tell whether
  the subject says one thing.

**Why a file for a message with a body.** Passing a message with a
body through `-m` needs a construction of the shell around it.
Claude Code (Anthropic's agent for the command line, in which the
forge runs) stops at such a construction for consent at every save.
A file lets the message reach the script in one short command.

## A worked example

A save of a round that changed an intent and the assignment below
it. The subject says the one thing; the body says the rest, one
paragraph per thing.

```
narrow the pilot to the first two teams

The intent at 0.4 narrows the scope to the first two teams, because
the third runs a programme of its own; the assignment at 0.3
follows it.

The README was rendered again; the tests passed.

The matter came from a critique of the assignment.
```

A release of the same project, at intent version 1.0, would open its
subject with `release 1.0:` and go on with what the release brings:

```
release 1.0: carry the pilot's scope into the approved assignment
```

## See also

- [Save your work](../use/save-your-work.md): the save that drafts
  the message and commits.
- [Release a version](../use/release-a-version.md): the release,
  whose subject opens with its version.
- [Versioning and history](versioning-and-history.md): the records
  the message is drafted from.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
