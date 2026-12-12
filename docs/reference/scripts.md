---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: d811caaabdf5260b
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
  - scripts/hook-shell.py
  - scripts/forge_shell.py
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
  - scripts/docs_map.py
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#GitHub
  - projects/forge/10-intent.md#POS.0830
---

# Scripts

This page lists every script of the forge with its synopsis, its options and forms, what it writes and what it needs installed. It is for the user who runs a script and for the extender who writes one. The scripts are the door through which Claude changes git, reads the documents of a project and converts files, so that none of it is done by hand.

## How to read the scripts

The overview table below is the index of the scripts. It is made from the headers of the scripts by `python scripts/forge-scripts.py --write` and is never edited by hand. A script is run as `python scripts/<name>.py`. `python scripts/forge-scripts.py <name>` prints one script's whole header without running it.

Every script that takes a project takes it by its slug or by the path of its directory. In the git scripts the word `forge` names the whole: the engine, and the forge's own project where it is cloned beside it. Where a script takes a slug or a path, `<slug | path>` stands in its synopsis.

The principal is the person whose thinking is being forged. A ledger is the file that shows the state of a project, made from its documents. A walkthrough is the way of settling a list of items one item per message. The harness is Claude Code, the program that runs Claude and its tools; a hook is a script the harness runs at a fixed point. A subagent is an isolated Claude run that sees nothing of the conversation.

## Overview

All scripts live in `scripts/` of the engine.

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
| `forge-github.py` | read one issue, discussion or pull request of a repository on GitHub with its comments, post one reply to it, or make the GitHub release of a tag with its announcement; nothing else on GitHub |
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
| `hook-shell.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: a shell runs a script of the forge or reads git, and never reads, searches or writes a file |
| `hook-walkthrough.py` | UserPromptSubmit hook of the engine: repeats the one-item walkthrough rule at every prompt |
| `md2docx.py` | convert a Markdown render into a Word document: the plain document with pandoc, or the designed one through headless Claude Code |
| `md2pptx.py` | generate a PowerPoint deck from a Markdown deck definition: the designed deck through headless Claude Code, or a plain deck through pandoc |
| `md2video.py` | make the format file of a screenplay render: a video, or the timed events its player plays in the browser |

Modules the commands share, imported and never run:

- `docs_map.py`
- `forge_check.py`
- `forge_docs.py`
- `forge_repos.py`
- `forge_shell.py`
- `forge_tools.py`

## The shared modules

Each module is imported by the scripts and is never run.

- `docs_map.py`: the one reader of the documentation map, shared by `docs-state.py`, `docs-index.py` and `docs-check.py`; it also reads a part of a file, a section by its heading or an item by its ID, which `forge-history.py` uses as well.
- `forge_check.py`: what the mechanical checks of `forge-check.py` share, a finding and its report in the shape of the check contract, the front-matter keys a template owns, the line numbers of a file and the kinds of the versioned documents.
- `forge_docs.py`: what the scripts that read the documents of a project share, the front-matter of a file, the records of a history companion, the tables of a hand-kept ledger or its archive, the entries of a resource index and the threads; a reader there never raises on a malformed file and lists what it could not read.
- `forge_repos.py`: what the git scripts share, the engine root, the list of repositories to visit, running git, the state of a repository against its origin, what waits on GitHub, how GitHub's runs ended and the requests to GitHub through `gh`; it carries no URL and no identity.
- `forge_shell.py`: what the hooks `hook-git.py` and `hook-shell.py` share, a shell command split into its simple commands so that each is judged on its own.
- `forge_tools.py`: what the conversion scripts share, finding an external tool on PATH, resolving paths, running a tool, the headless Claude Code run, the console set to UTF-8 and the parser of a command whose `--help` prints the script's header.

Whatever calls `gh` serves GitHub alone and belongs to development of the forge. It goes through the shared module of the repositories, `forge_repos.py`. The scripts that make requests to GitHub are `forge-github.py`, `forge-ci.py` and `forge-status.py`. Every release of the engine gets a release on GitHub, made through `forge-github.py release`.

## The scripts

### `forge-scripts.py`

Lists the scripts, writes the list as their index page, prints the header of one script and says which headers are out of shape.

```
python scripts/forge-scripts.py
python scripts/forge-scripts.py <name>
python scripts/forge-scripts.py --write [<file>]
```

Forms:

- Without an argument: reads every `*.py` beside itself and prints the commands, one entry each with its name and the first sentence of its header, then the modules the commands share, by name alone. A file is a command when it has a main guard. The listing takes no word to search by.
- With a name (`forge-save` or `forge-save.py`): prints that script's whole header without running it. A hook, which takes no `--help`, is read the same way.
- With `--write`: writes the index, one row per command, to `.claude/reference/scripts.md` or to the file named, its directory made where missing. Where a header cannot be read nothing is written.

Below the listing it names every command whose header is out of shape. A header opens `<name>.py - <what it is for>` and carries SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS and EXAMPLES under those names and in that order, EXAMPLES last and any further section between them. WHAT IT DOES opens with a line `Writes:` that says what the script writes or `nothing`. Every option the script gives its parser by `add_argument` stands in the SYNOPSIS, and the parser is made by `forge_tools.parser` so that `--help` prints the header.

Writes: nothing; with `--write` the index of the scripts. No model, no git, no network. It runs none of the scripts and imports none.

Exit codes: 0; 1 where a file has no header or cannot be read as Python, where a header is out of shape and where no script carries the name given; 2 on a usage error.

Needs: Python 3.8 or newer, `forge_docs.py` and `forge_tools.py` beside it.

### `forge-save.py`

Saves the Forge to git: commits and pushes the engine and every project that is a repository of its own.

```
python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]
```

Forms:

- Without arguments: visits the engine and every project that is a repository of its own, and gives each one with changes its own commit.
- With a slug or a path: saves that one repository only. `forge` names the whole, the engine and the forge's own project where it is cloned beside it, each its own commit with one message for both.
- `-m` gives the message, `-F` reads it whole from a file. Both at once are refused. Given neither, the script makes a message of the shape `save N file(s)` with the files in the body, one to a line. After the commit it prints the subject alone.
- `--tag <name>` tags the commit and pushes the tag with it. It needs one repository, so a slug is required. When there is nothing to commit, the current HEAD is tagged. With `forge` the same tag goes on both repositories. An existing tag is refused.

Per repository the script stages everything, commits and, when an origin is configured, pushes. A project directory without a repository is skipped with a note (bare) or refused (slug). A directory the engine tracks is the engine's and passed over. Without an origin the commit is kept locally and reported.

Rebase: only where the remote's branch has moved on as well, so that the histories diverged, the remote changes are integrated first by rebase. A branch that is merely ahead is pushed as it stands, so that a merge made by hand keeps its merge commit. A clean repository that is ahead of its upstream is pushed the same way. A branch with no upstream yet reaches the remote with its first commit.

Conflict: a rebase that conflicts is left standing, the commit made and nothing lost. The script prints the files in conflict and the step that follows, then this script again, which pushes the clean repository that is ahead. The step is described in [Settle a conflict](../use/settle-a-conflict.md).

Refusal: a repository with a rebase or a merge already in progress is refused before anything is staged, so that conflict markers are never committed. A tag that exists is refused.

The script never sets an identity or a remote and never initialises a repository. It never uses `git add -f` and never `git clean`.

Writes: git of the engine and of the projects. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-pull.py`

