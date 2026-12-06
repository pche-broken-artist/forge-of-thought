---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 62910e16d34177b4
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
  - scripts/hook-scripts.py
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
  - scripts/docs_map.py
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#GitHub
  - projects/forge/10-intent.md#POS.0830
---

# Scripts

This page lists every script of the forge with its synopsis, its
options and forms, and what it needs installed. It is for the user who
looks for the script a job calls for and for the extender who writes
one. A term of the forge is explained in the
[Glossary](glossary.md); how to install what the scripts need is in
[Install what the forge needs](../start/install.md).

## How the scripts are found and run

The index of the scripts is made from the headers of the scripts by
`python scripts/forge-scripts.py --write` and is never edited by hand.
`python scripts/forge-scripts.py <name>` prints one script's whole
header without running it. A script is run as
`python scripts/<name>.py`.

Every script that takes a project takes it by its slug or by the path
of its directory. In the git scripts the word `forge` names the whole:
the engine and the forge's own project where it is cloned beside it.

Whatever calls `gh` serves GitHub alone and belongs to development.
Such a call goes through the shared module of the repositories,
`forge_repos.py`, and is made by `forge-github.py`, `forge-ci.py` and
`forge-status.py`.

## The scripts at a glance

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
| `forge-github.py` | read one issue or discussion of a repository on GitHub with its comments, post one reply to it, or make the GitHub release of a tag with its announcement; nothing else on GitHub |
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
| `hook-git.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: the wall between reading git and writing it, and git kept to the Bash tool |
| `hook-scripts.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: the scripts that run without asking are the ones git has as committed |
| `hook-walkthrough.py` | UserPromptSubmit hook of the engine: repeats the one-item walkthrough rule at every prompt |
| `md2docx.py` | convert a Markdown render into a Word document: the plain document with pandoc, or the designed one through headless Claude Code |
| `md2pptx.py` | generate a PowerPoint deck from a Markdown deck definition: the designed deck through headless Claude Code, or a plain deck through pandoc |
| `md2video.py` | make the format file of a screenplay render: a video, or the timed events its player plays in the browser |

Modules the commands share, imported and never run: `docs_map.py`,
`forge_check.py`, `forge_docs.py`, `forge_repos.py`, `forge_tools.py`.

## The git scripts

### `forge-save.py`

**What it does.** Saves the engine and every project that is a
repository of its own: it commits every change and pushes. The engine
and the projects under `projects/` are separate git repositories. A
project directory without a repository is skipped with a note (bare
form) or refused (slug form). A directory the engine tracks is the
engine's and is passed over.

**Synopsis.**

```
python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]
```

**Forms and options.**

- No argument: every repository with changes, each with its own commit.
- A slug or a path: that one repository. `forge` saves the engine and
  the forge's own project, each its own commit, one message for both.
- `-m MESSAGE`: the message, given in the command.
- `-F FILE`: the message, a subject and after a blank line a body, read
  whole from the file. Both `-m` and `-F` at once are refused.
- No message given: the script makes one, `save N file(s)`, with the
  files in the body, one to a line. After the commit it prints the
  subject alone.
- `--tag NAME`: the commit is tagged and the tag pushed with it. One
  repository only, so a slug is required. Where there is nothing to
  commit, the current head is tagged. With `forge` the same name goes
  on both repositories. An existing tag is refused.

**Rebase, conflict and refusal.**

- Per repository the script stages everything, commits and, where an
  origin is configured, pushes.
- Only where the remote's branch has moved on as well, so that the
  histories diverged, the remote changes are integrated first by
  rebase.
- A branch that is merely ahead is pushed as it stands, so that a merge
  made by hand keeps its merge commit.
- A clean repository that is ahead of its upstream is pushed the same
  way. A branch with no upstream reaches the remote with its first
  commit.
- A rebase that conflicts is left standing, the commit made and nothing
  lost. The script prints the files in conflict and the step that
  follows, which is described in
  [Settle a conflict](../use/settle-a-conflict.md). Running the script
  again then pushes the clean repository that is ahead.
- A repository with a rebase or a merge already in progress is refused
  before anything is staged, so that conflict markers are never
  committed.
- Without an origin the commit is kept locally and reported.
- The script never sets an identity or a remote, never initialises a
  repository, never uses `git add -f` and never `git clean`.

**Writes.** Git of the engine and of the projects: every change
committed, a tag where asked, the commits rebased onto the origin and
pushed.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-pull.py`

**What it does.** Pulls the engine, which is its upgrade channel, and
every project that has an origin, fast-forward only.

**Synopsis.**

```
python scripts/forge-pull.py [slug | path]
```

**Forms and options.**

- No argument: the engine, then every project with an origin.
- A slug or a path: that one repository. `forge` means the engine and
  the forge's own project beside it.
- A repository with unsaved changes is not touched: it is reported and
  skipped (bare form) or refused (slug form).
- A project without a repository or without an origin is reported and
  skipped.
- A repository whose history has diverged from its origin is refused
  and nothing is pulled. The script never merges on its own.
- An origin that could not be reached is said as "unreachable", with
  git's own reason. The others are pulled as if it were not there, and
  the run ends with an error naming every repository it could not
  reach.
- A branch the origin does not have ("no upstream") has nothing to pull
  and is no error. "Diverged" is said only of histories that diverged.

**Tags.** Of an origin that was reached the script fetches every tag,
since git brings a tag by itself only with the commits a fetch
downloads and a release tagged on GitHub sits on a commit the clone
already has. The new tags are named. An existing tag is never moved. A
tag the origin has elsewhere is said with git's reason and left.

**After a pull** it prints where the repository moved from and to
(before and after, each a hash and a subject) and the subjects of the
commits between, so that the releases crossed can be read off and
their Action required lines looked up in `RELEASE-NOTES.md`.

**Writes.** Git and the working tree of every repository it pulls.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-status.py`

**What it does.** Reports the git state of the engine and of every
project, and with `--remote` also the state against the origin, what
waits on GitHub and how its runs ended.

**Synopsis.**

```
python scripts/forge-status.py [slug | path] [--remote]
```

**Forms and options.**

- No argument: the engine and each project. A slug or a path: that one
  repository. `forge` means the engine and the forge's own project
  beside it.
- `--remote`: also fetches each origin and reports the branch against
  it. Without the flag the script touches no network.

**What it prints.**

- First, the global configuration file git actually reads, and the
  registration of the merge driver ours in it: "ok", or the keys that
  are missing. An unregistered clone silently falls back to a conflict
  on the derived files.
- Per repository, these lines:
  - unsaved changes, or "clean";
  - the branch;
  - the last commit;
  - the origin, or "no origin", or "not under git";
  - a user name or e-mail set in the repository itself, which wins over
    the per-host identity and which the forge never sets.

**States against the origin** (with `--remote`, on the `remote:` line).

- "up to date"
- "behind N"
- "ahead N"
- "diverged (ahead N, behind M)"
- "no upstream": the origin was reached and has no such branch.
- "unreachable", with git's own reason: the origin could not be
  reached. A state is said only of an origin the script has just seen.
  The script goes on to the next repository and ends green.

