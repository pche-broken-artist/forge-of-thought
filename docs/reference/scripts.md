---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 7194605be0ca842a
inputs:
  - .claude/reference/scripts.md
  - scripts/forge-scripts.py
  - scripts/forge-save.py
  - scripts/forge-pull.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - scripts/forge-github.py
  - scripts/forge-statusline.py
  - scripts/forge-clone.py
  - scripts/forge-branch.py
  - scripts/forge-config.py
  - scripts/forge-history.py
  - scripts/forge-report.py
  - scripts/forge-record.py
  - scripts/forge-ledger.py
  - scripts/forge-migrate.py
  - scripts/forge-check.py
  - scripts/forge_check.py
  - scripts/forge-engine.py
  - scripts/forge-cite.py
  - scripts/forge_repos.py
  - scripts/forge_docs.py
  - scripts/doc2md.py
  - scripts/md2pptx.py
  - scripts/md2docx.py
  - scripts/md2video.py
  - scripts/forge_tools.py
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
  - scripts/docs_map.py
  - .claude/reference/development.md#Portability
  - projects/forge/10-intent.md#POS.0830
---

# Scripts

This page lists every script of the forge with its synopsis, its
options, its forms and what it needs installed. It is for the user who
looks for the script behind a job and for the extender who reads or
adds one. Each entry restates the header (the module docstring) of its
script and nothing below it.

A script is run as `python scripts/<name>.py`. The index of the scripts
(`.claude/reference/scripts.md`) is made from the headers by
`python scripts/forge-scripts.py --write` and is never edited by hand.
`python scripts/forge-scripts.py <name>` prints the whole header of one
script without running it.

Every script that takes a project takes it by its slug or by the path of
its directory. In the git scripts the word `forge` names the whole: the
engine and the forge's own project where it is cloned beside it.

The principal is the person whose thinking is being forged. A hook is a
program that Claude Code runs at a fixed moment of a conversation. The
ledger is the file that records the state of a project and is made at
read time. The [glossary](glossary.md) has the other terms.

## Overview

| Script | What it is for |
|---|---|
| `doc2md.py` | convert documents (Word, PowerPoint, PDF, Excel and more) or a web page by its address to Markdown, through markitdown |
| `docs-check.py` | check the generated documentation against its map and the rules of a page, or scan one file for instance facts (what names the principal or this machine) before it is quoted or published |
| `docs-index.py` | derive the documentation index from the documentation map |
| `docs-state.py` | compute the state of every page of the documentation from the content of its inputs, and prepare the writers' tasks |
| `forge-branch.py` | switch one Forge repository to a branch, creating it if needed - or report which branch it is on |
| `forge-check.py` | the mechanical clauses of a check, run as a program instead of a model: what the files fully determine, verified by reading them |
| `forge-ci.py` | say how what GitHub ran on the head of a repository's origin ended, waiting for it where asked |
| `forge-cite.py` | check that every web address a research note cites opens, before the note is filed, or measure how far the notes of two engines in a research bundle are independent |
| `forge-clone.py` | bring an existing project into the Forge - clone its repository into projects/ |
| `forge-config.py` | show or set the global git configuration the forge needs, through git alone: the registration of the merge driver ours, the guard against a guessed identity, and the identity per host |
| `forge-engine.py` | run one packet on a model of another family and bring its answer back as a note |
| `forge-github.py` | read one issue or discussion of a repository on GitHub with its comments, or post one reply to it; nothing else on GitHub |
| `forge-history.py` | the history of one item of a project, by its ID, gathered from the history logs, their archives and the places that cite it, printed as one timeline |
| `forge-ledger.py` | make the ledger of a project at read time from its documents |
| `forge-migrate.py` | bring one project to the shape today's engine reads, a dry run unless --apply and taken back by --undo; --comments and --blocker are two later steps of the same kind, for the templates' comments and for the blocking mark of a TBC |
| `forge-pull.py` | pull the latest Forge from its remotes - the engine (its upgrade channel) and every project that has an origin |
| `forge-record.py` | append one record to a history companion, or one decision to a project's decisions.md, at the end of the file and nowhere else |
| `forge-report.py` | give a reviewer's report its unique name, renaming the file in place |
| `forge-save.py` | save the Forge to git: commit and push - the engine and every project that is a repository of its own |
| `forge-scripts.py` | list the forge's scripts, each with what it is for, write the list as their index page, print the header of one, and say which headers are out of shape: the way to a script when a job is at hand |
| `forge-status.py` | report the git state of the engine and every project: unsaved changes, the branch, the last commit; with --remote also the state against the origin, what waits on GitHub and how its runs ended |
| `forge-statusline.py` | print the forge's status line for Claude Code, or switch it on or off in a user's own settings |
| `hook-git.py` | PreToolUse hook of the engine on the Bash tool: the wall between reading git and writing it |
| `hook-walkthrough.py` | UserPromptSubmit hook of the engine: repeats the one-item walkthrough rule at every prompt |
| `md2docx.py` | convert a Markdown render into a Word document: the plain document with pandoc, or the designed one through headless Claude Code |
| `md2pptx.py` | generate a PowerPoint deck from a Markdown deck definition: the designed deck through headless Claude Code, or a plain deck through pandoc |
| `md2video.py` | make the format file of a screenplay render: a video, or the timed events its player plays in the browser |

Modules the commands share, imported and never run: `docs_map.py`,
`forge_check.py`, `forge_docs.py`, `forge_repos.py`, `forge_tools.py`.

## The git scripts

### forge-save.py

Saves the engine and every project that is a repository of its own:
commit, then push.

Synopsis:

```
python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]
```

Forms and options:

- No argument: visits the engine and every project that is a repository
  of its own, and gives each one with changes its own commit.
- A slug or a path: saves that one repository. `forge` saves the engine
  and the forge's own project, each its own commit, one message for
  both.
- `-m MESSAGE` or `-F FILE`: the message, a subject and after a blank
  line a body. `-F` reads it whole from a file. Both at once are
  refused. With neither, the script makes a message of the same shape,
  `save N file(s)` with the files in the body, one to a line. After the
  commit it prints the subject alone.
- `--tag NAME`: tags the commit and pushes the tag with it. It needs one
  repository, so a slug is required. When there is nothing to commit,
  the current HEAD is tagged. With `forge` the same tag goes on both
  repositories. An existing tag is refused.

Rebase, conflict and refusal:

- Only where the remote's branch has moved on as well, so that the
  histories diverged, the remote changes are integrated first, by
  rebase.
- A branch that is merely ahead is pushed as it stands, so that a merge
  made by hand keeps its merge commit and nothing of the other side is
  replayed. A clean repository that is ahead of its upstream is pushed
  the same way. A branch with no upstream yet reaches the remote with
  its first commit.
- A rebase that conflicts is left standing, with the commit made and
  nothing lost. The script prints the files in conflict and the step
  that follows. Running the script again then pushes the clean
  repository that is ahead. See [Settle a conflict](../use/settle-a-conflict.md).
