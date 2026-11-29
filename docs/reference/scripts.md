---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 3242bf594e67136d
inputs:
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
  - CLAUDE.md#Portability
  - projects/forge/10-intent.md#POS.0830
---

# Scripts

This page lists every file in `scripts/` with its synopsis, its
options and forms, what it needs installed and where its output lands.
It is for the user who runs a script and for the extender who changes
or adds one. How to install what the scripts need is on
[Install what the forge needs](../start/install.md); how to write a
script of one's own is on [Add a script](../extend/add-a-script.md).

Every script is run as `python scripts/<name>.py`. Each carries its own
help in its module docstring, which this page restates. Where a script
takes a project, it takes it by its slug or by the path of its
directory. In the git scripts the word `forge` names the whole: the
engine and the forge's own project, where that project is cloned beside
it. The principal is whoever's thinking is forged; the ledger is the
file of a project that gathers its state, made at read time from its
documents. Terms are glossed in the
[Glossary](glossary.md).

## Overview

| Script | What it is for | What it needs |
|---|---|---|
| `forge-save.py` | Commit and push the engine and the projects | Python 3.8+, git |
| `forge-pull.py` | Fast-forward the engine and the projects from their origins | Python 3.8+, git |
| `forge-status.py` | Report the git state of the engine and the projects | Python 3.8+, git; gh for the `github:` and `ci:` lines |
| `forge-ci.py` | Say how what GitHub ran on an origin's head ended | Python 3.8+, git, gh logged in |
| `forge-github.py` | Read one issue or discussion with its comments, or post one reply | Python 3.8+, git, gh logged in |
| `forge-statusline.py` | The forge's status line for Claude Code, and its switch | Python 3.8+, git |
| `forge-clone.py` | Clone an existing project's repository into `projects/` | Python 3.8+, git |
| `forge-branch.py` | Switch a repository to a branch, or report the branch | Python 3.8+, git |
| `forge-config.py` | Read and write the global git configuration the forge needs | Python 3.8+, git 2.36+ |
| `forge-history.py` | Print the history of one item by its ID | Python 3.8+ |
| `forge-report.py` | Complete the unique name of a reviewer's report | Python 3.8+ |
| `forge-record.py` | Append one record or one decision at the end of its file | Python 3.8+ |
| `forge-ledger.py` | Make the ledger of a project from its documents | Python 3.8+, git |
| `forge-migrate.py` | Bring a project to the current shape | Python 3.8+, git |
| `forge-check.py` | Run the mechanical clauses of the light check as a program | Python 3.8+, git |
| `forge-engine.py` | Run one research packet on a model of another family | Python 3.8+, the engine's CLI |
| `forge-cite.py` | Verify the URLs of a research note | Python 3.8+ |
| `doc2md.py` | Convert Office, PDF and other documents to Markdown | Python 3.8+, markitdown |
| `md2pptx.py` | Make a PowerPoint deck from a Markdown definition | Python 3.8+, pandoc or Claude Code |
| `md2docx.py` | Make a Word document from a Markdown render | Python 3.8+, pandoc or Claude Code |
| `md2video.py` | Make a video or a player file from a screenplay render | Python 3.8+; Pillow and ffmpeg for video |
| `hook-walkthrough.py` | Per-prompt hook that repeats the rules of conduct | Python 3.8+ |
| `hook-git.py` | Hook that judges every git command Claude sends | Python 3.8+ |
| `docs-state.py` | Compute the state of every page and prepare the writers' tasks | Python 3.8+ |
| `docs-index.py` | Derive the documentation index from the map | Python 3.8+ |
| `docs-check.py` | Mechanical check of the documentation, or of one file | Python 3.8+ |
| `forge_repos.py`, `forge_tools.py`, `forge_docs.py`, `docs_map.py`, `forge_check.py` | Shared modules, not commands | Python 3.8+ |

## The git scripts

### forge-save.py

Saves the engine and every project that is a repository of its own:
stage, commit, push.

```
python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]
```

- Forms:
  - Bare: visits the engine and every project that is a repository,
    and gives each one with changes its own commit.
  - With a slug or a path: saves that repository only.
  - With `forge`: saves the engine and the forge's own project, each
    its own commit, one message for both.
- A project directory without a repository is skipped with a note
  (bare) or refused (slug). A directory the engine tracks is the
  engine's and passed over.
- Message:
  - `-m` gives it; `-F` reads it whole from a file, a subject and,
    after a blank line, a body. Both at once are refused.
  - With neither, the script makes one from the files: `save N
    file(s)` with the files in the body, one to a line.
  - After the commit it prints the subject alone.
- Push:
  - The remote changes are integrated by rebase only where the
    histories diverged, that is, where the remote's branch has moved on
    as well.
  - A branch merely ahead is pushed as it stands, so that a merge made
    by hand keeps its merge commit.
  - A clean repository that is ahead of its upstream is pushed the
    same way. A branch with no upstream reaches the remote with its
    first commit.
  - Without an origin the commit is kept locally and reported.
- A rebase that conflicts is left standing, the commit made and
  nothing lost. The script prints the files in conflict and the step
  that follows (see [Settle a conflict](../use/settle-a-conflict.md)),
  then this script again pushes the clean repository that is ahead.
- A repository with a rebase or a merge already in progress is
  refused before anything is staged, so that conflict markers are never
  committed.
- `--tag <name>`: tags the commit and pushes the tag with it. It needs
  one repository, so a slug is required. With nothing to commit, the
  current HEAD is tagged. With `forge` the tag goes on both
  repositories under one name, so that one release is one tag in both.
  An existing tag is refused.
- Where git resolves no commit identity for a repository, the script
  commits nothing there and says how to set one.
- It never sets an identity or a remote, never initialises a
  repository, never uses `git add -f` and never `git clean`.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and
  `forge_tools.py` beside it.

### forge-pull.py

Pulls the latest from the remotes: the engine, which is its upgrade
channel, and every project that has an origin.

```
python scripts/forge-pull.py [slug | path]
```