**The `to main:` line.** For a repository on a branch other than main,
`--remote` adds a `to main:` line under it. It says "ahead N, behind
M": the commits the branch has that the origin's main lacks and those
main has that the branch lacks, which is what a merge into main will
meet. Where the origin's main was not reached it says "could not be
read", with git's own reason. On main the line is left out. The merge
itself stays git's.

**The `github:` and `ci:` lines.**

- With `--remote` the script also tries to read what waits on GitHub
  outside git, through `gh`. A `github:` line under the `remote:` line
  gives the open pull requests, the open issues and the discussions
  nobody of the repository has answered, one line each. What keeps it
  from reading (no `gh`, an origin that is not GitHub, no login, no
  network) is one line saying so, and the script goes on.
- Below it, where GitHub ran anything on the commit the origin's branch
  stands at, a `ci:` line says how it ended: passing, failing or
  running. A failed job is named with its workflow, the step it stopped
  at and what says why. An open pull request's line ends with the state
  of its own.
- The waiting for a run that has just begun belongs to `forge-ci.py`.

**Writes.** Nothing; with `--remote` git's record of each origin, by a
fetch, the working tree untouched.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it. `gh` on PATH and logged in for the `github:` line.

### `forge-ci.py`

**What it does.** Says how what GitHub ran on the head of a
repository's origin ended, and waits for it where asked. It fetches
nothing: it takes the commit the origin's branch stood at when git last
saw it and reads through `gh` how what GitHub ran on it ended. This
serves the reading after a push in `/save` and `/release`.

**Synopsis.**

```
python scripts/forge-ci.py [slug | path] [--wait] [--limit <minutes>]
```

**Forms and options.**

- No argument: the engine and every project that is a repository. A
  slug or a path: that one. `forge` means the engine and the forge's
  own project beside it.
- `--wait`: asks again every quarter of a minute until no job is
  running, then says how they ended. A repository that carries
  workflows and shows no job yet is waited for as well, for the two
  minutes GitHub may take to start one.
- `--limit <minutes>`: after this many minutes (20 where not given)
  the script says that jobs still run and ends.

**What it says.** One of passing, failing, running or none. A failed
job is named with its workflow and the step it stopped at, and below it
stands what says why: what GitHub noted at the job, or the part of the
job's log that says it. Everything GitHub ran on the commit is read, a
deployment as much as a test.

**Refusals.** None: a state said is no failure of the report, so the
script ends green whatever the jobs did. Whatever keeps it from reading
(no `gh`, no login, no network, an origin that is not on GitHub) is one
line saying so. A repository without an origin, without an upstream or
with nothing run on its head is said in a line and passed.

`forge-ci.py` is not `forge-check.py`, which runs the mechanical
clauses of the forge's own checks on a project.

**Writes.** Nothing.

**Needs.** Python 3.8 or newer; git on PATH; `gh` on PATH and logged
in; `forge_repos.py` and `forge_tools.py` beside it.

### `forge-branch.py`

**What it does.** Switches one repository to a branch, creating it from
the current state where it does not exist, or reports which branch the
repository is on. Branches are voluntary: whoever wants one gets it
through this script. Merging, deleting and pushing branches stay with
git. A new branch reaches the remote by the first `forge-save.py` made
on it, and a release is made from main only.

**Synopsis.**

```
python scripts/forge-branch.py <slug | path> [branch]
```

**Forms and options.**

- With a branch name: switches to that branch, creating it where
  missing. `main` switches back.
- Without a name: reports the current branch and lists the branches the
  repository has.
- The repository is named by its slug or the path of its directory.
  `forge` means the engine and the forge's own project beside it, both
  switched together. There is no bare form.
- Unsaved changes stop the switch: save first, then switch.

**Writes.** Git of one repository where a branch is named: the branch
made where missing and checked out. Nothing where it only reports.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-clone.py`

**What it does.** Brings an existing project into the forge by cloning
its repository into `projects/<repository name>`. The directory name
falls out of the address, and an existing directory is never
overwritten. The script sets no commit identity and carries no
identity and no address. Afterwards it reports facts: the last commit,
the origin, the commit identity git resolves for the fresh clone and
the project file, its kind and language, or what a project without the
file is. A project with neither project file nor ledger was not
scaffolded by the forge, which is a fact and not a defect.

**Synopsis.**

```
python scripts/forge-clone.py <url>
```

**Writes.** A new directory under `projects/`, the clone of the
repository.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-config.py`

**What it does.** Shows or sets the global git configuration the forge
needs, through `git config --global` alone, so that every read and
write lands in the file git itself reads, wherever that lies. The
script names no path to it. On a machine where the file differs from
place to place the configuration is made once in each place, and
`forge-status.py` says where it is missing.

**Synopsis.**

```
python scripts/forge-config.py
python scripts/forge-config.py --register [--zdiff3]
python scripts/forge-config.py --guard [--unset-identity]
python scripts/forge-config.py --identity <host> <name> <email> [--replace]
```

**Forms and options.**

- Bare: shows what is there (the file git reads, the registration of
  the merge driver ours, the guard, a global identity and the per-host
  identity stanzas) and changes nothing.
- `--register`: the merge driver ours and the settings it needs, once
  per place. They are:
  - `merge.ours.driver true`
  - `merge.renormalize true`
  - `rebase.backend merge`
  - `rerere.enabled true`

  `--zdiff3` adds `merge.conflictStyle zdiff3`. The settings hold for
  every repository the configuration serves.
- `--guard`: sets `user.useConfigOnly true`. It bites only once no
  global user name or e-mail is left. `--unset-identity` removes them.
- `--identity <host> <name> <email>`: writes the two include stanzas of
  one host, one for the https form and one for the ssh form of its
  address, each pointing by a path relative to the global file at
  `.gitconfig-<host>`, and then that file with the name and e-mail,
  where it is missing. A stanza that carries another path and an
  identity file that carries another name or e-mail are reported and
  left. `--replace` rewrites them.

A key that already carries the value asked is reported and left. A key
that carries another value is reported and left as well, never
overwritten, unless `--replace` is given for an identity. Values are
compared as git stores them, so a name differing in a diacritic
differs.

**Writes.** The user's global git configuration and, with
`--identity`, the identity file beside it. Nothing when run bare.

**Needs.** Python 3.8 or newer; git 2.36 or newer on PATH;
`forge_repos.py` and `forge_tools.py` beside it.

## The scripts on a project's documents

### `forge-history.py`

**What it does.** Prints the history of one item of a project, by its
ID, as one timeline, gathered from the history logs, their archives and
the places that cite it. No model is involved. The command behind it is
described in
[Read the history of an item](../use/read-the-history-of-an-item.md).

**Synopsis.**

```
python scripts/forge-history.py <ID> <slug | path> [--full]
```

**Forms and options.**

- `<ID>`: an item's ID, or a short form such as `pos580`, read as
  `POS.0580`.
- `<slug | path>`: the project; `forge` is the engine's own project.
- `--full`: prints every `Was` in full, where it is otherwise shortened
  to its first sentences.

**What it prints.**