- A repository with a rebase or a merge already in progress is refused
  before anything is staged, so that conflict markers are never
  committed.
- A project directory without a repository is skipped with a note when
  the script runs bare and refused when a slug names it. A directory the
  engine tracks is the engine's and is passed over.
- Without an origin the commit is kept locally and reported.

Writes: git of the engine and of the projects, with every change
committed, a tag where asked, the commits rebased onto the origin and
pushed. The script never sets an identity or a remote and never
initialises a repository. It never uses `git add -f` and never
`git clean`.

Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### forge-pull.py

Pulls the latest Forge from its remotes: the engine, which is the
upgrade channel, and every project that has an origin.

Synopsis:

```
python scripts/forge-pull.py [slug | path]
```

Forms and options:

- No argument: pulls the engine, then every project with an origin.
- A slug or a path: pulls that one repository. `forge` means the engine
  and the forge's own project beside it.

Behaviour:

- A repository with unsaved changes is not touched. It is skipped when
  the script runs bare and refused when a slug names it.
- A project without a repository or without an origin is reported and
  skipped.
- A repository whose history has diverged from its origin is refused and
  nothing is pulled. The script never merges on its own.
- It looks before it pulls. An origin that could not be reached is said
  as "unreachable" with git's own reason. The others are pulled, and
  the run ends with an error that names every repository it could not
  reach. A branch the origin does not have ("no upstream") has nothing
  to pull and is no error.
- After a pull it prints where the repository moved from and to
  (`before: <hash> <subject>`, `after: <hash> <subject>`) and the
  subjects of the commits between. The releases crossed can be read off
  them and their Action required lines looked up in `RELEASE-NOTES.md`.

Writes: git and the working tree of every repository it pulls,
fast-forward only.

Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### forge-status.py

Reports the git state of the engine and every project.

Synopsis:

```
python scripts/forge-status.py [slug | path] [--remote]
```

Forms and options:

- No argument: the engine and every project.
- A slug or a path: that one repository. `forge` means the engine and
  the forge's own project beside it.
- `--remote`: also fetches each origin and reports the branch against
  it, what waits on GitHub and how its runs ended. Without it the script
  touches no network.

Lines it prints:

- `global git config`: the global configuration file git actually reads.
- `registration`: the registration of the merge driver ours in that
  file, `ok` or the keys that are missing. An unregistered clone
  silently falls back to a conflict on the derived files.
- Per repository: the unsaved changes (or "clean"), a rebase or merge in
  progress with the count of files in conflict, `branch`, `last commit`
  and `origin` (or "no origin" or "not under git").
- `identity`: shown where a user.name or user.email is set in the
  repository itself, which wins over the per-host identity and which
  the forge never sets.
- With `--remote`, `remote`: the branch against its origin.
- With `--remote`, on a branch other than main, `to main`: the commits
  the branch has that the origin's main lacks and those main has that
  the branch lacks, or "could not be read" with git's own reason. On
  main the line is left out.
- With `--remote`, `github`: the open pull requests, the open issues
  and the discussions nobody of the repository has answered, one line
  each. Whatever keeps it from reading (no gh, an origin that is not
  GitHub, no login, no network) is one line saying so.
- With `--remote`, `ci`: where GitHub ran anything on the commit the
  origin's branch stands at, how it ended: passing, failing or running.
  A failed job is given with its workflow, the step it stopped at and
  what says why. An open pull request's line ends with the state of its
  own.

States of `remote`:

- `up to date`
- `behind N`
- `ahead N`
- `diverged (ahead N, behind M)`
- `no upstream`: the origin was reached and has no such branch.
- `unreachable`: the origin could not be reached, with git's own reason.

A state is said only of an origin the script has just seen. The script
goes on to the next repository and ends green, because a state reported
is no failure of the report.

Writes: nothing; with `--remote` git's record of each origin, by a
fetch, the working tree untouched.

Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.
gh on PATH and logged in for the `github` line; without it the line
says so.

### forge-ci.py

Says how what GitHub ran on the head of a repository's origin ended,
and waits for it where asked.

Synopsis:

```
python scripts/forge-ci.py [slug | path] [--wait] [--limit <minutes>]
```

Forms and options:

- No argument: the engine and every project that is a repository.
- A slug or a path: that one repository. `forge` means the engine and
  the forge's own project beside it.
- `--wait`: asks again every quarter of a minute until no job is
  running, then says how they ended. A repository that carries
  workflows and shows no job yet is waited for as well, for the two
  minutes GitHub may take to start one.
- `--limit <minutes>`: the longest wait, 20 where not given. After it
  the script says that jobs still run and ends.

It fetches nothing. It takes the commit the origin's branch stands at
as git last saw it and reads through gh how what GitHub ran on it
ended: passing, failing, running or none. A failed job is named with its
workflow and the step it stopped at. Below it stands what says why: what
GitHub noted at the job, or the part of the job's log that says it. A
deployment is read as much as a test. The script ends green whatever the
jobs did. Whatever keeps it from reading is one line saying so, and a
repository without an origin, without an upstream or with nothing run
on its head is said in a line and passed.

It is not `forge-check.py`, which runs the mechanical clauses of the
forge's own checks on a project.

Writes: nothing.

Needs: Python 3.8 or newer; git on PATH; gh on PATH and logged in.
`forge_repos.py` and `forge_tools.py` beside it.

Serves: the reading after a push, in `/save` and `/release`.

### forge-branch.py

Switches one repository to a branch, creating it if needed, or reports
which branch it is on.

Synopsis:

```
python scripts/forge-branch.py <slug | path> [branch]
```

Forms and options:

- With a branch name: switches the repository to that branch, creating
  it from the current state when it does not exist yet. `main` switches
  back.
- Without a name: reports the current branch and lists the branches the
  repository has.
- The repository is always named. `forge` means the engine and the
  forge's own project beside it, both switched together. There is no
  bare form.

Unsaved changes stop the switch: save first, then switch. Merging,
deleting and pushing branches stay with git. A new branch reaches the
remote by the first save made on it, a merge into main is done by hand
or by merge request, and a release is made from main only.

Writes: git of one repository where a branch is named, with the branch
made where missing and checked out. Nothing where it only reports.

Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### forge-clone.py

Brings an existing project into the forge by cloning its repository into
`projects/`.

Synopsis:

```
python scripts/forge-clone.py <url>
```

The repository is cloned into `projects/<repository name>`. The
directory name falls out of the address, and an existing directory is
never overwritten. The script sets no commit identity and carries no
identity and no address. Afterwards it reports facts: the last commit,
the origin, the commit identity git resolves for the fresh clone, and
the project file with its kind and language, or what a project without
the file is. A project with neither a project file nor a ledger was not
scaffolded by the forge. That is a fact, not a defect.

Writes: a new directory under `projects/`, the clone of the repository.

Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### forge-config.py

Shows or sets the global git configuration the forge needs, through git
alone.

Synopsis:

```
python scripts/forge-config.py
python scripts/forge-config.py --register [--zdiff3]
python scripts/forge-config.py --guard [--unset-identity]
python scripts/forge-config.py --identity <host> <name> <email> [--replace]
```

Forms and options:

- Bare: shows what is there and changes nothing. It shows the file git
  reads, the registration of the merge driver ours, the guard, a global
  identity and the per-host identity stanzas.
- `--register`: sets the merge driver ours and the settings it needs,
  once per place: `merge.ours.driver true`, `merge.renormalize true`,
  `rebase.backend merge` and `rerere.enabled true`. `--zdiff3` adds
  `merge.conflictStyle zdiff3`.
- `--guard`: sets `user.useConfigOnly true`. It bites only once no
  global user.name or user.email is left. `--unset-identity` removes
  them.
- `--identity <host> <name> <email>`: writes the two stanzas of one host
  (an `includeIf` on `https://<host>/**` and one on `git@<host>:*/**`),
  each with a path `.gitconfig-<host>` relative to the global file. Then
  it writes that identity file, with name and email, where it is
  missing.
- `--replace`: rewrites a stanza that carries another path, an absolute
  one among them, and an identity file that carries another name or
  email.

Every read and write goes through `git config --global`, so it lands in
the file git itself reads, wherever that lies. The forge names no path
to it. A key that already carries the value asked is reported and left.
A key that carries another value is reported and left as well, never
overwritten, unless `--replace` is given for an identity. Where the
configuration differs from place to place, it is made once in each
place.

Writes: the user's global git configuration and, with `--identity`, the
identity file beside it. Nothing when run bare.

Needs: Python 3.8 or newer; git 2.36 or newer on PATH (hasconfig in
includeIf). `forge_repos.py` and `forge_tools.py` beside it.

### forge-github.py

Reads one issue or discussion of a repository on GitHub with its
comments, or posts one reply to it. It does nothing else on GitHub.

Synopsis:

```
python scripts/forge-github.py read <number> [--project <slug | path>] [-o <file>]
python scripts/forge-github.py reply <number> -F <file> [--project <slug | path>] [--dry-run]
```

Forms and options:

- `read <number>`: finds what carries the number, a discussion or an
  issue, and prints it as Markdown. The heading carries the kind, the
  number and the title. Then come the source, the author, the opening
  day, for a discussion its category, and the state at download with the
  count of the comments. Then comes the text as its author wrote it,
  with only the line breaks brought to one form. Every comment follows
  under `## Comment by <login>, <day> <time> UTC`, and a reply to a
  comment under `### Reply by ...` after it.
- `read -o <file>`: writes that to a new file. It refuses a file that
  exists.
- `reply <number> -F <file>`: posts the text of the file, as it stands,
  as one comment on that issue or discussion, under the login gh
  carries, and prints the address of the comment.
- `--dry-run`: prints where the text would go, under which login, and
  the text, and posts nothing.
- `--project`: the repository is the one the origin of the engine names,
  or with this option the origin of that project.

The script carries no address and takes none, so it reaches no
repository but one cloned here. It edits nothing, closes nothing and
deletes nothing. A reply cannot be taken back in silence, so Claude
posts one on the principal's word. Every comment is read, page by page.
Where a comment carries more replies than one request returns, the
script refuses and writes nothing.

It refuses with exit 1, the reason printed and nothing written or
posted:

- a project that does not exist
- an origin that is not on GitHub
- a number that is neither an issue nor a discussion there, a pull
  request among them
- whatever kept gh from answering, in gh's own words
- a file of `-o` that exists or whose directory does not
- a file of `-F` that does not exist, is not UTF-8 or is empty

Writes: with `read -o` one new file; with `reply` one comment on
GitHub. Nothing with `read` alone or with `--dry-run`.

Needs: Python 3.8 or newer; git on PATH; gh on PATH and logged in.
`forge_repos.py` and `forge_tools.py` beside it.

See [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).

## The scripts that read and write a project

### forge-history.py

Prints the history of one item of a project, by its ID, as one timeline.

Synopsis:

```
python scripts/forge-history.py <ID> <slug | path> [--full]
```

The ID is `PREFIX.NNNN`. A short form such as `pos580` is read as
`POS.0580`. No model is involved. The output has three parts:

- Today: the file that holds the item and its wording.
- Timeline: one line per event, oldest first, each with its version,
  its date where the log has one, and what happened (`born`, `changed`,
  `closed`, `removed`, `approved`) from the records of every history
  log of the project whose subject names the ID. `mentioned by <ID>`
  comes from the records of other items that name it. `archive` comes
  from the rows of the history archives that mention it. A record's
  reason follows its line, and its Action and Was follow as marked
  lines.
- Cited today: every other place in the project that names the ID, as
  file and line.

`--full` prints every Was in full; without it a Was is shortened to its
first sentences. Long texts are wrapped at 78 columns. An ID with no
item and no record is said so. The pages of `docs/`, the documentation
map, the renders, the resources and `tmp/` are never searched.

Writes: nothing.

Needs: Python 3.8 or newer. `forge_repos.py` and `docs_map.py` beside
it.

See [Read the history of an item](../use/read-the-history-of-an-item.md).

### forge-record.py

Appends one record to a history companion, or one decision to a
project's `decisions.md`, at the end of the file and nowhere else.

Synopsis:

```
python scripts/forge-record.py history <project> <document>
    --subject <subject> --kind <kind> [--reason <text>]
    [--action <text>] [--was <text>] [--instance <path>] [--dry-run]
python scripts/forge-record.py decision <project>
    --title <line> --decision <text> --reason <text>
    [--verdict "<ID> rejected"]... [--instance <path>] [--dry-run]
```

Forms and options:

- `history`: takes the versioned document by its path inside the project
  and writes to its companion beside it, `<file>.history.md`, which must
  exist. The record is one line:
  `- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <action> | Was: <was>`.
  The date is today. The version is the one the document's header
  carries now. The author is the handle of the instance file.
- `--kind`: one of `created`, `changed`, `closed`, `removed`,
  `approved`.
- `--action`: what the user must do after the change.
- `--was`: the old wording. Paragraphs of it are divided by `<br>`.
- `decision`: writes the next decision of the project's sequence, ten
  above the highest, with the Decision and the Reason wrapped at 72
  columns. `--verdict` may be given more than once.
- `--instance`: names the instance file to read the author from. By
  default it is the `**Author:**` line of `CLAUDE.local.md` at the
  engine root. Where it gives none, the script refuses and names
  `/setup`. The handle is never guessed.
- `--dry-run`: prints what would be written and writes nothing.

It refuses with exit 1, the reason printed and the file untouched:

- a project, a document or a companion that does not exist
- a kind outside the five
- a record other than `created` without a reason, and a `created` record
  with one
- a line break in any field
- ` | `, `Action: ` or `Was: ` inside the subject, the kind, the reason
  or the action (`Was` comes last and may carry them)