- Forms: bare pulls the engine, then every project with an origin;
  with a slug or a path, that one repository; `forge` means the engine
  and the forge's own project beside it.
- Fast-forward only. The script never merges.
- A repository with unsaved changes is not touched: reported and
  skipped (bare) or refused (slug).
- Projects without a repository or without an origin are reported and
  skipped.
- It looks before it pulls, by the state of the branch against its
  origin:
  - A repository whose history diverged is refused and nothing is
    pulled.
  - An origin that could not be reached is said as "unreachable", with
    git's own reason, and left. The others are pulled as if it were not
    there, and the run ends with an error naming every repository it
    could not reach.
  - A branch the origin does not have ("no upstream") has nothing to
    pull and is no error.
- After a pull it prints where the repository moved from and to
  (hash and subject, before and after) and the subjects of the commits
  between, so that the releases crossed can be read off and their
  Action required lines looked up in `RELEASE-NOTES.md`.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and
  `forge_tools.py` beside it.

### forge-status.py

Reports the git state of the engine and every project. Read-only.

```
python scripts/forge-status.py [slug | path] [--remote]
```

- Prints first the global git configuration file git actually reads,
  and the registration of the merge driver `ours` in it: "ok", or the
  keys that are missing. An unregistered clone silently falls back to a
  conflict on the derived files.
- Then, for the engine and each project (or the one named; `forge`
  means the engine and the forge's own project):
  - unsaved changes, or "clean";
  - a rebase or a merge in progress, with the number of files in
    conflict;
  - the branch, the last commit and the origin ("no origin", "not under
    git");
  - a `user.name` or `user.email` set in the repository itself, shown
    as a fact because it wins over the per-host identity and the forge
    never sets it.
- `--remote`: fetches each origin (the working tree is unchanged;
  without the flag no network is touched) and reports the branch
  against it: "up to date", "behind N", "ahead N", "diverged (ahead N,
  behind M)", "no upstream" where the origin was reached and has no
  such branch, and "unreachable" with git's own reason where it could
  not be reached. The script goes on to the next repository and ends
  green: a state reported is no failure of the report.
- `--remote` also reads through gh what waits on GitHub outside git:
  - A `github:` line under the `remote:` line lists the open pull
    requests, the open issues and the discussions nobody of the
    repository has answered, one line each.
  - Whatever keeps it from reading (no gh, an origin that is not
    GitHub, no login, no network) is one line saying so.
  - Below it, where GitHub ran anything on the commit the origin's
    branch stands at, a `ci:` line says how it ended: passing, failing
    or running. A failed job is given with its workflow, the step it
    stopped at and what says why. An open pull request's line ends with
    the state of its own.
  - Waiting for a run that has just begun belongs to `forge-ci.py`.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and
  `forge_tools.py` beside it. gh on PATH and logged in for the
  `github:` and `ci:` lines.

### forge-ci.py

Says how what GitHub ran on the head of a repository's origin ended,
waiting for it where asked. Read-only, no model; it changes and fetches
nothing.

```
python scripts/forge-ci.py [slug | path] [--wait] [--limit <minutes>]
```

- Forms: bare takes the engine and every project that is a repository;
  with a slug or a path, that one; `forge` means the engine and the
  forge's own project.
- It takes the commit the origin's branch stands at as git last saw it
  (the upstream of the branch checked out) and reads through gh how
  what GitHub ran on it ended: passing, failing, running or none.
  Everything GitHub ran is read, a deployment as much as a test.
- A failed job is named with its workflow and the step it stopped at.
  Below it stands what says why: what GitHub noted at the job, or the
  part of the job's log that says it, the short summary of the test run
  where the log has one.
- `--wait`: asks again every quarter of a minute until no job is
  running, then says how they ended. A repository that carries
  workflows and shows no job yet is waited for as well, for the two
  minutes GitHub may take to start one.
- `--limit <minutes>`: after this many minutes (20 where not given) it
  says that jobs still run and ends.
- It ends green whatever the jobs did. Whatever keeps it from reading
  (no gh, no login, no network, an origin not on GitHub) is one line
  saying so. A repository without an origin, without an upstream or
  with nothing run on its head is said in a line and passed.
- It is not `forge-check.py`, which runs the mechanical clauses of the
  forge's own checks on a project.
- Needs: Python 3.8 or newer; git on PATH; gh on PATH and logged in;
  `forge_repos.py` and `forge_tools.py` beside it.

### forge-github.py

Reads one issue or discussion of a repository on GitHub with its
comments, or posts one reply to it; nothing else on GitHub. See
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).

```
python scripts/forge-github.py read <number> [--project <slug | path>] [-o <file>]
python scripts/forge-github.py reply <number> -F <file> [--project <slug | path>] [--dry-run]
```

- No model, no git. The repository is the one the engine's origin
  names, or with `--project` the origin of that project. The script
  carries no address and takes none, so it reaches no repository but
  one cloned here. GitHub is asked through gh.
- `read`: finds what carries the number, a discussion or an issue, and
  prints it as Markdown: a heading with the kind, the number and the
  title; Source, Author, Opened, for a discussion its Category, and the
  state at download with the count of the comments and the day; the
  text as its author wrote it; every comment under `## Comment by
  <login>, <day> <time> UTC`, a reply to a comment under `### Reply
  by ...` after it. Every comment is read, page by page.
  - `-o <file>`: writes that to a new file and refuses one that exists.
  - Where a comment carries more replies than one request returns, the
    script refuses and writes nothing, never a file that is cut.
- `reply`: posts the text of the file named by `-F`, as it stands, as
  one comment on that issue or discussion, under the login gh carries,
  and prints the address of the comment.
  - `--dry-run`: prints where the text would go, under which login, and
    the text, and posts nothing.
- It edits, closes and deletes nothing: a reading and one comment are
  all it can do.
- It refuses, exit 1, with the reason and nothing written or posted:
  - a project that does not exist;
  - an origin that is not on GitHub;
  - a number that is neither an issue nor a discussion there, a pull
    request among them;
  - whatever kept gh from answering, in gh's own words;
  - a file of `-o` that exists or whose directory does not;
  - a file of `-F` that does not exist, is not UTF-8 or is empty.