1. Today: the file that holds the item and its wording.
2. Timeline: one line per event, oldest first, with its version, its
   date where the log has one and what happened: born, changed, closed,
   removed, approved, mentioned by another item, or archive. A record's
   reason follows its line. Its Action and its Was follow as marked
   lines.
3. Cited today: every other place in the project that names the ID, as
   file and line.

An ID with no item and no record is said so. The pages of `docs/`, the
map, the renders, the resources and `tmp/` are never searched.

**Writes.** Nothing.

**Needs.** Python 3.8 or newer; `forge_repos.py` and `docs_map.py`
beside it.

### `forge-report.py`

**What it does.** Gives a reviewer's report its unique name by renaming
the file in place. The command that files a report writes it under its
date, kind and name and then calls this script with the file's path.
The script adds the local time to the minute and the first four hex
characters of the SHA-256 of the file's bytes, and prints the new path.
No model, no git.

**Synopsis.**

```
python scripts/forge-report.py <path>
```

**Refusals** (exit 1, the reason printed):

- a path that is not a file;
- a name that already carries the time and hash tail;
- a name that ends in a run number;
- a target name that exists.

The script changes no name but the one it was given.

**Writes.** The name of the one file given, renamed in place.

**Needs.** Python 3.8 or newer. Nothing else.

### `forge-record.py`

**What it does.** Appends one record to a history companion, or one
decision to a project's `decisions.md`, at the end of the file and
nowhere else. The histories and the decisions are append-only, so this
script is the way such a write is made; see
[Versioning and history](../about/versioning-and-history.md). No model,
no git.

**Synopsis.**

```
python scripts/forge-record.py history <project> <document>
    --subject <subject> --kind <kind> [--reason <text> | --reason-file <path>]
    [--action <text>] [--was <text> | --was-file <path>]
    [--instance <path>] [--dry-run]
python scripts/forge-record.py decision <project>
    --title <line> (--decision <text> | --decision-file <path>)
    (--reason <text> | --reason-file <path>)
    [--verdict "<ID> rejected"]... [--instance <path>] [--dry-run]
```

**Forms and options.**

- `history`: takes the versioned document by its path inside the
  project and writes to its companion beside it, which must exist. The
  record carries the date today, the version the document's header
  carries now, the author, the subject, the kind, the reason, the
  Action and the Was.
- `decision`: writes the next decision of the project's sequence, ten
  above the highest, with the Decision and the Reason wrapped at 72
  columns.
- `--kind`: one of created, changed, closed, removed, approved.
- `--action`: what the user must do after the change.
- `--instance <path>`: the instance file the author is read from, where
  not the one at the engine root. The author is its `Author:` handle.
  Where it gives none, the script refuses and names `/setup`.
- `--dry-run`: prints what would be written and writes nothing.
- Options that take a long text from a file: `--reason-file`,
  `--was-file` and `--decision-file` read the field from a file in the
  engine's `tmp/`. The lines of a paragraph are joined by a space and
  the paragraphs of a `Was` are divided by `<br>`. A field given both
  ways is refused.

**Refusals** (exit 1, the reason printed, the file untouched):

- a project, a document or a companion that does not exist;
- a kind outside the five;
- a record other than created without a reason, and a created record
  with one;
- a line break in any field;
- the field separators inside the subject, the kind, the reason or the
  action, since they would break the record's fields (a `Was` comes
  last and may carry them).

The line endings of the file are kept, and a file that does not end in
a line break gets one first. After the write the script reads the last
record back and refuses if it is not the one it wrote.

**Writes.** One record at the end of a history companion, or one
decision at the end of `decisions.md`. Nothing with `--dry-run`.

**Needs.** Python 3.8 or newer; `forge_docs.py`, `forge_repos.py` and
`forge_tools.py` beside it; the instance file, for the author.

### `forge-ledger.py`

**What it does.** Makes the ledger of a project at read time from its
documents, in the shape of the ledger template with the template's
comments kept. The ledger is the table of the state of the project's
documents. The script reads:

- the project file;
- the headers of the artefacts;
- the histories;
- the decisions;
- the index of the sources;
- the research notes and the bundles of research;
- the reviews and the challenges;
- the provenance of the renders and of the documentation index;
- the published companions;
- the work specifications;
- the threads;
- the archive of the ledger.

Dependencies are the citations of another project's documents. An
unparsable file is a line `unparsed: <file>:<line>` in the header,
never a crash, and the exit code is 0.

**Synopsis.**

```
python scripts/forge-ledger.py <slug | path> [--out PATH]
```

**Forms and options.**

- `<slug | path>`: the project; the slug `forge` is the engine's own
  project.
- `--out PATH`: the ledger goes to that file in place of `ledger.md`.
- On a project of the current shape whose ledger is out of git's index,
  the script writes `ledger.md`.
- On a project of the shape before the migration, and where the ledger
  is tracked by git, `ledger.md` is the hand-kept ledger and is never
  written: the script prints to standard output or to `--out`, the dry
  run of a real project going to `tmp/`.

**Writes.** `ledger.md` of the project, or the file of `--out` in its
place; nothing where `ledger.md` is hand-kept or tracked by git.

**Needs.** Python 3.8 or newer; git on PATH; `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it; the ledger template.

### `forge-migrate.py`

**What it does.** Brings one project to the shape today's engine
reads. The command behind it is described in
[Migrate a project](../use/migrate-a-project.md). The shape is a set of
marks, one per step, and never an engine version in the project.

**Synopsis.**

```
python scripts/forge-migrate.py <slug | path>            # dry run
python scripts/forge-migrate.py <slug | path> --apply    # perform
python scripts/forge-migrate.py <slug | path> --undo     # take back
python scripts/forge-migrate.py <slug | path> --comments [--apply]
python scripts/forge-migrate.py <slug | path> --blocker [--apply]
```

**Forms.**

- No flag: a dry run. It prints the marks and, for every step still
  missing, what it would change. It writes nothing.
- `--apply`: runs the missing steps, each verifying its own mark
  afterwards. The order of one run is A, B0, B, C1, D. A library takes
  A, B0, B and D. It commits nothing; `/save` follows.
- `--undo`: takes back the last `--apply` from the script's own
  manifest in the engine's `tmp/`. Changed and deleted tracked files
  are restored from the index, created files are removed, the ledger is
  put back into the index and the `.gitignore` line is taken out.
- `--comments`: a step of its own, run on the owner's word, with no mark
  and never a condition of a write. In every file made from a template
  that is not immutable, the skeleton's comment is replaced by the one
  line that names the skeleton. A file without the comment gets the
  line where the skeleton has it. Dry without `--apply`.
- `--blocker`: a step of its own of the same kind. In the documents of
  the chain and the Markdown files of `work/`, a TBC that says whether
  it blocks in the wording before is brought to the one mark in its
  brackets: `blocks estimation: X` becomes `blocker: X`, and
  `Blocks realisation: X.` at the end of an item moves into the
  brackets as `; blocker: X`. An item that cannot be changed safely is
  printed and left for the hand. Dry without `--apply`.

**The steps and their marks.**

- A: the fields that change with an operation leave the headers of the
  artefacts, the specifications, the recipes, the indexes and the map.
- B0: the project file exists, made from its template.
- B: what only the ledger knew becomes records, the hand-kept ledger is
  copied as it stands to the immutable ledger archive, and `ledger.md`
  is taken out of git's index and put into the project's `.gitignore`.
  A Waiting line without an ID is printed for the principal, the person
  whose thinking is forged, since it has no home in records.
- C1: the threads file is cut into one file per thread. What follows
  the last thread and is not a thread is printed, and the old file is
  deleted from the tree.
- D: `.gitattributes` exists, made from its template.

**Refusals.** `--apply` refuses, where the project is a repository of
its own:

- a working tree with unsaved changes to tracked files;
- a branch behind or diverged from its origin;
- an origin that could not be reached;
- any branch but main.

A project outside git gets none of these refusals. The forge runs no
git on it, the way back is the backup its user takes before `--apply`,
`--undo` refuses there, and a run that stops midway is finished by
running it again. The author of every record it writes is the handle of
the instance file; without it the script refuses.

**Writes.** Nothing in a dry run. With `--apply` the files of the
project its steps change, git's index for `ledger.md` and the manifest
in the engine's `tmp/`; with `--undo` it restores them from git.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` and
`forge_tools.py` beside it; the templates of the project file, the
thread and the git attributes.