The line endings of the file are kept, and a file that does not end in a
line break gets one first. After the write the script reads the last
record back and refuses if it is not the one it wrote. It uses no model
and no git. The end of the file is found by a program and never by an
editor that can place a line anywhere. See
[Versioning and history](../about/versioning-and-history.md).

Writes: one record at the end of a history companion, or one decision at
the end of `decisions.md`. Nothing with `--dry-run`.

Needs: Python 3.8 or newer. `forge_docs.py`, `forge_repos.py` and
`forge_tools.py` beside it; the instance file, for the author.

### forge-report.py

Gives a reviewer's report its unique name, renaming the file in place.

Synopsis:

```
python scripts/forge-report.py <path>
```

The commands that file a report (`/critique`, `/challenge`, `/check`)
write it under its date, kind and name,
`YYYY-MM-DD-<kind>-<name>.md`, and then call this script with the file's
path. The script takes the local time to the minute and the first four
hex characters of the SHA-256 of the file's bytes, renames the file to
`YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md` and prints the new path. The
reason is that two branches must not make the same name. Names given
before the rule stay as they are.

It refuses with exit 1 and the reason printed:

- a path that is not a file
- a name that already carries the tail `-HHMM-<hash>`
- a name that ends in a run number (`-2.md`)
- a target name that exists

It uses no model and no git, and changes no name but the one it was
given.

Writes: the name of the one file given, renamed in place.

Needs: Python 3.8 or newer. Nothing else.

### forge-ledger.py

Makes the ledger of a project at read time from its documents.

Synopsis:

```
python scripts/forge-ledger.py <slug | path> [--out PATH]
```

It reads twelve kinds of document and builds `ledger.md` in the shape of
`templates/ledger.md`, the template's own comments kept:

- the project file
- the artefacts' headers
- the histories
- the decisions
- the index of the sources
- the research notes, and a bundle by its head `00-plan.md`
- the reviews and the challenges
- the provenance of the renders and of the documentation index
- the published companions, as current or stale against the render
- the work specifications
- the threads
- `ledger.archive.md`, read for every item without a record of the new
  shape, a newer record overriding it

Dependencies are the citations of another project's documents. An
unparsable file is a line `unparsed: <file>:<line>` in the header, never
a crash. The exit code is 0.

Where it writes: `ledger.md` only on a project of the current shape
whose ledger is out of git's index. On a project of the shape before the
migration, and where the ledger is tracked, `ledger.md` is the hand-kept
ledger and is never written. The script then prints to stdout, or to
`--out PATH`. The slug `forge` is the engine's own project.

Writes: `ledger.md` of the project, or the file of `--out` in its
place; nothing where `ledger.md` is hand-kept or tracked by git.

Needs: Python 3.8 or newer; git on PATH. `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it; `templates/ledger.md`.

### forge-migrate.py

Brings one project to the shape today's engine reads. It is a dry run
unless `--apply` is given and is taken back by `--undo`.

Synopsis:

```
python scripts/forge-migrate.py <slug | path>            # dry run
python scripts/forge-migrate.py <slug | path> --apply    # perform
python scripts/forge-migrate.py <slug | path> --undo     # take back
python scripts/forge-migrate.py <slug | path> --comments [--apply]
python scripts/forge-migrate.py <slug | path> --blocker [--apply]
```

Forms:

- Dry run (the default): prints the marks and, for every step still
  missing, what it would change.
- `--apply`: runs the missing steps, each verifying its own mark
  afterwards. The order of one run is A, B0, B, C1, D. A library takes
  A, B0, B and D.
- `--undo`: takes back the last `--apply` from the script's own
  manifest in the engine's `tmp/`. Changed and deleted tracked files are
  restored from the index, created files are removed, the ledger is put
  back into the index and the `.gitignore` line is taken out.
- `--comments`: a step of its own, no mark and never a condition of a
  write, run on the owner's word. In every file made from a template
  that is not immutable, the skeleton's comment is replaced by the line
  that names the skeleton, `<!-- Shape: templates/<name>.md -->`. A file
  without the comment gets the line where the skeleton has it. A recipe
  whose genre the file does not tell is printed and left. It is dry
  without `--apply`.
- `--blocker`: a step of the same kind, run on the owner's word. In the
  documents of the chain and the Markdown files of `work/`, a TBC that
  says whether it blocks in the wording before is brought to the one
  mark in its brackets: `blocks estimation: X` becomes `blocker: X`, and
  `Blocks realisation: X.` at the end of an item moves into the brackets
  as `; blocker: X`. An item that cannot be changed safely is printed
  and left for the hand. It is dry without `--apply`.

The shape of a project is a set of marks, one per step, never an engine
version in the project:

- B0: the project file exists.
- A: no header of an artefact, a specification, a recipe, an index or
  the map carries a field that changes with an operation.
- C1: `threads/` exists, or the project has no threads file.
- D: `.gitattributes` exists.
- B: `ledger.md` is out of git's index.

The steps:

- A: the fields `date` and `last_change` leave the headers of the
  artefacts and the work specifications, `updated` and `last_change` the
  recipes', `updated` the indexes', and `generated` and `previous` the
  map's.
- B0: `project.md` is made from the template. `project` is the slug,
  `kind` and `language` come from the hand-kept ledger's header
  (`thought` and `en` when absent), and `fixture: true` is set for a slug
  that starts with `fixture`.
- B: what only the ledger knew becomes records, a source's date, origin
  and form become fields of its entry in the index of the sources, and a
  published file's provenance becomes a companion. Then the hand-kept
  ledger is copied as it stands to `ledger.archive.md`, `ledger.md` is
  taken out of the index and put into the project's `.gitignore`. A
  Waiting line without an ID is printed for the principal.
- C1: `threads.md` is cut into one file per thread from the template,
  with `status: open`. The origin is guessed and printed for the
  principal's judgement.
- D: `.gitattributes` is made from the template. The engine carries a
  list of its own, which the step only verifies.

`--apply` refuses, where the project is a repository of its own, a
working tree with unsaved changes to tracked files, a branch behind or
diverged from its origin, an origin that could not be reached and any
branch but main. A project outside git gets none of these refusals, and
`--undo` refuses there. A run that stops midway is finished by running
it again, the marks being the memory. The script commits nothing, so
`/save` follows. The author of every record it writes is the handle of
the instance file, and without it the script refuses.

Writes: nothing in a dry run. With `--apply` the files of the project
its steps change, git's index for `ledger.md` and the manifest in the
engine's `tmp/`. With `--undo` it restores them from git.

Needs: Python 3.8 or newer; git on PATH. `forge_repos.py` and
`forge_tools.py` beside it; the templates `project.md`, `thread.md` and
`gitattributes`.

See [Migrate a project](../use/migrate-a-project.md).

### forge-check.py

Runs the mechanical clauses of a check as a program instead of a model.

Synopsis:

```
python scripts/forge-check.py light <slug | path> [--out PATH]
```

The form `light <slug>` runs the clauses of the Lens of
`.claude/agents/check-light.md` that are a comparison of files. It
prints a report in the shape of the check contract: the verdict line,
the findings ranked by severity, each with its place (file and line,
relative to the project), the rule with its owner and one fix, marked
"immediate fix:" where it is pure bookkeeping. No ID is given, because
the `/check` procedure numbers and files a report. A section "Left to
reading" closes the report and names the clauses the script does not
verify.

With `--out PATH` the report is written to that file, its directory made
where missing. The script reads only. The exit code is always 0; the
report is the result.

Writes: nothing; with `--out` the report, to that file.

Needs: Python 3.8 or newer; git on PATH (the ledger asks it about a
closed thread). `forge_check.py`, `forge_docs.py`, `forge_repos.py`,
`forge_tools.py` and `forge-ledger.py` beside it; `templates/`.

## The research scripts

### forge-engine.py

Runs one packet on a model of another family and brings its answer back
as a note. It is the command-line adapter of the forge: one script and
one table of engines. The login is the user's, made once outside the
forge in the engine's own tool, and the forge carries no key, account or
configuration.

Synopsis:

```
python scripts/forge-engine.py <engine> --packet <dir> --out <file>
    [--model <word>] [--effort low|medium|high|xhigh|max]
    [--timeout <seconds>] [--schema <file.json>] [--allow-all]
    [--sandbox] [--no-profile] [--prompt <text>]