Pulls the latest Forge from its remotes: the engine, which is its upgrade channel, and every project that has an origin.

```
python scripts/forge-pull.py [slug | path]
```

Forms:

- Without arguments: pulls the engine, then every project that has an origin configured.
- With a slug or a path: pulls that one repository. `forge` means the engine and the forge's own project beside it.

Pulls are fast-forward only. A repository with unsaved changes is not touched: it is reported and skipped (bare) or refused (slug). A project without a repository or without an origin is reported and skipped. A repository whose history has diverged from its origin is refused and nothing is pulled. The script never merges.

It looks before it pulls and names a failure by what it was. An origin that could not be reached is said as "unreachable" with git's own reason and left, the others are pulled, and the run ends with an error naming every repository it could not reach. A branch the origin does not have ("no upstream") has nothing to pull and is no error.

Tags: of an origin reached it fetches every tag and names the new ones. An existing tag is never moved. A tag the origin has elsewhere is said with git's reason and left.

After a pull it prints where the repository moved from and to (before: hash and subject, after: hash and subject) and the subjects of the commits between, so that the releases crossed (`release <version>`) can be read off and their Action required lines looked up in `RELEASE-NOTES.md`.

Writes: git and the working tree of every repository it pulls. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-status.py`

Reports the git state of the engine and every project.

```
python scripts/forge-status.py [slug | path] [--remote]
```

First it prints the global configuration file git actually reads and the registration of the merge driver ours in it: "ok", or the keys that are missing. An unregistered clone silently falls back to a conflict on the derived files.

Then for the engine and each project, or for the one named (`forge` means the engine and the forge's own project beside it), it prints these lines:

- unsaved changes, or "clean"
- `branch:`, the branch it is on
- `last commit:`
- `origin:`, or "no origin" or "not under git"
- `identity:`, shown where a `user.name` or `user.email` is set in the repository itself, which wins over the per-host stanza and which the forge never sets

With `--remote` it fetches each repository's origin and adds:

- `remote:`, the branch against the origin: "up to date", "behind N", "ahead N" or "diverged (ahead N, behind M)"; "no upstream" where the origin was reached and has no such branch; "unreachable", with git's own reason, where it could not be reached. A state is said only of an origin the script has just seen, and the script goes on to the next repository and ends green.
- `to main:`, for a repository on a branch other than main only: "ahead N, behind M", the commits the branch has that the origin's main lacks and those main has that the branch lacks, which is what a merge into main will meet; "could not be read", with git's own reason, where the origin's main was not reached. On main the line is left out.
- `github:`, what waits on GitHub outside git, read through `gh`: the open pull requests, the open issues and the discussions nobody of the repository has answered, one line each. Whatever keeps it from reading, such as no `gh`, an origin that is not GitHub, no login or no network, is one line saying so.
- `ci:`, where GitHub ran anything on the commit the origin's branch stands at: how it ended (passing, failing or running), a failed job with its workflow, the step it stopped at and what says why. An open pull request's line ends with the state of its own run.

Without the flag the script touches no network. It reports and offers and never pulls or merges. The waiting for a run that has just begun belongs to `forge-ci.py`.

Writes: nothing; with `--remote` git's record of each origin, by a fetch, the working tree untouched. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it; `gh` on PATH and logged in for the `github:` line.

### `forge-ci.py`

Says how what GitHub ran on the head of a repository's origin ended, waiting for it where asked.

```
python scripts/forge-ci.py [slug | path] [--wait] [--limit <minutes>]
```

For the engine and every project that is a repository, or for the one named (`forge` means the engine and the forge's own project beside it), it takes the commit the origin's branch stands at as git last saw it and reads through `gh` how what GitHub ran on it ended: passing, failing, running or none. A failed job is named with its workflow and the step it stopped at. Below it stands what says why: what GitHub noted at the job, or the part of the job's log that says it, or the short summary of the test run where the log has one. Everything GitHub ran on the commit is read, a deployment as much as a test.

Options:

- `--wait`: asks again every quarter of a minute until no job is running and then says how they ended. A repository that carries workflows and shows no job yet is waited for as well, for the two minutes GitHub may take to start one. This is the reading after a push by `/save` and `/release`.
- `--limit <minutes>`: after that many minutes (20 where not given) it says that jobs still run and ends.

A state said is no failure of the report: the script ends green whatever the jobs did. Whatever keeps it from reading, such as no `gh`, no login, no network or an origin that is not on GitHub, is one line saying so. A repository without an origin, without an upstream or with nothing run on its head is said in a line and passed.

It is not `forge-check.py`, which runs the mechanical clauses of the forge's checks on a project.

Writes: nothing; it fetches nothing and uses no model. Needs: Python 3.8 or newer; git on PATH; `gh` on PATH and logged in; `forge_repos.py` and `forge_tools.py` beside it.

### `forge-github.py`

Reads one issue, discussion or pull request of a repository on GitHub with its comments, posts one reply to it, or makes the GitHub release of a tag with its announcement. It does nothing else on GitHub.

```
python scripts/forge-github.py read <number> [--project <slug | path>]
    [-o <file>]
python scripts/forge-github.py reply <number> -F <file>
    [--project <slug | path>] [--dry-run]
python scripts/forge-github.py release <tag> [-F <file>] [--announce]
    [--title <text>] [--target <commit>]
    [--project <slug | path>] [--dry-run]
```

The repository is the one the origin of the engine names, or with `--project` the origin of that project. The script carries no address and takes none, so it reaches no repository but one cloned here. GitHub is asked through `gh`. No model is used. The commands that use it are described in [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).

`read`: finds what carries the number, a discussion, an issue or a pull request, and prints it as Markdown in the shape of a file of the bundle `sources/github-issues/`.

- The print opens with a heading of the kind, the number and the title, then Source, Author, Opened, for a discussion its Category, and the State at download with the count of the comments and the day. The text follows as its author wrote it, then every comment under `## Comment by <login>, <day> <time> UTC`, a reply under `### Reply by ...`.
- With `-o` it writes that to a new file and refuses one that exists.
- Every comment is read, page by page. Where a comment carries more replies than one request returns, the script refuses and writes nothing.
- A pull request is printed in the same shape with its Branch (`<owner>:<branch> into <base>`), its Head, its Changes (the counts of commits, files and lines) and On GitHub (whether GitHub can merge it and how its checks ended). After the text come `## Commits` and `## Files`, the first hundred of each with a line saying how many are not listed, then the reviews and the comments in the order written. A review stands under `## Review by <login>, <day> <time> UTC: <state>`.
- For a pull request it fetches the head from the origin into `refs/pull/<number>/head` and prints below the item, never into the file of `-o`: the ref and its commit, how many commits the pull request has of its own and how many of the base it lacks, whether a merge into the base as it stands here would be clean or which files would conflict (tried in memory, nothing checked out), and the two git commands that read the change. A head that could not be fetched, or a git too old to try a merge in memory, is said in a line and the item is printed all the same.
- Where the text names a pull request or an issue of another repository, a line names it with the command that reads it where that repository is cloned here, and says so where it is not.
- The script merges nothing.

`reply`: posts the text of the file `-F` names as one comment on that issue, discussion or pull request, under the login `gh` carries, and prints the address of the comment. A reply cannot be taken back in silence, so Claude posts one on the principal's word. `--dry-run` prints where the text would go, under which login, and the text, and posts nothing.