### `forge-check.py`

**What it does.** Runs the mechanical clauses of one check, the ones
that are a comparison of files, as a program instead of a model. It
prints a report in the shape of the check contract: the verdict line,
the findings ranked by severity, each with its place, the rule with its
owner and one fix, marked as an immediate fix where it is pure
bookkeeping. No ID is given, since the command that runs a check
numbers and files a report. A section "Left to reading" closes the
report and names the clauses the script does not verify.

**Synopsis.**

```
python scripts/forge-check.py light <slug | path> [--out PATH]
```

**Forms and options.**

- `light <slug | path>`: the bookkeeping of one project.
- `--out PATH`: the report is written to that file instead, its
  directory made where missing.
- The exit code is 0 always; the report is the result.

**Writes.** Nothing; with `--out` the report, to that file.

**Needs.** Python 3.8 or newer; git on PATH (the ledger asks it about a
closed thread); `forge_check.py`, `forge_docs.py`, `forge_repos.py`,
`forge_tools.py` and `forge-ledger.py` beside it; the templates.

## The scripts on research

### `forge-engine.py`

**What it does.** Runs one packet on a model of another family and
brings its answer back as a note. It is the command-line adapter of the
forge: one script and one table of engines, the login being the user's,
made once outside the forge in the engine's own tool. The forge carries
no key, account or configuration. The command behind it, and behind the
citation script below, is described in
[Research a topic](../use/research-a-topic.md); how a row is added to
the table is in [Add an engine](../extend/add-an-engine.md).

**Synopsis.**

```
python scripts/forge-engine.py <engine> --packet <dir> --out <file>
    [--model <word>] [--effort low|medium|high|xhigh|max]
    [--timeout <seconds>] [--schema <file.json>] [--allow-all]
    [--sandbox] [--no-profile] [--prompt <text>]
```

**The table of engines.** One row each; a new engine is a row and its
pair in the table of commands.

| Engine | Tool | Version floor | Envelope |
|---|---|---|---|
| `antigravity` | `agy` | 1.1.1 | status, response, usage, duration, number of turns; the model is not in it, so the `--model` word is recorded |

Further rows, for the tools `codex`, `claude` and `copilot`, are to be
added when wanted.

**What happens.**

1. It finds the engine's tool on PATH and checks its version against
   the floor; it refuses below it.
2. It reads the packet folder, which must hold `packet.md`, the whole
   context of the run. The engine is given that folder as its workspace
   and runs in it, under the project's `tmp/`, never the forge root.
3. It gives the engine a profile of its own for the run, kept in the
   folder above the packet as the run's record: a copy of the user's
   settings with permissions added. It allows reading web addresses. It
   denies commands, file writes and file reads for every entry of the
   engine root but `tmp/`. The engine is started with its home pointing
   at that profile, and the user's global settings are not touched.
   `--no-profile` runs without it, for a trial of the engine alone.
4. It records a fingerprint of every file in the packet folder, runs the
   engine once, non-interactively, with a JSON envelope asked for and a
   time limit set, and compares the folder afterwards. A run that
   changed or added anything in it is refused and nothing is filed.
5. It reads the envelope. The status must say success and the response
   must be non-empty. The envelope is saved beside the packet and the
   run folder is kept.
6. It writes the answer to `--out` as a note, with the engine, the
   model, the usage, the run and an immutable status in its
   front-matter, or a front-matter made where the answer has none.

**Flags.**

- `--prompt`: the one sentence the engine is started with. The default
  tells it to read `packet.md` in the workspace and do exactly what it
  says.
- `--allow-all`: passes the engine's flag that approves every tool
  call, needed when the engine's web tools would otherwise wait for a
  permission nobody can give in a headless run.
- `--sandbox`: passes the engine's sandbox flag where it has one.
- `--no-profile`: no per-run profile, a trial and never a research.
- `--schema`: a JSON schema file the final answer must follow; off by
  default.
- `--timeout`: seconds for the run, 1800 by default, passed to the
  engine where it has a flag and enforced a minute later here.
- `--model` and `--effort`: the model word and the effort level.

**Exit codes.**

- 0: the note was written.
- 1: a refusal, with the reason on standard error (tool missing,
  version below the floor, packet without `packet.md`, the folder
  changed by the run, the envelope unreadable, the answer empty). The
  engine's own non-zero exit is reported with its standard error.

**Writes.** The note at `--out`; the envelope of the run into the packet
folder; the engine's profile into the folder above it.

**Needs.** Python 3.8 or newer. The engine's own tool on PATH, at or
above the floor, with the user's login made once in that tool
(`agy` for antigravity). `forge_tools.py` beside it.

### `forge-cite.py`

**What it does.** Checks that every web address a research note cites
opens, before the note is filed, or measures how far the notes of two
engines in a research bundle are independent. The command behind it is
described in [Research a topic](../use/research-a-topic.md). It does
not judge content, does not open paywalls and does not check a quote
against its page. Nothing is written into the note.

**Synopsis.**

```
python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20]
    [--out <report.md>]
python scripts/forge-cite.py --independence <bundle-dir>
```

**Forms and options.**

- A note, or a bundle directory: collects every web address with the
  entry it stands in and opens each once, with the time limit per
  address given by `--timeout`.
- `--out <report.md>`: writes the same report as Markdown to that file.
- `--independence <bundle-dir>`: for every card of a bundle that has a
  note from more than one engine, prints the addresses the notes share
  and the sentences they have in common, as counts, and a verdict. A
  second engine's note that shares most of its sources or a third of
  its sentences with the first engine's was written from it, not from
  the web. Only the longer sentences count. No network is touched.

**States of an address.**

- `ok`: answered 2xx.
- `dead`: answered 404 or 410, the page is gone or never existed.
- `unverifiable`: answered 401, 403 or 429, or timed out, or a network
  error. The page refused or did not answer; this is not wrong, and it
  is said so.
- `mismatch`: an abstract page of a preprint archive whose title shares
  too few words with the note's entry, which points to another paper.