```

Options:

- `--packet <dir>`: the packet folder. It must hold `packet.md`, the
  whole context of the run.
- `--out <file>`: where the note is written.
- `--model`: the model word. It is recorded as the envelope or this word
  says, else "engine default".
- `--effort`: low, medium, high, xhigh or max.
- `--timeout`: seconds for the run, 1800 by default. It is passed to the
  engine where it has a flag and enforced a minute later here.
- `--schema`: a JSON schema file the engine must shape its final answer
  by. Off by default.
- `--allow-all`: passes the engine's "approve every tool call" flag. It
  is needed when the engine's web tools would otherwise wait for a
  permission nobody can give in a headless run.
- `--sandbox`: passes the engine's sandbox flag where it has one.
- `--no-profile`: runs the engine under the user's own settings, with no
  per-run profile. It is a trial, never a research.
- `--prompt`: the one sentence the engine is started with. By default it
  says to read `packet.md` in the workspace and do exactly what it says.

Steps of a run:

1. It finds the engine's command-line tool on PATH and checks its
   version against the floor where one is known. It refuses below it.
2. It reads the packet folder and gives the engine that folder as its
   workspace. The engine runs in it, under the project's `tmp/`, never
   in the forge root. The script gives the engine a profile of its own
   for the run, kept in the run folder as its record: a copy of the
   user's settings with permissions added that allow reading web
   addresses and deny commands, writing files and reading every entry of
   the engine root but `tmp/`. The user's global settings are not
   touched.
3. It records a fingerprint of every file in the packet folder, runs the
   engine once, non-interactively, and compares the folder afterwards. A
   run that changed or added anything in it is refused and nothing is
   filed.
4. It reads the envelope. Its status must say success and its response
   must be non-empty. The envelope is saved beside the packet as
   `envelope.json`, and the run folder is kept.
5. It writes the answer to `--out` as a note, with `engine`, `model`,
   `usage`, `run` and `status: immutable` in its front-matter. The
   caller files and indexes it and remakes the ledger.

The table of engines, one row each. A new engine is a row and its pair
in the script's table of commands. See [Add an engine](../extend/add-an-engine.md).

| Engine | Tool | Version floor | Envelope |
|---|---|---|---|
| `antigravity` | `agy` | 1.1.1 | status, response, usage, duration_seconds, num_turns; the model is not in the envelope, so the `--model` word is recorded |

Further rows (codex, claude, copilot) are to be added when wanted.

Exit codes:

- 0: the note is written.
- 1: a refusal with the reason on stderr (tool missing, version below
  the floor, packet without `packet.md`, the folder changed by the run,
  the envelope unreadable or the answer empty). The engine's own
  non-zero exit is reported with its stderr.

Writes: the note at `--out`; the envelope of the run into the packet
folder; the engine's profile, `.home/`, into the folder above it.

Needs: Python 3.8 or newer. The engine's own command-line tool on PATH,
at or above the floor, with the user's login made once in that tool
(antigravity: `agy`). `forge_tools.py` beside it.

See [Research a topic](../use/research-a-topic.md).

### forge-cite.py

Checks that every web address a research note cites opens, before the
note is filed, or measures how far the notes of two engines in a
research bundle are independent.

Synopsis:

```
python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20] [--out <report.md>]
python scripts/forge-cite.py --independence <bundle-dir>
```

Forms:

- A note or a bundle directory: collects every http(s) address with the
  entry it stands in, opens each once (GET, redirects followed, the time
  limit per address) and classifies it. It prints one line per address
  and a count. With `--out` it writes the same as a Markdown report.
- `--independence <bundle-dir>`: for every card of a research bundle that
  has a note from more than one engine, prints the addresses the notes
  share and the sentences they have in common, as counts, and a verdict.
  A second engine's note that shares most of its sources or a third of
  its sentences with the first engine's was written from it, not from
  the web. The sentences counted are the longer ones, over sixty
  characters. No network is touched.

States of an address:

| State | Meaning |
|---|---|
| `ok` | 2xx |
| `dead` | 404 or 410: the page is gone or never existed |
| `unverifiable` | 401, 403, 429, a timeout or a network error: the page refused or did not answer; not wrong, and said so |
| `mismatch` | an arXiv abstract page whose title shares too few words with the note's entry: the ID points to another paper |

Exit code 0 when nothing is dead or mismatched, 1 otherwise, 2 on a
usage error. The script does not judge content, does not open paywalls
and does not check a quote against its page. A 403 is never counted as a
failure. Nothing is written into the note.

Writes: nothing; with `--out` the report, to that file.

Needs: Python 3.8 or newer; the network, but for `--independence`, which
touches none. `forge_tools.py` beside it.

See [Research a topic](../use/research-a-topic.md).

## The conversion scripts

### doc2md.py

Converts documents or a web page by its address to Markdown, through
markitdown.

Synopsis:

```
python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>]
    [--name <name>] [--recurse] [--force] [--as-list]
    [--markitdown-path <exe>] [--dry-run] [--list-tools]
```

Forms of input, which can be mixed and repeated:

- a single file name
- glob notation, for example `"*.pdf"`
- a list file: plain text, one path or glob per line, `#` or `;` starting
  a comment, relative paths resolved against the list file's own
  directory
- a directory, with `--recurse`
- a web address (http or https): that one page is downloaded into the
  engine's `tmp/` and converted like a file. No link on it is followed.

Options:

- `-o <dir>`: the directory the `.md` files go to; by default each lands
  beside its document.
- `--suffix <text>`: inserts text before the `.md` extension.
- `--name <name>`: names the downloaded file, and so the `.md`, for a
  single address only. Without it the name is the last part of the
  address.
