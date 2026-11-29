---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 6a6d85024053a438
inputs:
  - projects/forge/10-intent.md#POS.2050
  - projects/forge/10-intent.md#REJ.0570
  - projects/forge/10-intent.md#REJ.0580
  - projects/forge/40-solution-design.md#SOL.0990
  - .claude/skills/save/SKILL.md
---

# The commit message

A commit message is the text git keeps with a saved change: a subject
and, where the subject does not say all, a body. This page is for
anyone who confirms such a message, reads a list of commits or wants
to know why the first line holds so little. Terms of the forge are in
the [Glossary](../reference/glossary.md).

## What it is

The message has two parts, and each holds its own kind of content:

- the subject: the one thing the commit does;
- the body: whatever else the round holds. A round is one working
  conversation, written once at its end.

A commit whose subject says all has no body.

## How it works

### The subject

The subject is one clause in the imperative. It opens in lower case
and has no full stop. It has at most about 72 characters, so that it
stands whole wherever commits are listed.

The subject opens with what the commit does. Three things therefore
do not stand at its head:

- the name of the repository;
- a type, such as `feat`, `fix` or `docs`;
- a scope (the part a change belongs to).

### The one fixed opening

The subject of a release opens with `release <intent version>:` and
goes on with what the release brings. Its body holds the rounds since
the last release. By this opening the releases crossed are read off a
pull. The subject of a library's release carries no version. A
library is a project of shared material.

### The body

A blank line separates the body from the subject. The body is written
in sentences, wrapped at about 72 columns. It has a paragraph for each
thing it says:

- what changed and why, with the items and their versions;
- what was built and what the tests said;
- where the matter came from, such as a source, a thread (a matter set
  aside to be taken up later) or a check.

### How the message comes to be

`/save` and `/release` draft the message in English, unless one is
given with the command. They draft it from the records the round
appended to the histories of the documents it touched. What a record
is, the page [Versioning and history](versioning-and-history.md) says.

The principal (the person whose thinking is being forged) confirms or
adjusts the draft. The commit carries the wording confirmed, word for
word. [Save your work](../use/save-your-work.md) shows this from the
side of the person saving, and
[Release a version](../use/release-a-version.md) does so for a
release.

Where several repositories have changes, each gets its own message,
or the save is run for one project at a time. With `forge`, the
engine and its own project, one message serves both commits.

A message with a body is written to a file in `tmp/` and reaches the
script `scripts/forge-save.py` through `-F <file>`. A subject alone
goes through `-m`. After the commit the script prints the subject
alone.

Given no message, the script makes one of the same shape from the
files. Its subject is `save N file(s)`, and its body names the files,
one to a line. A message drafted by `/save` gives way to this one only
if the principal says so.

### What nothing does

Nothing checks the shape of a message. A commit made before the shape
was set keeps its message.

### A worked example

A round in a thought project has changed two items and built nothing.
The message names the items and the new version of the document. The
items and names here are placeholders.

```
let a customer cancel an order until it is packed

The requirement on cancelling (REQ.0040, assignment 0.6) now ends at
packing instead of at payment, because a paid order can still be
returned to stock at no cost. The success criterion on refunds
(REQ.0110) follows it.

The matter came from the registered transcript of the workshop with
the warehouse.
```

The subject says the one thing the commit does and is complete without
the body. The first paragraph says what changed and why, the second
where the matter came from. Nothing was built or tested, so no
paragraph says so.

## Why

**Why a short subject with a body.** The first line had come to hold
the whole round. Every list of commits, in git, on GitHub and in the
forge itself, then showed a cut sentence or a wall of text. The rule
answers this by naming the kind of content each part holds, not by
setting a length.

**Why about 72 characters.** The lists of commits cut a subject there:
the length is the one the tools set. The common convention of 50
characters was not taken. The names of the forge's own things outgrow
it.

**Why no prefix for the repository.** Every list of commits names the
repository beside the subject already.

**Why no type and no scope.** The types of Conventional Commits were
considered and rejected, a type of its own for a release among them.
There are four reasons:

- nothing would read the type: the release notes and the version come
  from the records and the intent (the document that holds the
  principal's positions);
- a save is one round and holds changes of several kinds, which the
  standard answers by splitting the commit;
- the forge's rules are prose, so choosing between `docs`, `fix` and
  `feat` would be a judgement at every save;
- in a thought project nearly every commit would carry the same type.

**Why a release has a fixed opening.** The releases that a pull
crosses are read off it.

**Why no check.** The forge is kept thin and bound to no further tool.
A check would come after the commit or stop the save. It could read
the length alone, never whether the subject says one thing.

**Why drafted from the records.** The records of the histories are the
primary record of every round.

**Why a file for a message with a body.** A file lets the message
reach the script in one short command. Through `-m` a body would need
a construction of the shell around it. Claude Code (the program the
forge runs in) would stop at that construction for consent at every
save.

## See also

- [Save your work](../use/save-your-work.md): the save that drafts the
  message and commits.
- [Release a version](../use/release-a-version.md): the release, whose
  subject opens with its version.
- [Versioning and history](versioning-and-history.md): the records the
  message is drafted from.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