`release`: makes the GitHub release of the tag `v<version>`.

- The title is `<tag> - <what the release brings>`, read from the subject of the commit `release <version>: ...` in the log, or what `--title` gives.
- The text is `RELEASE-NOTES.md` at the root of the repository: the section of that version and every section above the last release before it, headings kept, lines joined. With `-F` the text of that file opens the release above the sections.
- With `--announce` GitHub opens a discussion in the category Announcements, linked to the release.
- The tag stands on the origin already, set by the save of the release (`forge-save.py --tag`). The script refuses where it does not. The one exception is a release made up late: `--target` names the commit and GitHub makes the tag there.
- The release is marked the latest only where no later version has a release commit.
- It prints the address of the release and of the announcement. `--dry-run` prints what would be made and the text, and makes nothing.

What it posts is not wrapped. GitHub keeps every line break, and the forge's prose is hard-wrapped at about 72 columns, so before a text goes out the lines of every paragraph, list item and quoted paragraph are joined into one. A fenced or indented block of code, a table row, a heading, a rule, a line of HTML and a line that ends in a hard break stay as they are. The file a text is read from may stay wrapped.

Refusals (exit 1, the reason, nothing written or posted): a project that does not exist; an origin that is not on GitHub; a number that is no issue, discussion or pull request there; whatever kept `gh` from answering, in its own words; a file of `-o` that exists or whose directory does not; a file of `-F` that does not exist, is not UTF-8 or is empty. For a release also: a tag that is not `v<version>`, a tag that has a release already, a tag the origin does not have without `--target` and one it has with it, an origin that could not be asked, a `--target` that is no commit, a version without a section in the release notes, and a version without a release commit where no `--title` is given.

It edits nothing, closes nothing, deletes nothing and merges nothing.

Writes: with `read -o` one new file; with `read` of a pull request the commits of its head and the ref `refs/pull/<number>/head` in the repository here, no branch and nothing in the working tree; with `reply` one comment on GitHub; with `release` one release on GitHub, with `--announce` its discussion too, and with `--target` the tag it hangs on. Nothing with `read` of an issue or a discussion alone, or with `--dry-run`. Needs: Python 3.8 or newer; git on PATH; `gh` on PATH and logged in; `forge_repos.py` and `forge_tools.py` beside it.

### `forge-statusline.py`

Prints the forge's status line for Claude Code, or switches it on or off in a user's own settings. Its use is described in [Switch on the status line](../use/switch-on-the-status-line.md).

```
python scripts/forge-statusline.py            # the status line itself: Claude Code's JSON on stdin
python scripts/forge-statusline.py --on [--replace] [--settings <file>]
python scripts/forge-statusline.py --off [--settings <file>]
```

Forms:

- Without arguments: it is the status line itself. Claude Code runs it at every refresh with the session's JSON on stdin and shows what it prints, two lines.
- `--on`: switches the status line on in the user's own settings, the engine's `.claude/settings.local.json` unless `--settings` names another file. A status line of the user's own is never replaced without `--replace`.
- `--off`: removes the forge's status line, and only that.

The two lines:

1. Where the session is: the project last named in `/forge` or `/thread` and the session's name; the thread taken up with `/thread <ID>` while it is open, else the count of the project's open threads with the high and the blocking among them; the model and its effort, the context, the prompt cache and the rate limits.
2. What is unsaved: the engine with its last tag and the commits since, the forge's own project where it is cloned, and the other projects that have changes, commits not pushed or commits not pulled.

The project and the thread are read from the commands the principal typed, as the session's transcript holds them. That shape is Claude Code's own and not documented, so a change of it leaves the project out, never the line. Git and the threads are read at most once in a short interval, the transcript only where it grew. The status line is an optional piece, offered by `/setup` and never in the shared settings.

Writes: its cache files in the system temp directory; with `--on` or `--off` the status line in the user's settings file. It uses no network. Needs: Python 3.8 or newer; git on PATH; `forge_docs.py`, `forge_repos.py` and `forge_tools.py` beside it.

### `forge-clone.py`

Brings an existing project into the Forge by cloning its repository into `projects/`.

```
python scripts/forge-clone.py <url>
```

It clones the repository at the URL into `projects/<repository name>`. The directory name falls out of the URL, and an existing directory is never overwritten. The commit identity is git's: the script sets none and carries no identity and no URL. Afterwards it reports facts: the last commit, the origin, the commit identity git resolves for the fresh clone, and the project file, its kind and language, or what a project without the file is. A project with neither file nor ledger was not scaffolded by the forge, which is a fact and not a defect.

Writes: a new directory under `projects/`, the clone of the repository. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-branch.py`

Switches one Forge repository to a branch, creating it if needed, or reports which branch it is on.

```
python scripts/forge-branch.py <slug | path> [branch]
```

Forms:

- With a branch name: switches the repository to that branch, creating it from the current state when it does not exist yet. `main` switches back.
- Without a name: reports the current branch and lists the branches the repository has.

The repository is named by its slug or path. `forge` means the engine and the forge's own project beside it, both switched together. There is no bare form. Unsaved changes stop the switch: save first with `forge-save.py`. Merging, deleting and pushing branches stay with git. A new branch reaches the remote by the first save made on it, and a merge into main is done by hand or by merge request. A release is made from main only.

Writes: git of one repository where a branch is named; nothing where it only reports. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` beside it.

### `forge-config.py`

Shows or sets the global git configuration the forge needs, through git alone.

```
python scripts/forge-config.py
python scripts/forge-config.py --register [--zdiff3]
python scripts/forge-config.py --guard [--unset-identity]
python scripts/forge-config.py --identity <host> <name> <email> [--replace]
```

Every read and write goes through `git config --global`, so it lands in the file git itself reads, wherever that lies. The script names no path to it. A key that already carries the value asked is reported and left. A key that carries another value is reported and left as well, never overwritten, unless `--replace` is given for an identity. Values are compared as git stores them, so a name differing in a diacritic differs.

Forms:

- Bare: shows what is there, the file git reads, the registration of the merge driver ours, the guard, a global identity and the per-host identity stanzas. It changes nothing.
- `--register`: the merge driver ours and the settings it needs, once per place: `merge.ours.driver true`, `merge.renormalize true`, `rebase.backend merge` and `rerere.enabled true`. `--zdiff3` adds `merge.conflictStyle zdiff3`. They hold for every repository the configuration serves.
- `--guard`: sets `user.useConfigOnly true`. It bites only once no global `user.name` or `user.email` is left, and `--unset-identity` removes them.
- `--identity <host> <name> <email>`: writes the two stanzas of one host, `includeIf "hasconfig:remote.*.url:https://<host>/**"` and `includeIf "hasconfig:remote.*.url:git@<host>:*/**"`, each with `path = .gitconfig-<host>`, a path relative to the global file. Then it writes that file with `[user]` name and email where it is missing. A stanza that carries another path and an identity file that carries another name or e-mail are reported and left; `--replace` rewrites them.

Writes: the user's global git configuration and, with `--identity`, the identity file beside it. Nothing when run bare. Needs: Python 3.8 or newer; git 2.36 or newer on PATH; `forge_repos.py` and `forge_tools.py` beside it.

### `forge-history.py`