- Needs: Python 3.8 or newer; git on PATH; gh on PATH and logged in;
  `forge_repos.py` and `forge_tools.py` beside it.

### forge-statusline.py

The forge's status line for Claude Code, an optional piece switched on
in a user's own `.claude/settings.local.json` and never in the shared
settings. See [Switch on the status line](../use/switch-on-the-status-line.md).

```
python scripts/forge-statusline.py
python scripts/forge-statusline.py --on [--replace] [--settings <file>]
python scripts/forge-statusline.py --off [--settings <file>]
```

- Without arguments it is the status line itself: Claude Code runs it
  at every refresh with the session's JSON on stdin and shows what it
  prints, two lines.
  - Line 1, where the session is: the project last named in `/forge`
    or `/thread` and the session's name; the thread taken up with
    `/thread <ID>` while it is open, else the count of the project's
    open threads with the high and the blocking among them; the model
    and its effort, the context, the prompt cache and the rate limits.
  - Line 2, what is unsaved: the engine with its last tag and the
    commits since, the forge's own project where it is cloned, and the
    other projects that have changes, commits not pushed or commits not
    pulled.
- The project and the thread are read from the commands the principal
  typed, as the session's transcript holds them. That shape is Claude
  Code's own and not documented, so a change of it leaves the project
  out, never the line.
- It reads only: no network, no write but its cache files in the
  system temp directory. Git and the threads are read at most once in
  15 seconds, the transcript only where it grew.
- `--on`: switches it on in the engine's `.claude/settings.local.json`
  unless `--settings` names another file.
- `--replace`: with `--on`, goes over a status line of the user's own
  and says it back. A status line of his own is never replaced without
  it.
- `--off`: switches it off; it removes the forge's status line only.
- Needs: Python 3.8 or newer; git; `forge_docs.py` and
  `forge_repos.py` beside it.

### forge-clone.py

Brings an existing project into the forge: clones its repository into
`projects/`.

```
python scripts/forge-clone.py <url>
```

- Clones the repository at the URL into `projects/<repository name>`.
  The directory name falls out of the URL, and an existing directory is
  never overwritten.
- The commit identity is git's. The script sets none and carries no
  identity and no URL.
- Afterwards it reports facts: the last commit; the origin; the commit
  identity git resolves for the fresh clone; the project file, with its
  kind and language, or what a project without the file is. A project
  with neither project file nor ledger was not scaffolded by the forge:
  a fact, not a defect.
- Where git resolves no identity for the clone, it prints a hint: set
  one through setup, through `forge-config.py --identity`, or locally;
  `forge-save.py` commits nothing until then.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and
  `forge_tools.py` beside it.

### forge-branch.py

Switches one repository to a branch, creating it if needed, or reports
which branch it is on.

```
python scripts/forge-branch.py <slug | path> [branch]
```

- With a branch name: switches the repository to that branch, creating
  it from the current state when it does not exist yet (`main` switches
  back).
- Without a name: reports the current branch and lists the branches the
  repository has.
- The repository is named by its slug or path. `forge` switches both
  the engine and the forge's own project, together. There is no bare
  form.
- Unsaved changes stop the switch: save first, then switch.
- Merging, deleting and pushing branches stay with git. A new branch
  reaches the remote by the first `forge-save.py` made on it, and a
  release is made from `main` only.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and
  `forge_tools.py` beside it.

### forge-config.py

Reads and writes the global git configuration the forge needs, through
git alone.

```
python scripts/forge-config.py
python scripts/forge-config.py --register [--zdiff3]
python scripts/forge-config.py --guard [--unset-identity]
python scripts/forge-config.py --identity <host> <name> <email> [--replace]
```

- Every read and write goes through `git config --global`, so it lands
  in the file git itself reads. The forge names no path to it. Where
  the configuration is per place (a network home, a local profile), it
  is made once in each place.
- A key that already carries the value asked is reported and left. A
  key that carries another value is reported and left as well, never
  overwritten, unless `--replace` is given for an identity. Values are
  compared as git stores them, so a name differing in a diacritic
  differs.
- Bare: shows what is there (the file git reads, the registration of
  the merge driver `ours`, the guard, a global identity and the
  per-host identity stanzas). Changes nothing.
- `--register`: writes the merge driver `ours` and the settings it
  needs, once per place: `merge.ours.driver true`, `merge.renormalize
  true`, `rebase.backend merge` and `rerere.enabled true`.
  - `--zdiff3`: adds `merge.conflictStyle zdiff3`.
- `--guard`: writes `user.useConfigOnly true`. It bites only once no
  global `user.name` or `user.email` is left.
  - `--unset-identity`: removes them.
- `--identity <host> <name> <email>`: writes the two stanzas of one
  host (`includeIf "hasconfig:remote.*.url:https://<host>/**"` and
  `includeIf "hasconfig:remote.*.url:git@<host>:*/**"`), each with
  `path = .gitconfig-<host>`, a path relative to the global file; then
  that identity file, with `[user]` name and email, where it is
  missing. A stanza that carries another path and an identity file that
  carries another name or e-mail are reported and left.
  - `--replace`: rewrites them.
- Needs: Python 3.8 or newer; git 2.36 or newer on PATH (`hasconfig`
  in `includeIf`); `forge_repos.py` and `forge_tools.py` beside it.

## The scripts of a project's documents

### forge-history.py

Prints the history of one item of a project, by its ID, gathered from
the history logs, their archives and the places that cite it, as one
timeline. Read-only, no model. See
[Read the history of an item](../use/read-the-history-of-an-item.md).

```
python scripts/forge-history.py <ID> <slug | path> [--full]
```

- The ID is `PREFIX.NNNN`; a short form such as `pos580` is read as
  `POS.0580`. `forge` as the project is the engine's own project.