**Exit codes.** 0 when nothing is dead or mismatched; 1 otherwise; 2 on
a usage error.

**Writes.** Nothing; with `--out` the report, to that file.

**Needs.** Python 3.8 or newer; the network, except for
`--independence`, which touches none; `forge_tools.py` beside it.

## The scripts on GitHub, the status line and the scripts' own index

### `forge-github.py`

**What it does.** Reads one issue or discussion of a repository on
GitHub with its comments, posts one reply to it, or makes the GitHub
release of a tag with its announcement. It does nothing else on GitHub:
it edits nothing, closes nothing and deletes nothing. The reading and
the reply are described in
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).
The repository is the one the origin of the engine names, or with
`--project` the origin of that project. The script carries no address
and takes none, so it reaches no repository but one cloned here. It
uses `gh` for GitHub and reads git only, the log and the tags of the
origin.

**Synopsis.**

```
python scripts/forge-github.py read <number> [--project <slug | path>]
    [-o <file>]
python scripts/forge-github.py reply <number> -F <file>
    [--project <slug | path>] [--dry-run]
python scripts/forge-github.py release <tag> [-F <file>] [--announce]
    [--title <text>] [--target <commit>]
    [--project <slug | path>] [--dry-run]
```

**The operation `read`.** Finds what carries the number, a discussion or
an issue, and prints it as Markdown in the shape of a file of the
bundle of GitHub issues kept as a source: a heading with the kind, the
number and the title; Source, Author, Opened, for a discussion its
Category, and the State at download with the count of the comments and
the day; the text as its author wrote it; every comment under
`## Comment by <login>, <day> <time> UTC`, and a reply to a comment
under `### Reply by ...` after it. With `-o` it writes that to a new
file and refuses one that exists. Every comment is read, page by page.
Where a comment carries more replies than one request returns, the
script refuses and writes nothing, never a file that is cut.

**The operation `reply`.** Posts the text of the file `-F` names as one
comment on that issue or discussion, under the login `gh` carries, and
prints the address of the comment. A reply cannot be taken back in
silence, so Claude posts one only on the principal's word.
`--dry-run` prints where the text would go, under which login, and the
text, and posts nothing.

**The operation `release`.** Makes the GitHub release of the tag
`v<version>`.

- Its title is `<tag> - <what the release brings>`, read from the
  subject of the commit `release <version>: ...` in the log, or what
  `--title` gives.
- Its text is the section of that version in `RELEASE-NOTES.md` at the
  root of the repository and every section above the last release
  before it, headings kept, lines joined. A release is a version with
  such a commit.
- `-F <file>`: the text of that file opens the release, above the
  sections: the summary written for people.
- `--announce`: GitHub opens a discussion in the category
  Announcements, linked to the release.
- The tag is git's. It stands on the origin already, set by the save of
  the release, and the script refuses where it does not.
- `--target <commit>`: for a release made up late. GitHub makes the tag
  at that commit.
- The release is marked the latest only where no later version has a
  release commit.
- It prints the address of the release and of the announcement.
- `--dry-run` prints what would be made and the text, and makes
  nothing.

**What it posts is not wrapped.** GitHub keeps every line break of a
comment, a release and a discussion, whereas the forge's prose is
hard-wrapped at about 72 columns. So before a text goes out, the lines
of every paragraph, list item and quoted paragraph are joined into one.
A fenced or indented block of code, a table row, a heading, a rule, a
line of HTML and a line that ends in a hard break stay as they are. The
file a text is read from may stay wrapped. This is the one place the
rule lives, for `reply` and `release` alike.

**Refusals** (exit 1, with the reason and nothing written or posted):

- a project that does not exist;
- an origin that is not on GitHub;
- a number that is neither an issue nor a discussion there, a pull
  request among them;
- whatever kept `gh` from answering, in `gh`'s own words;
- a file of `-o` that exists or whose directory does not;
- a file of `-F` that does not exist, is not UTF-8 or is empty;
- for a release: a tag that is not `v<version>`, a tag that has a
  release already, a tag the origin does not have without `--target`
  and one it has with it, an origin that could not be asked, a
  `--target` that is no commit, a version without a section in the
  release notes, and a version without a release commit where no
  `--title` is given.

**Writes.** With `read -o` one new file; with `reply` one comment on
GitHub; with `release` one release on GitHub, with `--announce` its
discussion too, and with `--target` the tag it hangs on. Nothing with
`read` alone or with `--dry-run`.

**Needs.** Python 3.8 or newer; git on PATH; `gh` on PATH and logged
in; `forge_repos.py` and `forge_tools.py` beside it.

### `forge-statusline.py`

**What it does.** Prints the forge's status line for Claude Code, or
switches it on or off in a user's own settings. It is an optional piece,
offered by `/setup` and never put in the shared settings; how to switch
it on is described in
[Switch on the status line](../use/switch-on-the-status-line.md).

**Synopsis.**

```
python scripts/forge-statusline.py
python scripts/forge-statusline.py --on [--replace] [--settings <file>]
python scripts/forge-statusline.py --off [--settings <file>]
```

**Forms and options.**

- No argument: the status line itself. Claude Code runs it at every
  refresh with the session's JSON on standard input and shows what it
  prints, in two lines. A session is one running conversation with
  Claude.
  1. Where the session is: the project last named in `/forge` or
     `/thread`, the session's name, the thread taken up while it is open
     or else the count of the project's open threads with the high and
     the blocking among them, the model and its effort, the context, the
     prompt cache and the rate limits.
  2. What is unsaved: the engine with its last tag and the commits since,
     the forge's own project where it is cloned, and the other projects
     that have changes, commits not pushed or commits not pulled.
- `--on`: switches it on in the user's settings file, the engine's
  `.claude/settings.local.json` unless `--settings` names another.
- `--replace`: needed to replace a status line of the user's own, which
  is never replaced without it.
- `--off`: removes the forge's status line only.

The project and the thread are read from the commands the principal
typed, as the session's transcript holds them. That shape is Claude
Code's own and not documented, so a change of it leaves the project
out, never the line. Git and the threads are read at most once every
few seconds, and the transcript only where it grew.

**Writes.** Its cache files in the system temp directory; with `--on` or
`--off` the status line in the user's settings file.