Prints the history of one item of a project, by its ID, as one timeline. The command behind it is described in [Read the history of an item](../use/read-the-history-of-an-item.md).

```
python scripts/forge-history.py <ID> <slug | path> [--full]
```

An item is named by its ID (`PREFIX.NNNN`, four digits and a fifth beyond 9999). A short form is read as the full one, for example `pos580` as `POS.0580`. `forge` is the engine's own project. `--full` gives every Was in full instead of shortened to its first sentences.

It prints three parts:

1. Today: the file that holds the item and its wording, from the line that opens the item to the next item or heading.
2. Timeline: one line per event, oldest first, each with its version, the date where the log has one, and what happened: `born`, `changed`, `closed`, `removed` or `approved` from the records of every history log of the project whose subject names the ID; `mentioned by <ID>` from the records of other items that name it in their reason, Action or Was; `archive` from the rows of the history archives that mention it. A record's reason follows its line, its Action and its Was follow as marked lines.
3. Cited today: every other place in the project that names the ID, as `file:line` and the line, shortened.

Long texts are wrapped at 78 columns with a hanging indent. An ID with no item and no record is said so. The pages of `docs/`, the map, the renders, the resources and `tmp/` are never searched. Why a record is appended by a script is explained in [Versioning and history](../about/versioning-and-history.md).

Writes: nothing. No model. Needs: Python 3.8 or newer; `forge_repos.py` and `docs_map.py` beside it.

### `forge-report.py`

Gives a reviewer's report its unique name, renaming the file in place.

```
python scripts/forge-report.py <path>
```

The command that files a report writes it into the project's `reviews/` or `challenges/` as `YYYY-MM-DD-<kind>-<name>.md` and then calls this script with the file's path. The script takes the local time to the minute and the first four hex characters of the SHA-256 of the file's bytes, renames the file in place to `YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md` and prints the new path. Two branches then never make the same name. The names given before the rule stay as they are.

Refusals (exit 1, with the reason printed): a path that is not a file; a name that already carries the tail `-HHMM-<hash>`; a name that ends in a run number (`-2.md`); a target name that exists. It changes no name but the one it was given.

Writes: the name of the one file given. No model, no git. Needs: Python 3.8 or newer.

### `forge-record.py`

Appends one record to a history companion, or one decision to a project's `decisions.md`, at the end of the file and nowhere else.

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

Why the write is a script is explained in [Versioning and history](../about/versioning-and-history.md).

Forms:

- `history`: takes the versioned document by its path inside the project and writes to its companion beside it, `<file>.history.md`, which must exist. The record is one line, `- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <action> | Was: <was>`. The date is today, the version is the one the document's header carries now, and the author is the handle of the instance file. `--action` is what the user must do after the change.
- `decision`: writes the next decision of the project's sequence, ten above the highest, with the Decision and the Reason wrapped at 72 columns.

Options that take text from a file:

- `--reason-file <path>`: the reason, read from a file.
- `--was-file <path>`: the `Was` field, read from a file; the paragraphs of `Was` are divided by `<br>`.
- `--decision-file <path>`: the decision text, read from a file.

These files are read from the engine's `tmp/`, the lines of a paragraph joined by a space. A long text is given this way because a command with a command inside it, such as `--was "$(cat file)"`, is put to the principal by the harness at every record. A field given both ways is refused.

`--kind` is one of `created`, `changed`, `closed`, `removed` or `approved`. `--instance <path>` names the instance file that gives the author. `--dry-run` prints what would be written and writes nothing.

The author is read from `**Author:**` in `CLAUDE.local.md` at the engine root, or from the file `--instance` names. Where it gives none, the script refuses and names `/setup`. The handle is never guessed.

Refusals (exit 1, the reason printed, the file untouched): a project, a document or a companion that does not exist; a kind outside the five; a record other than `created` without a reason, and a `created` record with one; a line break in any field; ` | `, `Action: ` or `Was: ` inside the subject, the kind, the reason or the action. The line endings of the file are kept, CRLF or LF. After the write the script reads the last record back and refuses if it is not the one it wrote.

Writes: one record at the end of a history companion, or one decision at the end of `decisions.md`. Nothing with `--dry-run`. No model, no git. Needs: Python 3.8 or newer; `forge_docs.py`, `forge_repos.py` and `forge_tools.py` beside it; the instance file, for the author.

### `forge-ledger.py`

Makes the ledger of a project at read time from its documents.

```
python scripts/forge-ledger.py <slug | path> [--out PATH]
```

It reads twelve kinds of document and builds `ledger.md` in the shape of `templates/ledger.md`, the template's own comments kept:

- the project file
- the artefacts' headers
- the histories
- the decisions
- the index of the sources
- the research notes
- the reviews and the challenges
- the provenance of the renders and of the documentation index
- the published companions
- the work specifications
- the threads
- `ledger.archive.md`

Dependencies are the citations of another project's documents. An unparsable file is a line `unparsed: <file>:<line>` in the header, never a crash, and the exit code is 0. The slug `forge` is the engine's own project.

It writes `ledger.md` only on a project of the current shape whose ledger is out of git's index. On a project of the shape before the migration, and where the ledger is tracked, `ledger.md` is the hand-kept ledger and is never written: the script prints to stdout or to the file of `--out`, the dry run of a real project going to `tmp/`.

Writes: `ledger.md` of the project, or the file of `--out` in its place; nothing where `ledger.md` is hand-kept or tracked by git. Needs: Python 3.8 or newer; git on PATH; `forge_docs.py`, `forge_repos.py` and `forge_tools.py` beside it; `templates/ledger.md`.

### `forge-migrate.py`

Brings one project to the shape today's engine reads. The command behind it is described in [Migrate a project](../use/migrate-a-project.md).

```
python scripts/forge-migrate.py <slug | path>            # dry run
python scripts/forge-migrate.py <slug | path> --apply    # perform
python scripts/forge-migrate.py <slug | path> --undo     # take back
python scripts/forge-migrate.py <slug | path> --comments [--apply]
python scripts/forge-migrate.py <slug | path> --blocker [--apply]
```

Forms:

- No flag: a dry run. It prints the marks and, for every step still missing, what it would change.
- `--apply`: runs the missing steps, each verifying its own mark afterwards.
- `--undo`: takes back the last `--apply` from the script's own manifest in the engine's `tmp/`. Changed and deleted tracked files are restored from the index, created files removed, the ledger put back into the index and the `.gitignore` line taken out.
- `--comments`: a step of its own, run on the owner's word. In every file made from a template that is not immutable, the skeleton's comment is replaced by the line that names the skeleton, `<!-- Shape: templates/<name>.md -->`. A file without the comment gets the line where the skeleton has it. Only a comment the skeleton carries today is replaced in an artefact, a recipe or a work specification, and any other is left and counted. A recipe whose genre the file does not tell is printed and left. Dry without `--apply`.
- `--blocker`: a step of its own of the same kind. In the documents of the chain and the Markdown files of `work/`, a TBC that says whether it blocks in the wording before is brought to the one mark in its brackets: `blocks estimation: X` becomes `blocker: X`, and `Blocks realisation: X.` at the end of an item moves into the brackets as `; blocker: X`. An item where text follows the old mark, one that carries the mark already or more than one old wording, and one without brackets after its ID is printed and left for the hand. Dry without `--apply`.

The shape of a project is a set of marks, one per step, never an engine version in the project. The order of one run is A, B0, B, C1, D; a library takes A, B0, B and D.