- It prints three parts:
  1. Today: the file that holds the item and its wording.
  2. Timeline: one line per event, oldest first, with its version, its
     date where the log has one and what happened: `born`, `changed`,
     `closed`, `removed`, `approved` from the records of every history
     log of the project whose subject names the ID; `mentioned by
     <ID>` from records of other items that name it; `archive` from the
     rows of the history archives that mention it. A record's reason
     follows its line; its Action and its Was follow as marked lines,
     Was shortened to its first sentences.
  3. Cited today: every other place in the project that names the ID,
     as file:line and the line, shortened. An ID with no item and no
     record is said so.
- `--full`: prints every Was in full.
- The pages of `docs/`, the map, the renders, the resources and `tmp/`
  are never searched.
- Needs: Python 3.8 or newer; `forge_repos.py` and `docs_map.py` beside
  it.

### forge-record.py

Appends one record to a history companion, or one decision to a
project's `decisions.md`, at the end of the file and nowhere else. The
reason a record is appended by a script is on
[Versioning and history](../about/versioning-and-history.md).

```
python scripts/forge-record.py history <project> <document> --subject <subject> --kind <kind> [--reason <text>] [--action <text>] [--was <text>] [--instance <path>] [--dry-run]
python scripts/forge-record.py decision <project> --title <line> --decision <text> --reason <text> [--verdict "<ID> rejected"]... [--instance <path>] [--dry-run]
```

- No model, no git. A record is one line, a decision one block, added
  after the last line of the file with nothing else changed.
- The project is a slug or a path.
- `history`: takes the versioned document by its path inside the
  project and writes to its companion, `<file>.history.md`, which must
  exist. The line is `- <date> | <version> | <author> | <subject> |
  <kind> | <reason> | Action: <action> | Was: <was>`.
  - The date is today; the version is the one the document's header
    carries now; the author is the handle of the instance file.
  - `--kind` is one of `created`, `changed`, `closed`, `removed`,
    `approved`.
  - `--action` is what the user must do after the change.
  - Paragraphs of `Was` are divided by `<br>`.
- `decision`: writes the next decision of the project's sequence, ten
  above the highest, in the shape of the decisions template, the
  Decision and the Reason wrapped at 72 columns. `--verdict` may be
  repeated.
- The author is read from the instance file (`**Author:**` in
  `CLAUDE.local.md` at the engine root), or the file `--instance`
  names. Where it gives none, the script refuses and names setup: the
  handle is never guessed.
- It refuses, exit 1, with the reason printed and the file untouched:
  - a project, a document or a companion that does not exist;
  - a kind outside the five;
  - a record other than `created` without a reason, and a `created`
    record with one;
  - a line break in any field;
  - ` | `, `Action: ` or `Was: ` inside the subject, the kind, the
    reason or the action (`Was` comes last and may carry them).
- The line endings of the file are kept, CRLF or LF, and a file that
  does not end in a line break gets one first. After the write the
  script reads the last record back and refuses if it is not the one it
  wrote.
- `--dry-run`: prints what would be written and writes nothing.
- `--instance <path>`: names the instance file to read the author from.
- Needs: Python 3.8 or newer; `forge_docs.py`, `forge_repos.py` and
  `forge_tools.py` beside it.

### forge-report.py

Completes the unique name of a reviewer's report: the time to the
minute and four hex characters of a content hash, appended to the name
the report was filed under, in place.

```
python scripts/forge-report.py <path>
```

- No model, no git. The command that files a report (critique,
  challenge or check) writes it into the project's `reviews/` or
  `challenges/` as `YYYY-MM-DD-<kind>-<name>.md` and then calls this
  script with the file's path.
- It reads the file, takes the local time to the minute and the first
  four hex characters of the SHA-256 of its bytes, renames the file in
  place to `YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md` and prints the new
  path. Nothing else is read or written.
- It refuses, exit 1, with the reason printed:
  - a path that is not a file;
  - a name that already carries the tail `-HHMM-<hash>`;
  - a name that ends in a run number (`-2.md`);
  - a target name that exists.
- Needs: Python 3.8 or newer. Nothing else.

### forge-ledger.py

Makes the ledger of a project at read time from its documents.

```
python scripts/forge-ledger.py <slug | path> [--out PATH]
```

- Reads the project file, the artefacts' headers, the histories, the
  decisions, the index of the sources, the research notes and bundles,
  the reviews and the challenges, the provenance of the renders and of
  the documentation index, the published companions, the work
  specifications, the threads and `ledger.archive.md`, and builds
  `ledger.md` in the shape of the ledger template, the template's own
  comments kept. Dependencies are the citations of another project's
  documents.
- An unparsable file is a line `unparsed: <file>:<line>` in the header,
  never a crash. The exit code is 0.
- It writes `ledger.md` only on a project of the current shape whose
  ledger is out of git's index. On a project of the shape before the
  migration, and where the ledger is tracked, `ledger.md` is the
  hand-kept ledger and is never written.
- `--out PATH`: prints to that path instead; without it, in those cases
  the script prints to stdout. A dry run of a real project goes to
  `tmp/`.
- The slug `forge` is the engine's own project.
- Needs: Python 3.8 or newer; git on PATH; `forge_docs.py`,
  `forge_repos.py` and `forge_tools.py` beside it; the ledger
  template.

### forge-migrate.py

Brings one project to the current shape: the project file, headers
without fields that change with a round, the state in records, threads
as files, the attributes, the ledger out of git. See
[Migrate a project](../use/migrate-a-project.md).

```
python scripts/forge-migrate.py <slug | path>
python scripts/forge-migrate.py <slug | path> --apply
python scripts/forge-migrate.py <slug | path> --undo
python scripts/forge-migrate.py <slug | path> --comments [--apply]
python scripts/forge-migrate.py <slug | path> --blocker [--apply]
```

- The shape of a project is a set of marks, one per step, never an
  engine version in the project:
  - the project file exists;
  - no header of an artefact, a specification, a recipe, an index or
    the map carries a field that changes with a round;
  - `threads/` exists, or the project has no threads file;
  - `.gitattributes` exists;
  - `ledger.md` is out of git's index.
- Bare (the dry run): prints the marks and, for every step still
  missing, what it would change.
- `--apply`: runs the missing steps, each verifying its own mark
  afterwards. A library takes the steps for the headers, the project
  file, the ledger and the attributes.