- `--force`: overwrites an existing `.md`, which is otherwise skipped.
- `--markitdown-path <exe>`: names the markitdown executable instead of
  resolving it from PATH.
- `--dry-run`: lists what would be converted and writes nothing.
- `--list-tools`: checks that markitdown is reachable and exits.

A name collision within one run gets `_1`, `_2` and so on. The handled
extensions are `.pdf`, `.docx`, `.docm`, `.pptx`, `.pptm`, `.xlsx`,
`.xlsm`, `.xls`, `.epub`, `.html`, `.htm`, `.csv`, `.json`, `.xml` and
`.msg`. The legacy `.doc`, `.ppt`, `.rtf`, `.odt`, `.odp` and `.ods` are
reported as unsupported: they are to be resaved as `.docx`, `.pptx` or
`.xlsx` first.

Writes: `<name>.md` beside each document, or in the directory of `-o`; a
web page it downloads, into the engine's `tmp/`. Nothing with
`--dry-run` or `--list-tools`.

Needs: Python 3.8 or newer. The conversion is done exclusively by
markitdown, resolved from PATH or named by `--markitdown-path`. The
script never installs anything. See
[Install what the forge needs](../start/install.md) and
[Register a source](../use/register-a-source.md).

### md2docx.py

Converts a Markdown render into a Word document.

Synopsis:

```
python scripts/md2docx.py <render.md> [--engine pandoc|claude]
    [--reference <styles.docx>] [--page-size A4|Letter]
    [--recipe <recipe.md>] [-o <file.docx>] [--model <model>]
```

Engines, chosen by `--engine`:

- `pandoc` (the default): a deterministic conversion, nothing
  interpreted by a model. It is the engine of `/render`.
- `claude`: the conversion is done by a model, through headless Claude
  Code with Anthropic's official docx skill. The recipe's Format section
  gives the model its instructions (`--recipe`). It is expensive and
  never the same twice. It is the engine of `/publish`.

Options:

- `--reference <path>`: a `.docx`, or a Word template `.dotx` or
  `.dotm`. pandoc takes its styles and ignores its content. Without it,
  pandoc's built-in styles apply. The claude engine takes it as the
  template it starts from.
- `--page-size A4|Letter`: A4 when absent. With `--reference` the page
  setup is the reference document's own and this option is not applied.
- `-o <file.docx>`: the output path. By default the output lands next to
  the input with the same basename.

The YAML front-matter at the top of the render is read by pandoc as
metadata and does not appear in the document. Mermaid diagrams are not
rendered: they land in the document as blocks of code. The Markdown
render stays the source of truth.

Writes: the `.docx` beside the render, or at the path of `-o`.

Needs: Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need. The script installs
nothing. See [Render an output](../use/render-an-output.md).

### md2pptx.py

Generates a PowerPoint deck from a Markdown deck definition.

Synopsis:

```
python scripts/md2pptx.py <definition.md> [--engine pandoc|claude]
    [--template <file.potx>] [--recipe <recipe.md>] [-o <file.pptx>]
    [--model <model>]
```

Engines, chosen by `--engine`:

- `claude` (the default): the conversion is done by a model, through
  headless Claude Code with Anthropic's official pptx skill. The recipe
  may carry instructions for the model. It is expensive and never the
  same twice. It is the engine of `/publish`.
- `pandoc`: a deterministic conversion, one slide per second-level
  heading, nothing interpreted by a model. It is a deck for reading, not
  for showing. It is the engine of `/render`.

Options:

- `--template <path>`: a `.potx` or `.pptx`, typically a file in a
  library project. Without it, the claude engine designs the visual style
  itself and pandoc uses its built-in one.
- `--recipe <recipe.md>`: the recipe the definition was rendered from;
  the claude engine reads its Format section.
- `--model <model>`: the model of the headless Claude Code run, `opus`
  by default; the claude engine only.
- `-o <file.pptx>`: the output path. By default the output lands next to
  the input with the same basename.

Writes: the `.pptx` beside the definition, or at the path of `-o`.

Needs: Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need and how each is installed.
The script installs nothing. See
[Render an output](../use/render-an-output.md).

### md2video.py

Makes the format file of a screenplay render: a video, or the timed
events its player plays in the browser.

Synopsis:

```
python scripts/md2video.py <render.md> --format video|html-player
    [--pace 4,8,16] [--date "<date>"] [--section <name>]
    [--name <name>] [-o <file>] [--frame <seconds> <file.png>]
```

It reads a screenplay render of the genre `screenplay`: a title card, a
card of what the viewer will see, scenes with the time of day, each with
a caption of two parts (Now, Why) and a fenced block of what the
terminal shows, and an end card. It computes the timeline from the pace
and writes one of two formats, chosen by `--format`:

- `video`: every frame painted with Pillow as a simulated terminal
  (1280x890, a monospace font for the terminal, a sans font for the
  caption band) and piped into ffmpeg (H.264, 30 fps). The same file
  comes from the same render every time.
- `html-player`: the timeline as JSON of events for the player page of
  the engine, wrapped as a script (`<name>.html-player.js`) so that the
  page can load it from a file on disk as well as from GitHub Pages.
  Where the output lands under the engine's `docs/videos/`, the player
  page is written anew with the folder's files listed and loaded.

Options:

- `--pace`: three reading rates in words a second: the principal's
  lines, Claude's answers, and the lines that only report a file. The
  default is 4,8,16.
- `--date`: the date shown in the tab bar.
- `--section`: the section of the course the video belongs to.
- `--name`: the name the list shows in the render's language, in place
  of the title card's title.
- `-o <file>`: the output path. By default the output lands next to the
  input with the render's basename.
- `--frame <seconds> <file.png>`: paints one frame of the video at the
  given second to a PNG and stops, as a check of the look.

The pace, the date and the look come from the recipe's Format section as
arguments. The render carries none of it.

Writes: `<name>.mp4` or `<name>.html-player.js` beside the render, or at
the path of `-o`; under `docs/videos/` also the player page
`index.html`; with `--frame` one PNG.

Needs: Python 3.8 or newer; `forge_tools.py` beside it. For video:
Pillow and ffmpeg on PATH. Fonts are taken from the system where they
exist, and Pillow's built-in font is used otherwise. The script installs
nothing. See
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

## The scripts for the status line, the index and the hooks

### forge-statusline.py

Prints the forge's status line for Claude Code, or switches it on or off
in a user's own settings.

Synopsis:

```
python scripts/forge-statusline.py            # the status line itself: Claude Code's JSON on stdin
python scripts/forge-statusline.py --on [--replace] [--settings <file>]
python scripts/forge-statusline.py --off [--settings <file>]
```

Forms and options:

- Without arguments it is the status line itself. Claude Code runs it at
  every refresh with the session's JSON on stdin and shows what it
  prints, two lines. The first says where the session is: the project
  last named in `/forge` or `/thread` and the session's name, the thread
  taken up while it is open (else the count of the project's open
  threads), the model and its effort, the context, the prompt cache and
  the rate limits. The second says what is unsaved: the engine with its
  last tag and the commits since, the forge's own project where it is
  cloned, and the other projects that have changes, commits not pushed
  or commits not pulled.
- `--on`: switches it on in the user's own settings, the engine's
  `.claude/settings.local.json` unless `--settings` names another file.
- `--replace`: a status line of the user's own is never replaced
  without it.
- `--off`: removes the forge's status line only.

The project and the thread are read from the commands the principal
typed, as the session's transcript holds them. That shape is Claude
Code's own and not documented, so a change of it leaves the project
out, never the line. The script reads only: no network, and no write but
its cache files. Git and the threads are read at most once in a short
interval. The status line is an optional piece, offered by `/setup` and
never in the shared settings.

Writes: its cache files in the system temp directory; with `--on` or
`--off` the status line in the user's settings file.

Needs: Python 3.8 or newer; git on PATH. `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it. See
[Switch on the status line](../use/switch-on-the-status-line.md).

### forge-scripts.py

Lists the forge's scripts, writes the list as their index page, prints
the header of one, and says which headers are out of shape.

Synopsis:

```
python scripts/forge-scripts.py
python scripts/forge-scripts.py <name>
python scripts/forge-scripts.py --write [<file>]
```

Forms:

- No argument: reads every `*.py` beside itself and prints the commands,
  one entry each, with the name and the first sentence of its header.
  Then it prints the modules the commands share, by name alone. A file
  is a command when it has a main guard.
- `<name>` (`forge-save` or `forge-save.py`): prints that script's whole
  header without running it. A hook, which takes no `--help`, is read the
  same way.
- `--write [<file>]`: writes the index, one row per command and the
  modules by name, to `.claude/reference/scripts.md` or the file named,
  its directory made where missing. Where a header cannot be read,
  nothing is written. The index is written again in the round that adds a
  script or changes a first sentence, and a test of the engine fails
  where the index and the headers differ.

Below the listing it names every command whose header is out of shape,
with what is wrong. The shape:

- The header opens `<name>.py - <what it is for>`.
- It carries SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS and EXAMPLES under
  those names and in that order, EXAMPLES last and any further section
  between them.
- WHAT IT DOES opens with the line `Writes:`, what the script writes or
  `nothing`.
- Every option the script gives its parser by `add_argument` stands in
  the SYNOPSIS.
- The parser is made by `forge_tools.parser`, so that `--help` prints the
  header.

The options are read from the code as it is written, and one taken
another way is not seen. Whether a first sentence names every job of its
script, and whether a `Writes:` line is true, no program can say. Exit
code 0; 1 where a file has no header or cannot be read as Python, where
a header is out of shape and where no script carries the name given; 2 on
a usage error. See [Add a script](../extend/add-a-script.md).

Writes: nothing; with `--write` the index of the scripts,
`.claude/reference/scripts.md` or the file named.

Needs: Python 3.8 or newer. `forge_docs.py` and `forge_tools.py` beside
it. No model, no git, no network. It runs none of the scripts and
imports none: it reads their text.

### hook-walkthrough.py

The UserPromptSubmit hook of the engine. It repeats the one-item
walkthrough rule at every prompt.

Synopsis:

```
python scripts/hook-walkthrough.py    # no arguments; run by Claude Code at every prompt
```

What it answers: Claude Code runs it on every user prompt and adds its
standard output to the context of that turn. It prints two lines on the
walkthrough: the rule that must hold in a long conversation, the verdict
line that closes every proposition included, and the pointer to the skill
that holds the full shape. Then it prints lines of conduct:

- use the forge's scripts, found through their index, read once in a
  conversation before anything else is done
- run the forge's skill at once wherever one covers what is asked
- explain and ask before running a command of one's own
- change nothing that was not agreed and approved
- close every question that asks the principal to decide as a
  proposition by the verdict line, a yes with a question in it being `q`

It reads nothing, writes nothing, takes no arguments and is independent
of the working directory. `.claude/settings.json` invokes it in exec form
and hands it its own path through the `${CLAUDE_PROJECT_DIR}`
placeholder.

Writes: nothing.

Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

### hook-git.py

The PreToolUse hook of the engine on the Bash tool: the wall between
reading git and writing it.

Synopsis:

```
python scripts/hook-git.py            # as a hook: the tool's JSON on stdin
python scripts/hook-git.py --judge    # one command on stdin, the verdict printed
```

What it answers: Claude Code runs it before every Bash command Claude
sends. It reads the command from the hook's JSON on stdin, splits it at
the shell's separators and judges every part that calls git:

- A reading verb (status, log, diff, show, fetch and the like) with
  reading flags: allow.
- The commands that finish a conflict and its step: ask, so that Claude
  Code puts the command to the principal and runs it on his yes. They
  are `add` without `--force` and without the interactive flags,
  `rebase --continue` and `rebase --abort`, `merge --continue` and
  `merge --abort`, `merge <branch>` with one name and no flag, and
  `checkout --ours` or `--theirs` on a file. An ask holds in the
  automatic permission mode, and a deny holds in every mode.
- Everything else: deny, with the script of the forge to use instead
  where one exists. Denied are the writing verbs, a verb the script does
  not know (an alias among them), a reading verb with a writing flag
  (`branch -d`, `tag v1`, `config` with a value, `log --output`,
  `fetch --prune`), a global option that changes how git runs (`-c`,
  `--git-dir`, `--work-tree`, `--exec-path`), git inside another command
  (`xargs`, `sh -c`, a substitution) and a part the script cannot read.

A part that is not git is left to Claude Code. The hook answers deny
where any part is a git it refuses, ask where none is refused and one is
an asking git, allow where every part is a reading git, and nothing
otherwise. The reason of a deny names the rule and the door: the scripts
in `scripts/` are the door to a write of git, and the ask is the one
exception for the step of a conflict. The PowerShell tool stays closed to
git whole by a deny rule, so that there is one parser and one door.

The hook reads no file and writes nothing. It is for Claude's tools
alone: the principal's own git from the shell is his.

Writes: nothing.

Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

## The documentation scripts

The three documentation scripts serve the run of
[Generate the documentation](../use/generate-the-documentation.md): the
state script prepares the writers' tasks, the index script derives the
index from the map, and the check script verifies the pages. None of
them uses a model.

### docs-state.py

Computes the state of every page of the documentation from the content
of its inputs, and prepares the writers' tasks.

Synopsis:

```
python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
python scripts/docs-state.py <map> --previous <path>   # the map as last committed, for the planner
```

Forms and options:

- With `--tasks <tmp-dir>`: reads the documentation map and, for every
  entry, hashes the entry's text (its `state` line excepted) together
  with the content of every input the entry names. An input is a whole
  file, or the part of a file named after `#`, hashed as that part. The
  writer's definition and the documentation contract are hashed with the
  inputs, with their whitespace normalised. The page at the entry's path
  carries in its front-matter the hash it was made from, `inputs-hash`.
  The two are compared and the entry's `state` is set in the map.