- A: the fields that change with an operation leave the headers of the artefacts, the work specifications, the recipes, the indexes and the map.
- B0: `project.md` is made from `templates/project.md`: `project` the slug, `kind` and `language` from the hand-kept ledger's header (`thought` and `en` when absent), `fixture: true` for a slug that starts with `fixture`.
- B: what only the ledger knew becomes records (the mining of a brief, the state of a work product, a source's date, origin and form, a published file's provenance). The hand-kept ledger is copied as it stands to `ledger.archive.md`, `ledger.md` is taken out of the index (`git rm --cached`, nothing deleted) and put into the project's `.gitignore`. A Waiting line without an ID is printed for the principal.
- C1: `threads.md` is cut into `threads/THR.NNNN.md` files from `templates/thread.md`. Its `origin` is guessed and printed for the principal's judgement. What follows the last thread and is not a thread is printed. The old file is deleted from the tree.
- D: `.gitattributes` from `templates/gitattributes`; the engine carries a list of its own, which the step only verifies.

Refusals: `--apply` refuses, where the project is a repository of its own, a working tree with unsaved changes to tracked files, a branch behind or diverged from its origin, an origin that could not be reached and any branch but main. A project outside git gets none of these refusals: the forge runs no git on it, the way back is the backup its user takes before `--apply`, `--undo` refuses there, and a run that stops midway is finished by running it again. The author of every record it writes is the handle of the instance file, and without it the script refuses. It commits nothing; `/save` follows. The slug `forge` is the forge's own project.

Writes: nothing in a dry run. With `--apply` the files of the project its steps change, git's index for `ledger.md` and the manifest in the engine's `tmp/`; with `--undo` it restores them from git. Needs: Python 3.8 or newer; git on PATH; `forge_repos.py` and `forge_tools.py` beside it; the templates `project.md`, `thread.md` and `gitattributes`.

### `forge-check.py`

Runs the mechanical clauses of a check as a program instead of a model.

```
python scripts/forge-check.py light <slug | path> [--out PATH]
```

Form: `light <slug | path>` runs the clauses of the Lens of `.claude/agents/check-light.md` that are a comparison of files, the bookkeeping of one project, and prints a report in the shape of the check contract: the verdict line, the findings ranked by severity, each with Where (`file:line`, relative to the project), the rule with its owner and one fix, with "immediate fix:" where it is pure bookkeeping. No ID is given, because the check command numbers and files a report. A section "Left to reading" closes the report and names the clauses of the Lens the script does not verify. It reads only; with `--out PATH` the report is written to that file instead, its directory made where missing. Exit code 0 always: the report is the result.

Writes: nothing; with `--out` the report, to that file. Needs: Python 3.8 or newer; git on PATH; `forge_check.py`, `forge_docs.py`, `forge_repos.py`, `forge_tools.py` and `forge-ledger.py` beside it; `templates/`.

### `forge-engine.py`

Runs one packet on a model of another family and brings its answer back as a note. It is the command-line adapter of the forge: one script, one table of engines, the login the user's own, made once outside the forge in the engine's own tool. The forge carries no key, account or configuration. The command behind it is described in [Research a topic](../use/research-a-topic.md).

```
python scripts/forge-engine.py <engine> --packet <dir> --out <file>
    [--model <word>] [--effort low|medium|high|xhigh|max]
    [--timeout <seconds>] [--schema <file.json>] [--allow-all]
    [--sandbox] [--no-profile] [--prompt <text>]
```

What happens, in order:

1. Finds the engine's tool on PATH and checks its version against the floor where a bug is known; it refuses below it.
2. Reads the packet folder, which must hold `packet.md`, the whole context of the run. The engine is given that folder as its workspace and runs in it, under the project's `tmp/`, never the forge root.
3. Gives the engine a profile of its own for the run, in `.home/` of the run folder: a copy of the user's settings with permissions added. It allows reading URLs and denies commands, file writes and reading of every entry of the engine root but `tmp/` and of the hold folder of the run. The engine is started with its home pointing at that profile. The user's global settings are not touched. `--no-profile` runs without it.
4. Records a fingerprint of every file in the packet folder, runs the engine once, non-interactively, with its JSON envelope asked for and a time limit set, and compares the folder afterwards. A run that changed or added anything in it is refused and nothing is filed.
5. Reads the envelope: its status must say success and its response must be non-empty. The envelope is saved beside the packet as `envelope.json`, and the run folder is kept.
6. Writes the answer to `--out` as a note, with `engine`, `model`, `usage`, `run` and `status: immutable` in its front-matter. The caller files, indexes and remakes the ledger.

Flags:

- `--prompt`: the one sentence the engine is started with; by default it reads `packet.md` in the workspace and does what it says.
- `--allow-all`: passes the engine's flag to approve every tool call, needed when the engine's web tools would otherwise wait for a permission nobody can give in a headless run.
- `--sandbox`: passes the engine's sandbox flag where it has one.
- `--no-profile`: runs under the user's own settings, a trial and never a research.
- `--schema`: a JSON schema file the engine must shape its final answer by; off by default.
- `--timeout`: seconds for the run, 1800 by default; passed to the engine where it has a flag and enforced here a minute later.

The table of engines, one row each. A new engine is a row and its pair in the script's command table, as described in [Add an engine](../extend/add-an-engine.md).

| Engine | Tool | Envelope |
|---|---|---|
| `antigravity` | `agy` | status, response, usage, duration and number of turns; the model is not in the envelope, so the `--model` word is recorded |

The rows `codex`, `claude` and `copilot` are named in the header as rows to add when wanted.

Exit codes: 0 the note written; 1 a refusal with the reason on stderr (tool missing, version below the floor, packet without `packet.md`, the folder changed by the run, the envelope unreadable or the answer empty). The engine's own non-zero exit is reported with its stderr.

Writes: the note at `--out`; the envelope of the run into the packet folder; the engine's profile, `.home/`, into the folder above it. Needs: Python 3.8 or newer; the engine's own tool on PATH, at or above the floor, with the user's login made once in that tool (`agy` for antigravity); `forge_tools.py` beside it.

### `forge-cite.py`

Checks that every web address a research note cites opens, before the note is filed, or measures how far the notes of two engines in a research bundle are independent. The command behind it is described in [Research a topic](../use/research-a-topic.md).

```
python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20]
    [--out <report.md>]
python scripts/forge-cite.py --independence <bundle-dir>
```

Forms:

- A note or a bundle directory: reads the note, or every `*.md` of a bundle directory, and collects every http or https address with the entry it stands in. It opens each address once (GET, redirects followed, the time limit per address) and classifies it:
  - `ok`: a 2xx answer.
  - `dead`: 404 or 410, the page is gone or never existed.
  - `unverifiable`: 401, 403, 429, a timeout or a network error; the page refused or did not answer, which is not wrong.
  - `mismatch`: an arXiv abstract page whose title shares too few words with the note's entry, which is the mark of a fabricated citation.
  
  It prints one line per address and a count, and writes the same as a Markdown report to `--out` when given. Exit 0 when nothing is dead or mismatched, 1 otherwise, 2 on a usage error.
- `--independence <bundle-dir>`: for every card of a research bundle that has a note from more than one engine, prints the addresses the notes share and the sentences they have in common, as counts, and a verdict. A second engine's note that shares most of its sources or a third of its sentences with the first engine's was written from it and not from the web. The sentences counted are the longer ones, over sixty characters. No network is touched.