- `--undo`: takes back the last `--apply` from the script's own
  manifest (`tmp/forge-migrate-<slug>.json` at the engine root):
  changed and deleted tracked files restored from the index, created
  files removed, the ledger put back into the index, the `.gitignore`
  line taken out.
- `--comments`: a step of its own, no mark and never a condition of a
  write, run on the owner's word. In every file made from a template
  that is not immutable, the skeleton's comment is replaced by the
  line that names the skeleton, `<!-- Shape: templates/<name>.md -->`.
  Closed threads, archives, research and sources are not read. Dry
  without `--apply`.
- `--blocker`: a step of its own of the same kind. In the documents of
  the chain and the Markdown files of `work/`, a TBC that says whether
  it blocks in the wording before is brought to the one mark in its
  brackets, `blocker: X`. An item the script cannot bring over safely
  is printed and left for the hand. Dry without `--apply`.
- The author of every record it writes is the handle of the instance
  file; without it the script refuses.
- `--apply` refuses, where the project is a repository of its own: a
  working tree with unsaved changes to tracked files, a branch behind
  or diverged from its origin, an origin that could not be reached and
  any branch but `main`. Everyone else pulls.
- A project outside git gets none of these refusals: the forge runs no
  git on it, the way back is the backup its user takes before
  `--apply`, `--undo` refuses there, and a run that stops midway is
  finished by running it again, the marks being the memory.
- It commits nothing; a save follows. The slug `forge` is the forge's
  own project.
- Needs: Python 3.8 or newer; git on PATH; `forge_repos.py`,
  `forge_docs.py` and `forge_tools.py` beside it; the project, thread
  and gitattributes templates.

### forge-check.py

Runs the mechanical clauses of a check as a program instead of a
model: what the files fully determine, verified by reading them.
Today that is the light check.

```
python scripts/forge-check.py light <slug | path> [--out PATH]
```

- `light <slug>`: the bookkeeping of one project, the clauses of the
  light check's Lens that are a comparison of files.
- It prints a report in the shape of the check contract: the verdict
  line, the findings ranked by severity, each with Where (file:line,
  relative to the project), the rule with its owner and one fix,
  marked "immediate fix:" where it is pure bookkeeping. No ID is given.
- A section "Left to reading" closes the report, naming the clauses of
  the Lens the script does not verify.
- `--out PATH`: writes the report there.
- Reads only. Exit code 0 always; the report is the result.
- Needs: Python 3.8 or newer; git on PATH (the ledger asks it about a
  closed thread); `forge_check.py`, `forge_docs.py`, `forge_repos.py`,
  `forge_tools.py` and `forge-ledger.py` beside it; the templates.

## Research

### forge-engine.py

Runs one packet on a model of another family and brings its answer
back as a note. It is the forge's CLI adapter: one script, one table of
engines, the login the user's (made once outside the forge, in the
engine's own tool); the forge carries no key, account or configuration.
See [Research a topic](../use/research-a-topic.md).

```
python scripts/forge-engine.py <engine> --packet <dir> --out <file> [--model <word>] [--effort low|medium|high|xhigh|max] [--timeout <seconds>] [--schema <file.json>] [--allow-all] [--sandbox] [--no-profile] [--prompt <text>]
```

- The engine table has one row today, `antigravity`, run through its
  tool `agy`. A new engine is a row of the table and its pair in the
  script's `COMMANDS`; the rows for other tools are to be added when
  wanted. See [Add an engine](../extend/add-an-engine.md).