**Needs.** Python 3.8 or newer; git on PATH; `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it.

### `forge-scripts.py`

**What it does.** Lists the forge's scripts, each with what it is for,
writes the list as their index page, prints the header of one and says
which headers are out of shape. It is the way to a script when a job is
at hand. It runs none of the scripts and imports none: it reads their
text. No model, no git, no network.

**Synopsis.**

```
python scripts/forge-scripts.py
python scripts/forge-scripts.py <name>
python scripts/forge-scripts.py --write [<file>]
```

**Forms and options.**

- No argument: reads every `.py` file beside it and prints the commands,
  one entry each with the name and the first sentence of its header.
  Then it prints the modules the commands share, by name alone. A file
  is a command when it has a main guard. The listing is whole at every
  run and takes no word to search by.
- `<name>` (`forge-save` or `forge-save.py`): prints that script's whole
  header without running it. A hook, which takes no `--help`, is read
  the same way.
- `--write [<file>]`: writes the index, one row per command with its
  name and the first sentence of its header, and the modules by name, to
  `.claude/reference/scripts.md` or the file named, its directory made
  where missing. Where a header cannot be read nothing is written. A
  test of the engine fails where the page and the headers differ.

**Headers out of shape.** Below the listing the script names every
command whose header is out of shape, with what is wrong. A header is in
shape when:

- it opens `<name>.py - <what it is for>`;
- it carries the sections SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS and
  EXAMPLES under those names and in that order, EXAMPLES last and any
  further section between them;
- WHAT IT DOES opens with the line `Writes:`, what the script writes or
  `nothing`;
- every option the script gives its parser stands in the SYNOPSIS;
- the parser is made by the shared parser, so that `--help` prints the
  header.

Whether a first sentence names every job of its script, and whether a
`Writes:` line is true, no program can say.

**Exit codes.** 0; 1 where a file has no header or cannot be read as
Python, where a header is out of shape and where no script carries the
name given; 2 on a usage error.

**Writes.** Nothing; with `--write` the index of the scripts.

**Needs.** Python 3.8 or newer; `forge_docs.py` and `forge_tools.py`
beside it. Nothing else.

## The conversion scripts

The render that runs the conversions, and the one-file scan for
instance facts, is described in
[Render an output](../use/render-an-output.md). What the conversions
need is owned by `forge_tools.py`.

- `pandoc`, the engine of `/render`: install it yourself, once, on
  PATH.
- The claude engine, behind `/publish`: the `claude` command on PATH and
  the official document skill of the format, pptx or docx, under either
  of its two names. Where neither is there, install the plugin yourself,
  once, from an interactive Claude Code session.
- No script installs anything, and the model of the claude engine is
  told to install and download nothing as well.

How to install them is in
[Install what the forge needs](../start/install.md).

### `doc2md.py`

**What it does.** Converts documents or a web page by its address to
Markdown, through markitdown. A conversion made for a source is
described in [Register a source](../use/register-a-source.md).

**Synopsis.**

```
python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>]
    [--name <name>] [--recurse] [--force] [--as-list]
    [--markitdown-path <exe>] [--dry-run] [--list-tools]
```

**Forms of input**, which can be mixed and repeated:

- a single file name;
- glob notation in quotes, such as `"*.pdf"`;
- a list file: plain text, one path or glob per line, `#` or `;` starts
  a comment, and a relative path is resolved against the list file's own
  directory;
- a directory, with `--recurse`;
- a web address, `http` or `https`: that one page is downloaded into the
  engine's `tmp/` and converted like a file, and no link on it is
  followed.

**Options.**

- `-o <dir>`: the directory the `.md` files go to; otherwise each lies
  beside its document.
- `--suffix <text>`: inserts text before the `.md` extension.
- `--name <name>`: names the downloaded file, and so the `.md`, for a
  single address only. Without it the name is the last part of the
  address.
- `--force`: an existing `.md` is otherwise skipped.
- A name collision within one run gets `_1`, `_2` and so on.
- `--dry-run`: lists what would be converted and writes nothing.
- `--list-tools`: checks that markitdown is reachable and exits.
- `--markitdown-path <exe>`: names the markitdown tool where it is not
  on PATH.

**Formats.** Handled extensions: `.pdf`, `.docx`, `.docm`, `.pptx`,
`.pptm`, `.xlsx`, `.xlsm`, `.xls`, `.epub`, `.html`, `.htm`, `.csv`,
`.json`, `.xml`, `.msg`. The legacy binary `.doc`, `.ppt`, `.rtf`,
`.odt`, `.odp` and `.ods` are reported as unsupported: resave them as
`.docx`, `.pptx` or `.xlsx` first.

**Writes.** `<name>.md` beside each document, or in the directory of
`-o`; a web page it downloads, into the engine's `tmp/`. Nothing with
`--dry-run` or `--list-tools`.

**Needs.** Python 3.8 or newer. Conversion is done exclusively by
markitdown, resolved from PATH or named by `--markitdown-path`. The
script never installs anything; install it yourself with
`pip install "markitdown[docx,pptx,pdf,xlsx,xls]"`.

### `md2docx.py`

**What it does.** Converts a Markdown render into a Word document. The
Markdown render stays the source of truth.

**Synopsis.**

```
python scripts/md2docx.py <render.md> [--engine pandoc|claude]
    [--reference <styles.docx>] [--page-size A4|Letter]
    [--recipe <recipe.md>] [-o <file.docx>] [--model <model>]
```

**Engines.**

- `pandoc` (the default): deterministic, cheap, the same result every
  time; the engine of `/render`.
- `claude`: the conversion is done by a model, run non-interactively
  with the official docx skill, the recipe's Format section giving the
  model its instructions through `--recipe`. Expensive, never the same
  twice. The engine of `/publish`.

**Options.**

- `--reference <path>`: a `.docx`, or a Word template `.dotx` or
  `.dotm`; pandoc takes its styles and ignores its content. The claude
  engine takes it as the template it starts from.
- `--page-size A4|Letter`: A4 where absent. Applied only without
  `--reference`, since a template decides its own paper. The claude
  engine uses A4 where no reference is given.
- `--recipe <recipe.md>`: the recipe the render came from; its Format
  section instructs the claude engine.
- `-o <file.docx>`: the output path; otherwise next to the input with
  the same basename.
- `--model <model>`: the model of the headless run, the claude engine
  only.

**Behaviour of the pandoc engine.** The YAML front-matter at the top of
the render is read as metadata and does not appear in the document,
which starts with the first heading. Mermaid diagrams are not rendered:
they land in the document as blocks of code.

**Writes.** The `.docx` beside the render, or at the path of `-o`.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need.

### `md2pptx.py`

**What it does.** Generates a PowerPoint deck from a Markdown deck
definition.

**Synopsis.**

```
python scripts/md2pptx.py <definition.md> [--engine pandoc|claude]
    [--template <file.potx>] [--recipe <recipe.md>] [-o <file.pptx>]
    [--model <model>]
```

**Engines.**

- `claude` (the default): a model does the conversion. The definition is
  free-form, and the recipe may carry instructions for the model, such
  as visual directions, diagrams to redraw and overflow handling. The
  script runs Claude Code non-interactively with the official pptx
  skill. Expensive, never the same twice. The engine of `/publish`.
- `pandoc`: deterministic. One slide per second-level heading, nothing
  interpreted by a model. Cheap, the same result every time, a deck for
  reading and not for showing. The engine of `/render`.

**Options.**

- `--template <path>`: a `.potx` or `.pptx`, typically a file in a
  library project. Without it the claude engine designs the visual
  style itself and pandoc uses its built-in one.
- `--recipe <recipe.md>`: the recipe the definition was rendered from;
  the claude engine reads its Format section.
- `-o <file.pptx>`: the output path; otherwise next to the input with
  the same basename.
- `--model <model>`: the model of the headless run, the claude engine
  only.

**Writes.** The `.pptx` beside the definition, or at the path of `-o`.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need.

### `md2video.py`

