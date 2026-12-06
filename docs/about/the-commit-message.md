---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 453be64728a67706
inputs:
  - projects/forge/10-intent.md#POS.2050
  - projects/forge/10-intent.md#REJ.0570
  - projects/forge/10-intent.md#REJ.0580
  - projects/forge/40-solution-design.md#SOL.0990
  - .claude/skills/save/SKILL.md
---

# The commit message

A commit message in the forge is a subject and, where the subject
does not say all, a body below it. This page explains what each part
holds, how the message comes to be written and why the first line
holds nothing but the one thing the commit does. It is for anyone who
saves or releases with the forge, extends it, or weighs how it keeps
its git history.

## What it is

A message has two parts:

- the subject: one line that says the one thing the commit does;
- the body: what else the round holds, after a blank line.

A round is one working conversation, written once at its end (see the
[Glossary](../reference/glossary.md)). A commit whose subject says
all has no body.

## How it works

### The subject

The subject is one clause in the imperative. It opens in lower case
and has no full stop. It is at most about 72 characters long. That is
the length at which the lists of commits cut a line, such as
`git log --oneline` in a terminal or the lists on GitHub.

The subject opens with what the commit does. No prefix names the
repository. No type and no scope sort the commit.

The one fixed opening is the release's. The subject of a release
opens with `release <intent version>:` and goes on with what the
release brings. Its body holds the rounds since the last release. By
that opening, the releases a pull has crossed can be read off the
list of commits it brought. The subject of a library's release carries
no version.

### The body

The body follows a blank line. It is written in sentences wrapped at
about 72 columns, like the rest of the forge's prose. It has a
paragraph for each thing it says:

- what changed and why, with the items and their versions;
- what was built and what the tests said;
- where the matter came from (a source, a thread or a check).

### Who writes it

`/save` and `/release` draft the message for you. Claude drafts it in
English from the records the round appended to the histories of the
documents it touched (see [Versioning and
history](versioning-and-history.md)). It proposes the draft to the
principal (the person whose thinking is being forged, and the final
authority on it). The principal confirms the message word for word or
adjusts it, and the commit is made with that wording.

A few further rules hold for the draft:

- A message given with `-m` is used as it stands, and no draft is
  made.
- When more than one repository has changes, one message is drafted
  for each, or the save is run for one project at a time.
- When the forge saves both the engine and its own project (`forge`),
  one message serves both commits.
- A message with a body is written to a file in the engine's `tmp/`
  folder and handed to the save script with `-F <file>`. A subject
  alone goes through `-m`.
- When the script is given no message, it makes one from the files:
  `save N file(s)` as the subject and the files in the body, one to a
  line. That message is used only if the principal says so.

Nothing checks the shape of a message. A commit made before the rule
keeps its message.

## Why

The first line had come to hold the whole round. Every list of
commits (git's, GitHub's and the forge's own) then showed either a cut
sentence or a wall of text. The rule therefore names the kind of
content each part holds, not a length.

The subject is limited to about 72 characters, not to the 50 of the
common convention. That is the length the tools cut at. The forge's
own names outgrow 50 characters.

No prefix names the repository, because every list of commits already
names the repository beside the commit.

No type sorts the commit (`feat`, `fix`, `docs` and the like, as in
Conventional Commits). There are four reasons:

- Nothing would read it. The release notes and the version come from
  the records and the intent.
- A save is one round and holds changes of several kinds. The
  standard answers that by splitting the commit.
- The forge's rules are prose. Whether a change is `docs`, `fix` or
  `feat` would be a judgement at every save.
- In a project of thought nearly every commit would carry the same
  type.

Nothing checks the shape, in `/save`, in the script or by a linter in
CI. The forge is kept thin and bound to no further tool. A check would
come after the commit or stop the save. It could read the length
alone, never whether the subject says one thing.

A message with a body goes through a file, not through `-m` alone.
Passing a body through `-m` needs a construction of the shell around
it. Claude Code stops for consent at that construction at every save.
A file takes one short command.

## A worked example

A generic message for one round on a project, subject and body:

```
add the acceptance criteria to the open requirements

The intent goes to 0.4: REQ.0120 and REQ.0130 gain acceptance
criteria, and REQ.0140 is narrowed to the one case the recipients
named. The assignment follows to 0.3 with the same wording.

The tests passed and the light check found nothing.

The matter came from the critique of the intent at 0.3.
```

The subject says the one thing the commit does. Each paragraph of the
body says one thing: what changed with the items and their versions,
what was built and tested, and where the matter came from.

## See also

- [Save your work](../use/save-your-work.md): the save that drafts the
  message and commits.
- [Release a version](../use/release-a-version.md): the release, whose
  subject opens with its version.
- [Versioning and history](versioning-and-history.md): the records the
  message is drafted from.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