- What a run does:
  1. Finds the engine's CLI on PATH and checks its version against the
     floor where a bug is known (`antigravity`: 1.1.1); refuses below
     it.
  2. Reads the packet folder, which must hold `packet.md`, the whole
     context of the run. The engine is given that folder as its
     workspace and runs in it, under the project's `tmp/`, never the
     forge root.
  3. Gives the engine a profile of its own for the run: a copy of the
     user's settings with permissions added (reading URLs allowed;
     shell commands, file writes and reads denied for every entry of
     the engine root but `tmp/` and for the run's `hold/` folder), in a
     home folder inside the run folder. The engine is started with
     `HOME` and `USERPROFILE` pointing at it. The profile stays in the
     run folder as its record; the user's global settings are not
     touched.
  4. Records a fingerprint of every file in the packet folder (the
     envelopes and logs of earlier runs left out), runs the engine once,
     non-interactively, stdin closed, with its JSON envelope asked for
     and a time limit set, and compares the folder afterwards. A run
     that changed or added anything in it is refused and nothing is
     filed: read-only is verified, not trusted.
  5. Reads the envelope: `status` must say success and `response` must
     be non-empty; exit 0 with an empty answer is a failure. The
     envelope is saved beside the packet as `envelope.json`; the run
     folder is kept, never cleaned.
  6. Writes the answer to `--out` as a note, with `engine`, `model`
     (as the envelope or the `--model` word says, else "engine
     default"), `usage`, `run` and `status: immutable` put into its
     front-matter, or a front-matter made when the answer has none.
     The caller files, indexes and remakes the ledger.
- Flags:
  - `--model <word>`: the model; recorded in the note.
  - `--effort`: `low`, `medium`, `high`, `xhigh` or `max`.
  - `--timeout <seconds>`: default 1800. Passed to the engine where it
    has a flag, and enforced here a minute later.
  - `--schema <file.json>`: a schema the engine must shape its final
    answer by; off by default.
  - `--allow-all`: passes the engine's "approve every tool call" flag;
    needed when its web tools would otherwise wait for a permission
    nobody can give in a headless run.
  - `--sandbox`: passes the engine's sandbox flag where it has one.
  - `--no-profile`: runs under the user's own settings, with no
    per-run profile: a trial of the engine alone, never a research.
  - `--prompt <text>`: the one sentence the engine is started with;
    the default tells it to read `packet.md` in the workspace and do
    what it says.
- Exit codes: 0, the note written; 1, a refusal with the reason on
  stderr (tool missing, version below the floor, packet without
  `packet.md`, the folder changed by the run, the envelope unreadable,
  the answer empty). The engine's own non-zero exit is reported with
  its stderr.
- Needs: Python 3.8 or newer; the engine's CLI on PATH and logged in;
  `forge_tools.py` beside it.

### forge-cite.py

Verifies the citations of a research note before it is filed: every URL
in the note is opened and its state reported, and an arXiv abstract
page is read for its title, which must match the words the note gives
the source. See [Research a topic](../use/research-a-topic.md).

```
python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20] [--out <report.md>]
python scripts/forge-cite.py --independence <bundle-dir>
```

- It reads the note, or every `*.md` of a bundle directory, and
  collects every http(s) URL with the entry it stands in. It opens each
  URL once (GET, a browser-like User-Agent, redirects followed) and
  gives it one of four states:

  | State | Meaning |
  |---|---|
  | `ok` | 2xx |
  | `dead` | 404 or 410: the page is gone or never existed |
  | `unverifiable` | 401, 403, 429, a timeout or a network error: the page refused or did not answer; not wrong, said so |
  | `mismatch` | an arXiv abstract page whose title shares too few words with the note's entry: the ID points to another paper |

- It prints one line per URL and a count.
- `--out <report.md>`: writes the same as a Markdown report.
- `--timeout <seconds>`: the limit per URL; default 20.
- `--independence <bundle-dir>`: for every card of a research bundle
  that has a note from more than one engine, prints the URLs the notes
  share and the sentences they have in common (only those over sixty
  characters), as counts, and a verdict: a second engine's note that
  shares most of its sources or a third of its sentences with the
  first engine's was written from it, not from the web. No network is
  touched.
- Exit codes: 0 when nothing is dead or mismatched; 1 otherwise; 2 on a
  usage error.
- It does not judge content, does not open paywalls, does not check a
  quote against its page, and writes nothing into the note.
- Needs: Python 3.8 or newer; `forge_tools.py` beside it; network
  access for the URL check.

## Conversions and renders

The tools these scripts resolve from PATH are never installed by a
script; see [Install what the forge needs](../start/install.md). The
conversions are used by [Render an output](../use/render-an-output.md).

### doc2md.py

Converts documents to Markdown through markitdown.

```
python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>] [--recurse] [--force] [--as-list] [--markitdown-path <exe>] [--dry-run] [--list-tools]
```

- Three input notations, which can be mixed and repeated: a single file
  name; a glob (`"*.pdf"`); a list file (plain text, one path or glob
  per line, `#` or `;` starts a comment, relative paths resolved
  against the list file's own directory). A directory is taken with
  `--recurse`.
- Each document becomes `<name>.md` next to it, or in the directory
  `-o` names. An existing `.md` is skipped unless `--force`. `--suffix`
  inserts text before the `.md` extension. A name collision within one
  run gets `_1`, `_2`, and so on.
- `--dry-run`: lists what would be converted and writes nothing.
  `--list-tools`: checks that markitdown is reachable and exits.
- Formats converted: `.pdf` `.docx` `.docm` `.pptx` `.pptm` `.xlsx`
  `.xlsm` `.xls` `.epub` `.html` `.htm` `.csv` `.json` `.xml` `.msg`.
  The legacy binary `.doc`, `.ppt`, `.rtf`, `.odt`, `.odp` and `.ods`
  are reported as unsupported: resave them as `.docx`, `.pptx` or
  `.xlsx` first.
- Needs: Python 3.8 or newer; markitdown, resolved from PATH or named
  by `--markitdown-path`, installed with `pip install
  "markitdown[docx,pptx,pdf,xlsx,xls]"`. The script installs nothing.

### md2pptx.py

Generates a PowerPoint deck from a Markdown deck definition.

```
python scripts/md2pptx.py <definition.md> [--engine pandoc|claude] [--template <file.potx>] [--recipe <recipe.md>] [-o <file.pptx>] [--model <model>]
```

- Two engines, chosen by `--engine`:
  - `claude` (the default): a model does the conversion, running
    Claude Code non-interactively with the official pptx skill, the
    recipe's instructions guiding it. Expensive, never the same twice.
    This is the engine of publishing.
  - `pandoc`: deterministic, one slide per second-level heading,
    nothing interpreted by a model. Cheap, the same result every time,
    a deck for reading. This is the engine of rendering.
- `--template <path>`: a `.potx` or `.pptx` file, typically one in a
  library project. Without it, the `claude` engine designs the visual
  style itself and the `pandoc` engine uses pandoc's built-in one.
- `--recipe <path>`: the recipe the definition was rendered from; the
  `claude` engine reads its Format section.
- `--model <model>`: the model of the headless run; default `opus`; the
  `claude` engine only.
- `-o <file.pptx>`: the output; by default next to the input with the
  same basename.
- Needs: Python 3.8 or newer; `forge_tools.py` beside it, which says
  what pandoc and the `claude` engine need.

### md2docx.py

Converts a Markdown render into a Word document.

```
python scripts/md2docx.py <render.md> [--engine pandoc|claude] [--reference <styles.docx>] [--page-size A4|Letter] [--recipe <recipe.md>] [-o <file.docx>] [--model <model>]
```

- Two engines, chosen by `--engine`:
  - `pandoc` (the default): deterministic; nothing is interpreted by a
    model. Cheap, the same result every time. This is the engine of
    rendering.
  - `claude`: a model does the conversion, running Claude Code
    non-interactively with the official docx skill, the recipe's
    Format section giving its instructions (`--recipe`). Expensive,
    never the same twice. This is the engine of publishing.
- The Markdown render stays the source of truth.
- A YAML front-matter block at the top of the render is read by pandoc
  as metadata and does not appear in the document. Mermaid diagrams
  are not rendered: they land as blocks of code.
- `--reference <path>`: a `.docx`, or a Word template `.dotx` or
  `.dotm`; pandoc takes its styles and ignores its content. Without
  it, pandoc's built-in styles apply.
- `--page-size A4|Letter`: A4 when absent. Applied only without
  `--reference`; with a reference the page setup is the reference
  document's own. The `claude` engine takes the reference document as
  the template it starts from, and A4 where none is given.
- `-o <file.docx>`: the output; by default next to the input with the
  same basename.
- Needs: Python 3.8 or newer; `forge_tools.py` beside it, which says
  what pandoc and the `claude` engine need.

### md2video.py

Makes the format file of a screenplay render: a video, or the timed
events its player plays in the browser. See
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

```
python scripts/md2video.py <render.md> --format video|html-player [--pace 4,8,16] [--date "<date>"] [--section <name>] [--name <name>] [-o <file>] [--frame <seconds> <file.png>]
```

- Reads a screenplay render: the YAML front-matter for the language, a
  title card, a card of what the viewer will see, scenes with a time of
  day, each with a caption of two parts (Now, Why) and a fenced block
  of what the terminal shows, and an end card. It computes the timeline
  from the pace and writes one of two formats, chosen by `--format`:
  - `video`: every frame painted with Pillow as a simulated terminal
    (1280x890) and piped into ffmpeg (H.264, 30 fps). Deterministic.
  - `html-player`: the timeline as JSON of events for the player page
    of the engine, `docs/videos/index.html`, wrapped as a script
    (`forgeVideo({...})` in `<name>.html-player.js`) so that the page
    can load it from a file on disk as well as from GitHub Pages.
- `--pace`: three reading rates in words a second: the principal's
  lines, Claude's answers, the lines that only report a file. Default
  `4,8,16`.
- `--date "<date>"`: the date shown in the tab bar. The pace, the date
  and the look come from the recipe's Format section, as arguments; the
  render carries none of it.
- `--section <name>`: the section of the course the video belongs to
  on the player page.
- `--name <name>`: the name the list shows in the render's language, in
  place of the title card's title. Both go into the `html-player`
  file's data; the page groups the videos by section, sections and
  videos alike in the order of the file names. A file without them is
  listed under its title, after the sections.
- `-o <file>`: the output. By default it lands next to the input with
  the render's basename (`<name>.mp4` or `<name>.html-player.js`).
  Where the output lands under the engine's `docs/videos/`, the player
  page is written anew from the player template with the folder's files
  listed and loaded, since GitHub Pages cannot list a folder.
- `--frame <seconds> <file.png>`: paints one frame of the video at the
  given second to a PNG and stops: a check of the look without the
  whole render.
- Needs: Python 3.8 or newer; `forge_tools.py` beside it. For `video`:
  Pillow and ffmpeg on PATH. Fonts are taken from the system where they
  exist and Pillow's built-in font otherwise. The script installs
  nothing.

## The hooks

A hook is a script that Claude Code runs at a fixed point of its own
work and whose answer it acts on; both are configured in
`.claude/settings.json`.

### hook-walkthrough.py

The per-prompt hook: repeats the one-item walkthrough rule at every
prompt.

```
python scripts/hook-walkthrough.py
```

- Claude Code runs it on every user prompt and adds its standard output
  to the context of that turn. It prints lines on the walkthrough (the
  rule that holds in a long conversation, the verdict line that closes
  every proposition, and the pointer to the skill that holds the full
  shape) and lines of conduct:
  - use the forge's scripts;
  - run the forge's skill at once wherever one covers what is asked;
  - explain and ask before running a command of one's own;
  - change nothing that was not agreed and approved;
  - every question asking the principal to decide is a proposition
    closed by the verdict line, a yes with a question in it being `q`.
- It reads nothing, writes nothing, takes no arguments and is
  independent of the working directory.
- Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

### hook-git.py

The hook that stands on the Bash tool before every command Claude
sends: the wall between reading git and writing it.

```
python scripts/hook-git.py
echo 'git status' | python scripts/hook-git.py --judge
```

- As a hook it reads the command from the hook's JSON on stdin, splits
  it at the shell's separators and judges every part that calls git:
  - a reading verb (status, log, diff, show, fetch, and others) with
    reading flags: allow;
  - the commands that finish a conflict and its step: ask, so that the
    principal is put the command and it runs on his yes. They are
    `add` without `--force` and without the interactive flags,
    `rebase --continue` and `rebase --abort`, `merge --continue` and
    `merge --abort`, `merge <branch>` with one name and no flag, and
    `checkout --ours` or `--theirs` on a file;
  - everything else: deny, with the script of the forge to use instead
    where one exists. Denied are the writing verbs, a verb the script
    does not know (an alias among them), a reading verb with a writing
    flag (`branch -d`, `tag v1`, `config` with a value, `log --output`,
    `fetch --prune`), a global option that changes how git runs (`-c`,
    `--git-dir`, `--work-tree`, `--exec-path`), git inside another
    command (`xargs`, `sh -c`, a substitution) and a part the script
    cannot read.
- A part that is not git is left to Claude Code. The hook answers deny
  where any part is a git it refuses, ask where none is refused and
  one is an asking git, allow where every part is a reading git, and
  nothing otherwise. The reason of a deny names the rule and the door:
  the scripts in `scripts/` are the door to a write of git.
- The hook is for Claude's tools alone; the principal's own git from
  the shell is his. The PowerShell tool stays closed to git whole by a
  deny rule.
- `--judge`: reads one command on stdin and prints the verdict.
- Its cases, every command with the verdict expected of it, are a test
  of the suite (`tests/test_hook_git.py`), run with
  `python -m pytest`; see [Run the tests](../use/run-the-tests.md).
- Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

## The documentation scripts

The three scripts serve the run that generates the documentation; see
[Generate the documentation](../use/generate-the-documentation.md). They
read the documentation map through `docs_map.py`.

### docs-state.py

Computes the state of every page of the documentation from the content
of its inputs and prepares the writers' tasks.

```
python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
python scripts/docs-state.py <map> --previous <path>
```

- For every entry of the map it hashes the entry's text (its `state`
  line excepted) together with the content of every input the entry
  names: a whole file, or the part of a file named after `#` (a section
  by its heading, an item by its ID), hashed as that part, so that a
  change elsewhere in the file leaves the page as it is.
- The generator is hashed with the inputs: the writer's definition and
  the documentation contract, each with its whitespace normalised, so
  that a change of the rule a page is made by regenerates every page
  made by the old rule and a re-wrap of the rule regenerates nothing.
- The page that exists at the entry's path carries in its front-matter
  the hash it was made from, `inputs-hash`. The two are compared and
  the entry's `state` is set in the map:

  | State | Meaning |
  |---|---|
  | `new` | no page at the path |
  | `regenerate` | a page exists, its hash differs |
  | `keep` | a page exists with the same hash |

- A page under `<docs-dir>` that no entry names, and the page of an
  entry the planner marked `remove`, are listed as `remove` (the index
  `README.md` excepted); such an entry gets no task.
- For every `new` or `regenerate` entry one task file is written to
  `--tasks <tmp-dir>`: the engine root, the page's path, the date, the
  version the page is made for (the owning project's intent beside the
  map), the hash the page is to carry, the entry verbatim and the
  titles of the pages it links to. The task is a writer agent's whole
  prompt.
- `--date YYYY-MM-DD`: the date the tasks carry.
- `--previous <path>`: writes the map as last committed to that path
  and stops: the previous map of a run, for the planner.
- An input the map names and the disk does not have is reported and
  hashed as missing; the page is regenerated and its writer reports the
  gap.
- The map's `inputs` are relative to the target's root: the engine root
  when `target: engine`, else the owning project's directory. The
  script rewrites only the `- state:` line of each entry and leaves the
  rest of the map byte for byte.
- Needs: Python 3.8 or newer; `docs_map.py` beside it.

### docs-index.py

Derives the documentation index from the documentation map.

```
python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]
```

- Writes `<docs-dir>/README.md`: one line per page, grouped by section
  in the order of the outline (start, use, about, extend, reference),
  each line the page's title linked to its relative path and the
  entry's `line` (the first sentence of its `says` where an entry has
  no `line`). Before the sections come the reader paths of the map's
  `## Paths` section, each page a link.