It does not judge content, does not open paywalls and does not check a quote against its page. A 403 is the normal answer of a site that blocks bots and is never counted as a failure. Nothing is written into the note.

Writes: nothing; with `--out` the report, to that file. Needs: Python 3.8 or newer; the network, but for `--independence`; `forge_tools.py` beside it.

### `doc2md.py`

Converts documents (Word, PowerPoint, PDF, Excel and more) or a web page by its address to Markdown, through markitdown. The command behind it is described in [Register a source](../use/register-a-source.md), and the render that uses it in [Render an output](../use/render-an-output.md).

```
python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>]
    [--name <name>] [--recurse] [--force] [--as-list]
    [--markitdown-path <exe>] [--dry-run] [--list-tools]
```

Input notations, which can be mixed and repeated:

- a single file name
- a glob, such as `"*.pdf"` or `"docs/**/*.pptx"`
- a list file: plain text, one path or glob per line, `#` or `;` starting a comment, relative paths resolved against the list file's own directory
- a directory, with `--recurse`
- a web address, http or https: that one page is downloaded into the engine's `tmp/` and converted like a file, and no link on it is followed. `--name` gives the downloaded file, and so the `.md`, its name, for a single address only; without it the name is the last part of the address.

Options:

- `-o <dir>`: the directory for the `.md` files; by default each lands beside its document.
- `--suffix <text>`: inserts text before the `.md` extension (`--suffix .text` gives `report.text.md`).
- `--force`: overwrites an existing `.md`; otherwise it is skipped.
- `--dry-run`: lists what would be converted and writes nothing.
- `--list-tools`: checks that markitdown is reachable and exits.
- `--markitdown-path <exe>`: names the markitdown program instead of resolving it from PATH.

A name collision within one run gets `_1`, `_2` and so on. Handled extensions: `.pdf`, `.docx`, `.docm`, `.pptx`, `.pptm`, `.xlsx`, `.xlsm`, `.xls`, `.epub`, `.html`, `.htm`, `.csv`, `.json`, `.xml`, `.msg`. The legacy binary `.doc`, `.ppt`, `.rtf`, `.odt`, `.odp` and `.ods` are reported as unsupported; they are resaved as `.docx`, `.pptx` or `.xlsx` first.

Writes: `<name>.md` beside each document, or in the directory of `-o`; a web page it downloads, into the engine's `tmp/`. Nothing with `--dry-run` or `--list-tools`. Needs: Python 3.8 or newer; conversion is done by markitdown alone, resolved from PATH or named by `--markitdown-path`. The script never installs anything; see [Install what the forge needs](../start/install.md).

### `md2docx.py`

Converts a Markdown render into a Word document: the plain document with pandoc, or the designed one through headless Claude Code.

```
python scripts/md2docx.py <render.md> [--engine pandoc|claude]
    [--reference <styles.docx>] [--page-size A4|Letter]
    [--recipe <recipe.md>] [-o <file.docx>] [--model <model>]
```

Engines, chosen by `--engine`:

- `pandoc` (the default): deterministic. Nothing is interpreted by a model. Cheap, the same result every time. This is the engine of `/render`.
- `claude`: the script runs Claude Code non-interactively with the official docx skill, and the recipe's Format section gives the model its instructions (`--recipe`). Expensive, never the same twice. This is the engine of `/publish`.