- `--date YYYY-MM-DD`: the date written into the tasks.
- `--previous <path>`: writes the map as git last committed it to
  `<path>` and prints the path, or prints `none` where the map was never
  committed or the project is outside git. It does this and stops.

States of an entry:

| State | Meaning |
|---|---|
| `new` | no page at the path |
| `regenerate` | a page exists and its hash differs, because an input or the entry changed |
| `keep` | a page exists with the same hash |
| `remove` | a page under the documentation directory that no entry names, or the page of an entry the planner marked `remove` (the index `README.md` excepted); such an entry keeps its state and gets no task |

For every `new` or `regenerate` entry one task file is written to
`<tmp-dir>`: the engine root, the page's path, the date, the version the
page is made for, the hash the page is to carry, the entry verbatim and
the links of the pages it links to, ready to copy. The task is a
writer's whole prompt. An input the map names and the disk does not have
is reported and hashed as missing, and the page is regenerated. The
state is computed, never judged. The script rewrites only the
`- state:` line of each entry and leaves the rest of the map byte for
byte.

Writes: the `- state:` lines of the map and the task files in
`<tmp-dir>`, every `*.md` there removed first; with `--previous` only
the file at `<path>`.

Needs: Python 3.8 or newer. `docs_map.py` beside it. Nothing else.

### docs-index.py

Derives the documentation index from the documentation map.

Synopsis:

```
python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]
```

It writes `<docs-dir>/README.md`: one line per page, grouped by section
in the order of the outline (start, use, about, extend, reference), each
line the page's title linked to its relative path and the entry's `line`.
Before the sections stand the reader paths of the map, each page a link.
After them stands a section Articles where `<docs-dir>/articles/` holds
any file, each file's title linked with its first paragraph as its line.
The front-matter of the index names the map as its one input and carries
the version of the owning project's intent. The opening paragraph is
fixed text of this script. The output is deterministic, the same map and
the same articles giving the same index, and no model is involved. The
index is never edited by hand. It is run by `/document`.

Writes: `README.md` of `<docs-dir>`, the index.

Needs: Python 3.8 or newer. `docs_map.py` beside it. Nothing else.

### docs-check.py

Checks the generated documentation against its map and the rules of a
page, or scans one file for instance facts.

Synopsis:

```
python scripts/docs-check.py <map> <docs-dir> [--fact PATTERN ...]
python scripts/docs-check.py --file <path> [--fact PATTERN ...]
```

Forms:

- `<map> <docs-dir>`: verifies the pages and prints every failure with
  its file and line:
  - every entry of the map not in state `remove` has its page, and no
    page lies in the directory that the map does not name (the index
    `README.md` excepted)
  - every relative link to a `.md` file resolves
  - no long dash (em or en) in the prose of any page; a code span and a
    fenced block are exempt
  - every page opens with a front-matter
  - no instance fact: the values of `CLAUDE.local.md` at the engine root
    (every word of four letters or more in a value, looked for outside
    web addresses), any e-mail address but a placeholder at `example.*`,
    any absolute path of a machine (a drive letter, a user's home
    directory), and every `--fact` pattern given
- `--file <path>`: scans one file for instance facts only: the values of
  `CLAUDE.local.md`, an absolute path of a machine and the `--fact`
  patterns. No map, no links, no dash and no e-mail rule. It is the scan
  `/render` runs on a render it has just written, and a render may carry
  an address its recipe fixes.
- `--fact PATTERN`: an extra pattern to look for, repeatable.

Exit code 0 when everything holds, 1 when anything fails. The check
mends nothing: a page that fails is regenerated by the documentation
command, never edited by hand. The script carries no name, address or
host of its own. A match is reported with its line, so that a false hit
is seen and the rule, not the page, is adjusted.

Writes: nothing.

Needs: Python 3.8 or newer. `docs_map.py` beside it. Nothing else. See
[Render an output](../use/render-an-output.md) for the render that runs
the one-file scan.

## The shared modules

Imported by the commands and never run:

- `docs_map.py`: the one reader of the documentation map, shared by the
  three documentation scripts, with the reader of an input named by a
  part (a section, an item by its ID or a block by its bold label).
- `forge_check.py`: what the mechanical checks share, a finding and its
  report in the shape of the check contract, the front-matter keys a
  template owns, the line numbers of a file and the kinds of the
  versioned documents.
- `forge_docs.py`: what the scripts that read the documents of a project
  share, the front-matter of a file, the records of a history companion,
  the tables of a hand-kept ledger, the entries of a resource index and
  the threads.
- `forge_repos.py`: what the git scripts share, the engine root, the list
  of repositories to visit, running git, the state of a repository
  against its origin, what waits on GitHub and how what GitHub ran
  ended, the global git configuration and coloured output.
- `forge_tools.py`: what the conversion scripts share, finding an
  external tool on PATH, resolving paths, running a tool, the headless
  Claude Code run, the console set to UTF-8, and the parser of a command
  whose `--help` prints the script's header.

## Portability

The scripts are the only platform-bound layer, and they are written to
run unchanged on Linux and macOS: Python 3.8 or newer, run as
`python scripts/<name>.py`, with `python` on PATH as their one
prerequisite (a system that has only `python3` gives it that name), with
paths composed with `pathlib` and external tools (`git`, `markitdown`,
`pandoc`, `claude`) resolved from PATH.

The tests run in CI at every push on Linux and Windows. See
[Run the tests](../use/run-the-tests.md). The conversions are tested for
their failure without the tool alone, and the per-prompt hook is a
writing rule still, not a claim, until a run says otherwise. Nothing has
run on macOS: for it the whole set is the writing rule alone.

## See also

- [Install what the forge needs](../start/install.md): installing what the scripts need.
- [Generate the documentation](../use/generate-the-documentation.md): the run the documentation scripts serve.
- [Render an output](../use/render-an-output.md): the render that runs the conversions and the one-file scan.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md): the job `md2video.py` serves.
- [Read the history of an item](../use/read-the-history-of-an-item.md): the command behind the history script.
- [Migrate a project](../use/migrate-a-project.md): the command behind the migration script.
- [Settle a conflict](../use/settle-a-conflict.md): the step the save script leaves standing.
- [Research a topic](../use/research-a-topic.md): the command behind the engine and the citation scripts.
- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): the command behind the GitHub script.
- [Switch on the status line](../use/switch-on-the-status-line.md): the status line and how it is switched on.
- [Run the tests](../use/run-the-tests.md): the tests the scripts are changed with.
- [Versioning and history](../about/versioning-and-history.md): why a record is appended by a script and never by an edit.
- [Add a script](../extend/add-a-script.md): writing a script of one's own, its header and its row in the index.
- [Add an engine](../extend/add-an-engine.md): adding a row to the engine table.
- [Register a source](../use/register-a-source.md): the command behind the conversion of a file or a web page.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