- After the sections, a section Articles where `<docs-dir>/articles/`
  holds any: each file's title linked, and its first paragraph as its
  line.
- Deterministic: the same map and the same articles give the same
  index. No model is involved. The index is never edited by hand.
- The front-matter of the index names the map as its one input and
  carries the version of the owning project's intent. The opening
  paragraph is fixed text of this script.
- Needs: Python 3.8 or newer; `docs_map.py` and `forge_tools.py` beside
  it.

### docs-check.py

Mechanical check of the generated documentation.

```
python scripts/docs-check.py <map> <docs-dir> [--fact PATTERN ...]
python scripts/docs-check.py --file <path> [--fact PATTERN ...]
```

- The first form verifies the pages under `<docs-dir>` against the map
  and prints every failure with its file and line:
  - every entry of the map not in state `remove` has its page, and no
    page lies in `<docs-dir>` that the map does not name (the index
    `README.md` excepted);
  - every relative link to a `.md` file resolves;
  - no long dash in the prose of any page (a code span and a fenced
    block are exempt);
  - every page opens with a front-matter;
  - no instance fact: the values of `CLAUDE.local.md` at the engine
    root (every word of four letters or more in a value, looked for
    outside URLs), any e-mail address but a placeholder at
    `example.*`, any absolute path of a machine, and every `--fact`
    pattern given.