**What it does.** Makes the format file of a screenplay render: a video,
or the timed events its player plays in the browser. The job it serves
is described in
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).
It reads a render of the genre screenplay: the front-matter for the
language, a title card, a card of what the viewer will see, scenes with
the real time of day, each with a caption of two parts (Now, Why) and a
fenced block of what the terminal shows, and an end card.

**Synopsis.**

```
python scripts/md2video.py <render.md> --format video|html-player
    [--pace 4,8,16] [--date "<date>"] [--section <name>]
    [--name <name>] [-o <file>] [--frame <seconds> <file.png>]
```

**Formats.**

- `video`: every frame is painted as a simulated terminal and piped into
  a video encoder (H.264, 30 frames a second). Deterministic: the same
  file from the same render every time.
- `html-player`: the timeline as JSON of events for the player page of
  the engine, `docs/videos/index.html`, wrapped as a script in
  `<name>.html-player.js` so that the page can load it from a file on
  disk as well as from GitHub Pages. Where the output lands under the
  engine's `docs/videos/`, the player page is written anew from its
  template with the folder's files listed and loaded.

**Options.**

- `--pace`: three reading rates in words a second: the principal's
  lines, Claude's answers, and the lines that only report a file. The
  default is 4,8,16.
- `--date`: the date shown in the tab bar. The pace, the date and the
  look come from the recipe's Format section, as arguments; the render
  carries none of it.
- `--section <name>`: the section of the course the video belongs to.
- `--name <name>`: the name the list shows in the render's language, in
  place of the title card's title. Both go into the data of the
  `html-player` file. The player page groups the videos by section,
  sections and videos alike in the order of the file names. A file
  without them is listed under its title, after the sections.
- `-o <file>`: the output path; otherwise next to the input with the
  render's basename.
- `--frame <seconds> <file.png>`: paints one frame of the video at the
  given second to a PNG and stops, a check of the look without the whole
  render.

**Writes.** `<name>.mp4` or `<name>.html-player.js` beside the render,
or at the path of `-o`; under `docs/videos/` also the player page
`index.html`; with `--frame` one PNG.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it. For `video`:
Pillow, installed with `pip install pillow`, and ffmpeg on PATH. Fonts
are taken from the system where they exist and Pillow's built-in font
otherwise. The script installs nothing.

## The documentation scripts

The three documentation scripts serve the run of `/document`, described
in [Generate the documentation](../use/generate-the-documentation.md).
Their reader of the documentation map is the shared module
`docs_map.py`. In the order of the run:

1. `docs-state.py --previous` gives the planner the map as last
   committed.
2. `docs-state.py --tasks` computes the state of every page and prepares
   the writers' tasks.
3. The writers write the pages and their reports.
4. `docs-check.py` checks the pages; with `--tasks` it adds the failures
   to the tasks for the second writer.
5. `docs-index.py` derives the index.
6. `docs-state.py --reports` prints the reports of the agents of the run.

### `docs-state.py`

**What it does.** Computes the state of every page of the documentation
from the content of its inputs, and prepares the writers' tasks. For
every entry of the map it hashes the entry's text, its `state` line
excepted, together with the content of every input the entry names: a
whole file, or the part of a file named after `#`, a section by its
heading or an item by its ID, hashed as that part, so that a change
elsewhere in the file leaves the page as it is. The generator is hashed
with the inputs: the writer's definition and the contract of the
documentation, with their whitespace normalised, so that a change of
the rule a page is made by regenerates every page and a re-wrap of the
rule regenerates nothing.

**Synopsis.**

```
python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
python scripts/docs-state.py <map> --previous <path>
python scripts/docs-state.py --reports <tmp-dir>
```

**Forms and options.**

- `<map> <docs-dir> --tasks <tmp-dir>`: the page at an entry's path
  carries in its front-matter the hash it was made from, `inputs-hash`.
  The two are compared and the entry's `state` is set in the map:
  - `new`: no page at the path;
  - `regenerate`: a page exists and its hash differs;
  - `keep`: a page exists with the same hash.

  A page under the documentation directory that no entry names, and the
  page of an entry the planner marked `remove`, are listed as `remove`;
  the index `README.md` is excepted. For every `new` or `regenerate`
  entry one task file is written to `<tmp-dir>`: the engine root, the
  page's path, the date, the version the page is made for, the hash the
  page is to carry, the entry verbatim, the links of the pages it links
  to, ready to copy, and the file the writer writes its report to. The
  summary says how many tasks are of a mirrored page and how many of a
  derived one, so that the models of the writers are said before they
  are launched.
- `--date YYYY-MM-DD`: the date written into the tasks.
- `--previous <path>`: writes the map as git last committed it to the
  path and prints the path, or prints `none` where the map was never
  committed or the project is outside git, and stops.
- `--reports <tmp-dir>`: prints the reports the agents wrote, the
  planner's first and then the writers' by name, each under its file
  name, and stops.

An input the map names and the disk does not have, a file or a part, is
reported and hashed as missing. The page is regenerated and its writer
will report the gap. The inputs of a map are relative to the root of the
target: the engine root when the target is the engine, else the owning
project's directory. The script rewrites only the `state` line of each
entry and leaves the rest of the map byte for byte.

**Writes.** The `state` lines of the map and the task files in
`<tmp-dir>`, every `.md` there removed first, and of `<tmp-dir>/reports/`
every `.md` but the planner's; with `--previous` only the file at the
path; nothing with `--reports`.

**Needs.** Python 3.8 or newer; `docs_map.py` beside it. Nothing else.

### `docs-index.py`

**What it does.** Derives the documentation index from the documentation
map, deterministically and with no model. It writes `README.md` of the
documentation directory: one line per page, grouped by section in the
order start, use, about, extend, reference, each line the page's title
linked to its relative path and the entry's `line`, or the first
sentence of its `says` where an entry has no `line`. Before the sections
come the reader paths of the map, each page a link. After the sections
comes a section Articles where the `articles/` directory holds any: each
file's title linked and its first paragraph as its line. The index is
never edited by hand: change the map and run the script again.

**Synopsis.**

```
python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]
```

**Writes.** `README.md` of `<docs-dir>`, the index.

**Needs.** Python 3.8 or newer; `docs_map.py` beside it. Nothing else.

### `docs-check.py`

**What it does.** Checks the generated documentation against its map and
the rules of a page, or scans one file for instance facts, that is what
names the principal or this machine, before it is quoted or published.
It mends nothing: a page that fails is regenerated by the documentation
command and never edited by hand.

**Synopsis.**

```
python scripts/docs-check.py <map> <docs-dir> [--fact PATTERN ...]
    [--tasks <tmp-dir>]
python scripts/docs-check.py --file <path> [--since <ref>] [--fact PATTERN ...]
```

**Forms and options.**

- `<map> <docs-dir>`: verifies the pages and prints every failure with
  its file and line:
  - every entry of the map not in state `remove` has its page, and no
    page lies in the directory that the map does not name, the index
    excepted;
  - every relative link to a `.md` file resolves;
  - no long dash in the prose of any page, a code span and a fenced
    block being exempt;
  - every page opens with a front-matter;
  - no instance fact: the values of the instance file at the engine
    root, any e-mail address but a placeholder at `example.*`, any
    absolute path of a machine and every `--fact` pattern given.