The Markdown render stays the source of truth. A YAML front-matter block at the top of the render is read by pandoc as metadata and does not appear in the document. Mermaid diagrams (` ```mermaid ` fences) are not rendered: they land in the document as blocks of code.

Options:

- `--reference <path>`: a `.docx`, or a Word template `.dotx` or `.dotm`, typically a file in a library project. pandoc takes the styles of the reference and ignores its content. Without it, pandoc's built-in styles apply. The claude engine takes it as the template it starts from.
- `--page-size A4|Letter`: A4 when absent. Without `--reference` the script hands pandoc its own built-in reference with the page size written in. With `--reference` the page setup is the reference's own and `--page-size` is not applied. The claude engine uses A4 where no reference is given.
- `--recipe`, `-o` and `--model`: the recipe, the output path and the model of the claude engine.

The output lands next to the input with the same basename unless `-o` names a path. How the render and the publish are run is described in [Render an output](../use/render-an-output.md).

Writes: the `.docx` beside the render, or at the path of `-o`. Needs: Python 3.8 or newer; `forge_tools.py` beside it, whose header says what pandoc and the claude engine need and how each is installed (see [Install what the forge needs](../start/install.md)). The script installs nothing.

### `md2pptx.py`

Generates a PowerPoint deck from a Markdown deck definition: the designed deck through headless Claude Code, or a plain deck through pandoc.

```
python scripts/md2pptx.py <definition.md> [--engine pandoc|claude]
    [--template <file.potx>] [--recipe <recipe.md>] [-o <file.pptx>]
    [--model <model>]
```

Engines, chosen by `--engine`:

- `claude` (the default): a model does the conversion. The definition is free-form, and the recipe may carry instructions for the model (visual directions, diagrams to redraw, overflow handling). The script runs Claude Code non-interactively with the official pptx skill. Expensive, never the same twice. This is the engine of `/publish`.
- `pandoc`: deterministic, one slide per second-level heading, nothing interpreted by a model. Cheap, the same result every time, plain to look at: a deck for reading and not for showing. This is the engine of `/render`.

A template is named by path with `--template <path to a .potx or .pptx>`, typically a file in a library project. Without it, the claude engine designs the visual style itself and the pandoc engine uses pandoc's built-in one. The output lands next to the input with the same basename unless `-o` names a path. `--recipe` names the recipe the definition was rendered from, and `--model` the model of the headless run.

Writes: the `.pptx` beside the definition, or at the path of `-o`. Needs: Python 3.8 or newer; `forge_tools.py` beside it, whose header says what pandoc and the claude engine need and how each is installed (see [Install what the forge needs](../start/install.md)). The script installs nothing.

### `md2video.py`

Makes the format file of a screenplay render: a video, or the timed events its player plays in the browser. The job is described in [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

```
python scripts/md2video.py <render.md> --format video|html-player
    [--pace 4,8,16] [--date "28. 9. 2026"] [--section <name>]
    [--name <name>] [-o <file>] [--frame <seconds> <file.png>]
```

It reads a screenplay render of the genre `screenplay`: the YAML front-matter for the language, a title card, a card of what the viewer will see, scenes with the real time of day, each with a caption of two parts (Now, Why) and a fenced block of what the terminal shows, and an end card. It computes the timeline from the pace and writes one of two formats, chosen by `--format`:

- `video`: every frame painted with Pillow as a simulated terminal (1280x890) and piped into ffmpeg (H.264, 30 fps). Deterministic: the same file from the same render every time.
- `html-player`: the timeline as JSON of events for the player page of the engine, `docs/videos/index.html`, wrapped as a script in `<name>.html-player.js` so that the page can load it from a file on disk as well as from GitHub Pages. Where the output lands under the engine's `docs/videos/`, the page is written anew from `templates/html-player.html` with the folder's files listed and loaded.

Options:

- `--pace`: three reading rates in words a second: the principal's lines, Claude's answers, the lines that only report a file. The default is 4,8,16.
- `--date`: the date shown in the tab bar.
- `--section`: the section of the course the video belongs to on the player page.
- `--name`: the name the list shows in the render's language, in place of the title card's title.
- `-o`: the output path; otherwise `<name>.mp4` or `<name>.html-player.js` lands next to the input with the render's basename.
- `--frame <seconds> <file.png>`: paints one frame of the video at the given second to a PNG and stops, a check of the look without the whole render.

The pace, the date and the look come from the recipe's Format section, as arguments; the render carries none of it. `--section` and `--name` go into the data of the html-player file. The page groups the videos by section, sections and videos alike in the order of the file names. A file without them is listed under its title, after the sections.

Writes: `<name>.mp4` or `<name>.html-player.js` beside the render, or at the path of `-o`; under `docs/videos/` also the player page `index.html`; with `--frame` one PNG. Needs: Python 3.8 or newer; `forge_tools.py` beside it. For `video`: Pillow and ffmpeg on PATH. Fonts are taken from the system where they exist and Pillow's built-in font otherwise. The script installs nothing; see [Install what the forge needs](../start/install.md).

### `docs-state.py`

Computes the state of every page of the documentation from the content of its inputs and prepares the writers' tasks. Its place in the run is described in [Generate the documentation](../use/generate-the-documentation.md).

```
python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
python scripts/docs-state.py <map> --previous <path>
python scripts/docs-state.py --reports <tmp-dir>
```

Forms:

- `<map> <docs-dir> --tasks <tmp-dir>`: for every entry of the documentation map it hashes the entry's text (its `state` line excepted) together with the content of every input the entry names: a whole file, or the part of a file named after `#`, a section by its heading or an item by its ID. The generator is hashed with the inputs, the writer's definition and the contract, with their whitespace normalised. The page that exists at the entry's path carries in its front-matter the hash it was made from, `inputs-hash`. The two are compared and the entry's `state` is set in the map: `new` (no page at the path), `regenerate` (a page exists and its hash differs) or `keep` (a page exists with the same hash). A page under the docs directory that no entry names, and the page of an entry marked `remove`, are listed as `remove`. For every `new` or `regenerate` entry one task file is written to `<tmp-dir>`; it is a writer agent's whole prompt. The summary says how many tasks are of a mirrored page and how many of a derived one, so that the models of the writers are said before they are launched. An input that the disk does not have is reported and hashed as missing.
- `--date`: the date the task gives the page.
- `<map> --previous <path>`: writes the map as git last committed it to `<path>` and prints the path, or prints `none` where the map was never committed or the project is outside git. It is the previous map of a documentation run, for the planner.
- `--reports <tmp-dir>`: prints the reports of the agents of the run, the planner's first and then the writers' by name, each under its file name, and stops.

Each task holds the engine root, the page's path, the date, the version the page is made for, the hash the page is to carry, the entry verbatim, the links of the pages it links to, and the file the writer writes its report to, under `<tmp-dir>/reports/`.

The map's inputs are relative to the target's root: the engine root when the target is the engine, else the owning project's directory. The script rewrites only the `- state:` line of each entry and leaves the rest of the map byte for byte.

Writes: the `- state:` lines of the map and the task files in `<tmp-dir>`, every `*.md` there removed first, and of `<tmp-dir>/reports/` every `*.md` but the planner's; with `--previous` only the file at `<path>`; nothing with `--reports`. Needs: Python 3.8 or newer; `docs_map.py` beside it. Nothing else.

### `docs-check.py`

Checks the generated documentation against its map and the rules of a page, or scans one file for instance facts before it is quoted or published.

```
python scripts/docs-check.py <map> <docs-dir> [--fact PATTERN ...]
    [--tasks <tmp-dir>]
python scripts/docs-check.py --file <path> [--since <ref>] [--fact PATTERN ...]
```

Forms:

- `<map> <docs-dir>`: verifies the pages under the docs directory and prints every failure with its file and line:
  - every entry of the map not in state `remove` has its page, and no page lies in the docs directory that the map does not name (the index `README.md` excepted)
  - every relative link to a `.md` file resolves
  - there is no long dash (em or en) in the prose of any page; a code span and a fenced block are exempt
  - every page opens with a front-matter
  - there is no instance fact: the values of `CLAUDE.local.md` at the engine root (every word of four letters or more in a value, looked for outside URLs), any e-mail address but a placeholder at `example.*`, any absolute path of a machine, and every `--fact` pattern given
- `--file <path>`: scans one file for instance facts only, the values of `CLAUDE.local.md`, an absolute path of a machine and the `--fact` patterns. There is no map, no links, no dash and no e-mail rule. This is the scan `/render` runs on a render it has just written.
- `--since <ref>`, beside `--file`: only what is new is a failure. The file is scanned as it stands and as git has it at `<ref>`, and a hit is new where its line, its text and its rule are not among the hits at `<ref>`, as many times as it stands there. The carried hits are counted and not listed, and the exit code is 1 only for a new one. A file git did not have at `<ref>` carries nothing. A `<ref>` that is no commit is refused, exit 2. This is the scan a release stops on.
- `--tasks <tmp-dir>`: the directory `docs-state.py` wrote the writers' tasks to. The failures of each page are written at the end of its task as a paragraph that opens `Regeneration:`, so that the task names the failure for the second writer. A page whose task carries that paragraph already has failed twice: nothing is added and the page is listed as such, to be left out of the documentation. A failing page with no task, a page kept from an earlier run, is listed as well.

Exit code 0 when everything holds, 1 when anything fails. The check mends nothing: a page that fails is regenerated by the documentation command and never edited by hand. A match is reported with the line, so that a false hit is seen and the rule, not the page, is adjusted. The script carries no name, address or host of its own: the instance facts are read from `CLAUDE.local.md` at run time.

Writes: nothing, but with `--tasks` a paragraph at the end of the task file of every page that failed. Needs: Python 3.8 or newer; `docs_map.py`, `forge_repos.py` and `forge_tools.py` beside it; git on PATH for `--since`.

### `docs-index.py`

Derives the documentation index from the documentation map.

```
python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]
```

It reads the documentation map and writes `<docs-dir>/README.md`: one line per page, grouped by section in the order of the outline (start, use, about, extend, reference), each line the page's title linked to its relative path and the entry's `line` (the first sentence of its `says` where an entry has no `line`). Before the sections come the reader paths of the map's `## Paths` section, each page a link. After the sections comes a section Articles where `<docs-dir>/articles/` holds any, each file's title linked and its first paragraph as its line. The same map and the same articles give the same index. No model is involved.

The index is never edited by hand: the map is changed through the planner and this script is run again. Its front-matter names the map as its one input and carries the version of the owning project's intent beside the map. The opening paragraph is fixed text of this script. It is run by the documentation command.

Writes: `README.md` of `<docs-dir>`, the index. Needs: Python 3.8 or newer; `docs_map.py` beside it. Nothing else.

### The documentation scripts in the run

The three documentation scripts serve the documentation command described in [Generate the documentation](../use/generate-the-documentation.md). In the order of a run:

1. `docs-state.py --previous` writes the map as last committed, for the planner.
2. `docs-state.py --tasks` computes the state of every page and writes one task per page to make; the writers then write the pages.
3. `docs-check.py` checks the pages; with `--tasks` it adds the failures to the tasks of the pages that failed, for the second writer.
4. `docs-index.py` writes the index.
5. `docs-state.py --reports` prints what the agents of the run reported.

### `hook-walkthrough.py`

A UserPromptSubmit hook of the engine: repeats the one-item walkthrough rule at every prompt.

```
python scripts/hook-walkthrough.py    # no arguments; run by Claude Code at every prompt
```

Claude Code runs it on every user prompt (configured in `.claude/settings.json`) and adds its standard output to the context of that turn. It answers by printing lines:

- two lines on the walkthrough: the rule that must hold in a long conversation, the verdict line that closes every proposition included, and the pointer to the skill that holds the full shape;
- five lines of conduct: use the forge's scripts, found through their index `.claude/reference/scripts.md`, read once in a conversation before anything else is done, and git through the Bash tool alone; run the forge's skill at once wherever one covers what is asked; explain and ask before running a command of one's own; change nothing that was not agreed and approved; and that every question asking the principal to decide is a proposition closed by the verdict line.

It reads nothing, writes nothing, takes no arguments and is independent of the working directory. A hook runs in the session's current working directory, not the engine root, so `.claude/settings.json` invokes it in exec form and hands it its own path through the `${CLAUDE_PROJECT_DIR}` placeholder.

Writes: nothing. Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

### `hook-git.py`

A PreToolUse hook of the engine on the Bash and the PowerShell tool: the wall between reading git and writing it, and git kept to the Bash tool.

```
python scripts/hook-git.py            # as a hook: the tool's JSON on stdin
python scripts/hook-git.py --judge    # one command on stdin, the verdict printed
```

Claude Code runs it before every Bash and every PowerShell command Claude sends (configured in `.claude/settings.json`). It splits a Bash command at the shell's separators and judges every part that calls git. What it answers:

- deny, for a PowerShell command in which any part calls git, whatever the verb; the reason says that git runs through the Bash tool, so that the next try goes there;
- allow, for a reading verb (`status`, `log`, `diff`, `show`, `fetch` and others) with reading flags;
- ask, for the commands that finish a conflict and its step, named one by one, so that the harness puts the command to the principal and runs it on his yes: `add` without `--force` and without the interactive flags, `rebase --continue` and `rebase --abort`, `merge --continue` and `merge --abort`, `merge <branch>` with one name and no flag, and `checkout --ours` or `--theirs` on a file; an ask holds in the automatic permission mode;
- deny, for everything else, with the script of the forge to use instead where one exists: the writing verbs; a verb the script does not know, an alias among them; a reading verb with a writing flag (`branch -d`, `tag v1`, `config` with a value, `log --output`, `fetch --prune`); a global option that changes how git runs (`-c`, `--git-dir`, `--work-tree`, `--exec-path`); git inside another command (`xargs`, `sh -c`, a substitution); and a part the script cannot read.

A part that is not git is left to the harness. Overall the hook answers deny where any part is a git it refuses, ask where none is refused and one is an asking git, allow where every part is a reading git, and nothing otherwise. The reason of a deny names the rule and the door: the scripts in `scripts/` are the door to a write of git, the ask the one exception for the step of a conflict, described in [Settle a conflict](../use/settle-a-conflict.md).

It reads no file and writes nothing. The hook is for Claude's tools alone; the principal's own git from the shell is his. Its cases are in `tests/test_hook_git.py`, run with the suite.

Writes: nothing. Needs: Python 3.8 or newer on PATH as `python`. Nothing else.

### `hook-scripts.py`

A PreToolUse hook of the engine on the Bash and the PowerShell tool: the scripts that run without asking are the ones git has as committed.

```
python scripts/hook-scripts.py            # as a hook: the tool's JSON on stdin
```

The shared settings let `python scripts/*` run without a prompt, and that rule trusts whatever lies in `scripts/`, where Claude can write. Claude Code runs this hook before every Bash and every PowerShell command Claude sends. It finds every call of python whose script is given as `scripts/...` and answers ask, so that the command is put to the principal, where the script

- resolves to a place outside the engine's `scripts/` folder (`scripts/../tmp/x.py`, or `scripts/x.py` run from another folder than the engine's root), or
- is not in git as committed: a file git does not track, or one that differs from the last commit, staged or not.