- `--file <path>`: in place of a map and a directory, scans one file
  for instance facts only: the values of `CLAUDE.local.md`, an absolute
  path of a machine and the `--fact` patterns. No map, no links, no
  dash and no e-mail rule. This is the scan a render runs on a file it
  has just written; see [Render an output](../use/render-an-output.md).
- Exit code 0 when everything holds, 1 when anything fails.
- The check mends nothing: a page that fails is regenerated, never
  edited by hand. The script carries no name, address or host of its
  own; the instance facts are read from `CLAUDE.local.md` at run time.
- Needs: Python 3.8 or newer; `docs_map.py` and `forge_tools.py` beside
  it.

## The shared modules

These are modules the scripts import. None is a command.

- `forge_repos.py`: what the git scripts share: the engine root, the
  git check, the list of repositories to visit, running git, the state
  of a repository against its origin, what waits on GitHub and how
  what GitHub ran on a commit ended, the two requests to GitHub through
  gh, the files of the global git configuration, the registration of
  the merge driver `ours`, and coloured output. A project is
  `projects/<slug>` or the directory a path names; the scripts carry no
  URL and no identity.
- `forge_tools.py`: what the conversion scripts share: finding an
  external tool on PATH, resolving paths, running a tool, the headless
  Claude Code run, and the console set to UTF-8. Its docstring is the
  one place that says what the conversions need installed.
- `forge_docs.py`: what the scripts that read the documents of a
  project share: front-matter, the records of a history companion, the
  tables of a hand-kept ledger or its archive, the entries of a
  resource index and the threads. A reader never raises on a malformed
  file: it returns what it could read and lists what it could not.
- `docs_map.py`: the one reader of the documentation map, shared by the
  three documentation scripts: the map's entries, the reader paths, the
  root its input paths are relative to and the text of an input part.
- `forge_check.py`: what the mechanical checks of `forge-check.py`
  share: a finding and its report in the shape of the check contract,
  the front-matter keys a template owns, the line numbers of a file and
  the kinds of the versioned documents.

## Portability

The scripts are the only platform-bound layer of the forge and are
written to run unchanged on Linux, macOS and Windows: Python 3.8 or
newer, run as `python scripts/<name>.py`, with paths composed through
`pathlib` and external tools resolved from PATH. The tests run in CI at
every push on Linux and Windows, among them the git scripts, the
ledger, the light check and the git hook's judgement; see
[Run the tests](../use/run-the-tests.md). The conversions are tested
for their failure without the tool alone, and the per-prompt hook is a
writing rule, not a claim, until a run says otherwise. Nothing has run
on macOS: for it the whole set is the writing rule alone.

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
- [Add a script](../extend/add-a-script.md): writing a script of one's own.
- [Add an engine](../extend/add-an-engine.md): adding a row to the engine table.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