- `--fact PATTERN`: a further pattern to look for, repeatable.
- `--tasks <tmp-dir>`: the directory `docs-state.py` wrote the tasks to.
  The failures of each page are written at the end of its task as a
  paragraph that opens `Regeneration:`, so that the task names the
  failure for the second writer. A page whose task carries that
  paragraph already has failed twice: nothing is added, and the page is
  listed as such, to be left out of the documentation. A failing page
  with no task, a page kept from an earlier run, is listed as well.
- `--file <path>`: in place of a map and a directory, scans one file for
  instance facts only: the values of the instance file, an absolute path
  of a machine and the `--fact` patterns. This is the scan `/render`
  runs on a render it has just written.
- `--since <ref>`, beside `--file`: only what is new is a failure. The
  file is scanned as it stands and as git has it at the reference, and a
  hit is new where its line, its text and its rule are not among the
  hits there, as many times as it stands there; the line numbers may
  move. The carried hits are counted and not listed. A file git did not
  have at the reference carries nothing. A reference that is no commit
  is refused, exit 2. This is the scan a release stops on.

A match is reported with the line, so that a false hit, such as a common
word that happens to be a value, is seen and the rule, not the page, is
adjusted.

**Exit codes.** 0 when everything holds; 1 when anything fails; 2 for a
reference that is no commit.

**Writes.** Nothing, but with `--tasks` a paragraph at the end of the
task file of every page that failed.

**Needs.** Python 3.8 or newer; `docs_map.py`, `forge_repos.py` and
`forge_tools.py` beside it; git on PATH for `--since`.

## The hooks

Three scripts are hooks, run by Claude Code and configured in the
engine's shared settings. A hook is a script the harness (the program
that runs Claude and its tools) calls at a fixed moment. A hook takes no
`--help`; its header is read with `forge-scripts.py <name>`.

### `hook-walkthrough.py`

**What it answers.** It is a UserPromptSubmit hook: Claude Code runs it
on every prompt and adds its standard output to the context of that
turn. It takes no arguments, reads nothing, writes nothing and is
independent of the working directory.

It prints two lines on the walkthrough: the rule that must hold in a
long conversation, the verdict line that closes every proposition
included, and the pointer to the skill that holds the full shape. Then
it prints lines of conduct:

- use the forge's scripts, found through their index, read once in a
  conversation before anything else is done, and git through the Bash
  tool alone;
- run the forge's skill at once wherever one covers what is asked;
- explain and ask before running a command of one's own;
- change nothing that was not agreed and approved;
- every question asking the principal to decide is a proposition closed
  by the verdict line, a yes with a question in it being `q`.

**Synopsis.**

```
python scripts/hook-walkthrough.py
```

**Writes.** Nothing.

**Needs.** Python 3.8 or newer on PATH as `python`. Nothing else.

### `hook-git.py`

**What it answers.** It is a PreToolUse hook on the Bash and the
PowerShell tool: Claude Code runs it before every command Claude sends
to either. Git runs through the Bash tool alone, so that there is one
parser and one door. A PowerShell command in which any part calls git is
denied whatever the verb, and the reason says that git runs through the
Bash tool. For a Bash command it splits the command at the shell's
separators and judges every part that calls git:

- allow: a reading verb with reading flags;
- ask: the commands that finish a conflict, so that Claude Code puts
  the command to the principal and runs it on his yes. They are `add`
  without `--force` and without the interactive flags, `rebase
  --continue` and `rebase --abort`, `merge --continue` and
  `merge --abort`, `merge <branch>` with one name and no flag, and
  `checkout --ours` or `--theirs` on a file;
- deny: everything else, with the script of the forge to use instead
  where one exists. Denied are the writing verbs, a verb the script does
  not know (an alias among them), a reading verb with a writing flag, a
  global option that changes how git runs, git inside another command
  and a part the script cannot read.

A part that is not git is left to the harness. The hook answers deny
where any part is a git it refuses, ask where none is refused and one is
an asking git, allow where every part is a reading git, and nothing
otherwise. The hook is for Claude's tools alone: the principal's own git
from the shell is his. The step of a conflict is described in
[Settle a conflict](../use/settle-a-conflict.md).

**Synopsis.**

```
python scripts/hook-git.py            # as a hook: the tool's JSON on stdin
python scripts/hook-git.py --judge    # one command on stdin, the verdict printed
```

**Writes.** Nothing. It reads no file.

**Needs.** Python 3.8 or newer on PATH as `python`. Nothing else.

### `hook-scripts.py`

**What it answers.** It is a PreToolUse hook on the Bash and the
PowerShell tool that lets a script of `scripts/` run without asking only
while it is as committed. The shared settings let `python scripts/*` run
without a prompt, so that a release and every other command of the forge
run through. The hook finds every call of python whose script is given
as `scripts/...` and puts the command to the principal (ask) where the
script:

- resolves to a place outside the engine's `scripts/` folder, or
- is not in git as committed: a file git does not track, or one that
  differs from the last commit, staged or not.

Anything else is left to the harness and the hook prints nothing. A
command it cannot read and that names `scripts/` is asked as well. A
script being changed is therefore asked at every run until it is saved.

**Synopsis.**

```
python scripts/hook-scripts.py            # as a hook: the tool's JSON on stdin
```

**Writes.** Nothing. It reads git in the engine.

**Needs.** Python 3.8 or newer on PATH as `python`; git on PATH.

## The shared modules

Each is imported by commands and never run.

- `docs_map.py`: the one reader of the documentation map, shared by the
  documentation scripts.
- `forge_check.py`: what the mechanical checks share, a finding and its
  report in the shape of the check contract, the front-matter keys a
  template owns, the line numbers of a file and the kinds of the
  versioned documents.
- `forge_docs.py`: what the scripts that read a project's documents
  share, such as the front-matter of a file, the records of a history
  companion, the entries of a resource index and the threads. A reader
  there never raises on a malformed file: it returns what it could read
  and lists what it could not.
- `forge_repos.py`: what the git scripts share, such as the engine root,
  the list of repositories to visit, running git, the state of a
  repository against its origin, and, through `gh`, what waits on GitHub
  and how a run there ended. The scripts carry no address and no
  identity.
- `forge_tools.py`: what the conversion scripts share, such as finding an
  external tool on PATH, running it and the headless Claude Code run,
  the console set to UTF-8 and the parser of a command, whose `--help`
  prints the script's header.

## Portability

A script is written to run unchanged on Linux and macOS, with nothing
Windows-only: Python 3.8 or newer, run as `python scripts/<name>.py`,
with `python` on PATH as its one prerequisite. The tests run in CI on
Linux and Windows at every push; how to run them is in
[Run the tests](../use/run-the-tests.md).

Those verified by a run are the git scripts, the ledger, the light check
and the judgement of the git hook. The conversions are tested for their
failure without the tool alone. The per-prompt hook is a writing rule
and not a claim, until a run says otherwise. Nothing has run on macOS:
for it the whole set is the writing rule alone.

To write a script of one's own, with its header and its row in the
index, see [Add a script](../extend/add-a-script.md).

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

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