Anything else is left to the harness: the hook prints nothing. A command it cannot read and that names `scripts/` is asked as well. The cost is known: a script being changed is asked at every run until it is saved. Its cases are in `tests/test_hook_scripts.py`.

Writes: nothing; it reads git (`ls-files`, `diff`) in the engine. Needs: Python 3.8 or newer on PATH as `python`; git on PATH.

### `hook-shell.py`

A PreToolUse hook of the engine on the Bash and the PowerShell tool: a shell runs a script of the forge or reads git, and never reads, searches or writes a file.

```
python scripts/hook-shell.py            # as a hook: the tool's JSON on stdin
```

Claude Code runs it before every Bash and every PowerShell command Claude sends. It splits the command into its simple commands and judges each one. What it answers:

- nothing, and the part is left to the harness and to the two hooks beside this one, for a script of the forge (`python scripts/<name>.py`), a call of git, `cd` to one folder and the tests (`python -m pytest`);
- ask, for `rm`, `rmdir`, `mv`, `cp` and `mkdir`, since no tool of the harness removes, moves or copies a file, so that the principal sees the command and it runs on his yes;
- ask, for `python tmp/<name>.py`, a file directly in the working folder, since the drawing code of a recipe's picture is written there and run by the session;
- deny, for everything else: a program that reads, lists or searches a file, or cuts or filters an output behind a pipe; one that writes a file; inline code given to an interpreter; `pandoc`, `markitdown`, `gh` and `claude`, which the forge's scripts wrap; and any program the hook does not know.

Denied whatever the program are a redirection to or from a file, a heredoc and a command substitution (`$( )` or backticks). `2>&1` and a redirection to `/dev/null` stay. A command that cannot be read is denied.

The reason of a deny names the rule and where to go instead: Read for a file, Grep and Glob for a search or a listing, Write and Edit for a write, the script of the forge that wraps a program, and for what none of them does, the principal, who may run a command of his own from the prompt.

The hook never answers allow: it says nothing, asks or denies, so that what the other two hooks answer for a script and for git stands. It answers deny where any part is refused, ask where none is refused and one is asked, and nothing otherwise. It reads no file. The hook is for Claude's tools alone. Its cases are in `tests/test_hook_shell.py`.

Writes: nothing. Needs: Python 3.8 or newer on PATH as `python`; `forge_shell.py` beside it.

## Portability

The scripts are the only platform-bound layer of the forge, and they are written to run unchanged on Linux and macOS. Nothing in them is Windows-only: paths are composed with `pathlib`, external tools (`git`, `markitdown`, `pandoc`, `claude`) are resolved from PATH and usage examples in the scripts' help are free of Windows-specific paths. The scripts need Python 3.8 or newer, run as `python scripts/<name>.py`. A system that has only `python3` gives it the name `python`.

The tests run in CI on Linux and Windows at every push. Among them are the git scripts, the ledger, the light check and the git hook's judgement; the conversions are tested for their failure without the tool alone. The per-prompt hook is a writing rule still, not a claim, until a run says otherwise. Nothing has run on macOS: for it the whole set is the writing rule alone. How to run the tests is described in [Run the tests](../use/run-the-tests.md). A script of one's own is described in [Add a script](../extend/add-a-script.md).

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

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
