---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: a8624e8addc3db3b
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
  - CLAUDE.md#Portability
  - projects/forge/10-intent.md#POS.0830
---

# Scripts

The scripts are the programs in `scripts/` that do the mechanical work
of the forge: git writes, conversions, the ledger, the checks and the
documentation run. This page lists every script with its synopsis, its
options and forms, and what it needs installed, for the person who runs
one and for the person who writes one.

A script is run as `python scripts/<name>.py`. The index of the
scripts (`.claude/reference/scripts.md`) is made from their headers by
`python scripts/forge-scripts.py --write` and never edited by hand.
`python scripts/forge-scripts.py <name>` prints one script's whole
header without running it. Where an entry below names a command that
runs a script, the script's own header names it.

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

The modules the scripts share are imported and never run:

- `docs_map.py`: the one reader of the documentation map, shared by the
  three `docs-` scripts.
- `forge_check.py`: a finding and its report in the shape of the check
  contract, shared by the mechanical checks.
- `forge_docs.py`: the readers of the documents of a project (the
  front-matter, the records of a history, the tables of a ledger, the
  entries of a resource index and the threads).
- `forge_repos.py`: what the git scripts share (the engine root, the
  list of repositories to visit, running git, the state against an
  origin, what waits on GitHub and how its runs ended).
- `forge_tools.py`: what the conversion scripts share (finding a tool on
  PATH, running it, the console set to UTF-8 and the parser whose
  `--help` prints a script's header).

## What holds for several scripts

- Every script that takes a project takes it by its slug or by the path
  of its directory.
- In the git scripts the word `forge` names the whole: the engine and
  the forge's own project, where it is cloned beside it.
- Every script carries its help in its header, and `--help` prints it.
- Where an entry says "Writes", the line is the first of the header's
  section "WHAT IT DOES".

## The scripts

### `doc2md.py`

**What it does.** Converts documents or a web page to Markdown through
markitdown. Each document becomes `<name>.md` beside it, or in the
directory `-o` names. An existing `.md` is skipped unless `--force` is
given. A name collision within one run gets `_1`, `_2` and so on.

**Synopsis.**

```
python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>]
    [--name <name>] [--recurse] [--force] [--as-list]
    [--markitdown-path <exe>] [--dry-run] [--list-tools]
```

**Forms.** The inputs can be mixed and repeated:

- a single file name
- a glob such as `"*.pdf"`
- a list file: plain text, one path or glob per line, `#` or `;`
  starts a comment, relative paths resolved against the list file's
  own directory
- a directory, with `--recurse`
- a web address, `http` or `https`: that one page is downloaded into
  the engine's `tmp/` and converted like a file; no link on it is
  followed; `--name` gives the downloaded file, and so the `.md`, its
  name, for a single address only; without it the name is the last
  part of the address

**Options.**

- `--suffix <text>` inserts the text before the `.md` extension.
- `--dry-run` lists what would be converted and writes nothing.
- `--list-tools` checks that markitdown is reachable and exits.

**Formats.** Converted: `.pdf`, `.docx`, `.docm`, `.pptx`, `.pptm`,
`.xlsx`, `.xlsm`, `.xls`, `.epub`, `.html`, `.htm`, `.csv`, `.json`,
`.xml` and `.msg`. The legacy binary `.doc`, `.ppt`, `.rtf`, `.odt`,
`.odp` and `.ods` are reported as unsupported: resave them as `.docx`,
`.pptx` or `.xlsx` first.

**Writes.** `<name>.md` beside each document, or in the directory of
`-o`; a web page it downloads, into the engine's `tmp/`. Nothing with
`--dry-run` or `--list-tools`.

**Needs.** Python 3.8 or newer and markitdown, resolved from PATH or
named by `--markitdown-path`. The script never installs anything; the
install line is `pip install "markitdown[docx,pptx,pdf,xlsx,xls]"`.
See [Install what the forge needs](../start/install.md) and
[Register a source](../use/register-a-source.md).

### `docs-check.py`

**What it does.** Checks the generated documentation against its map
and the rules of a page, or scans one file for instance facts.

**Synopsis.**

```
python scripts/docs-check.py <map> <docs-dir> [--fact PATTERN ...]
python scripts/docs-check.py --file <path> [--fact PATTERN ...]
```

**Forms.**

- With a map and a directory it prints every failure with its file and
  line:
  - every entry of the map not in state `remove` has its page, and no
    page lies in the directory that the map does not name (the index
    `README.md` excepted)
  - every relative link to a `.md` file resolves
  - no long dash in the prose of a page (a code span and a fenced
    block are exempt)
  - every page opens with a front-matter
  - no instance fact: the values of `CLAUDE.local.md` at the engine
    root (every word of four letters or more in a value, looked for
    outside URLs), any e-mail address but a placeholder at
    `example.*`, any absolute path of a machine, and every `--fact`
    pattern given
- With `--file <path>` one file is scanned for instance facts only:
  the values of `CLAUDE.local.md`, an absolute path of a machine and
  the `--fact` patterns. No map, no links, no dash and no e-mail rule.
  This is the one-file scan that `/render` runs on a render it has just
  written, and a render may carry an address its recipe fixes.

**Exit codes.** 0 when everything holds, 1 when anything fails.

**Writes.** Nothing. The check mends nothing: a page that fails is
regenerated by the documentation command.

**Needs.** Python 3.8 or newer; `docs_map.py` beside it. See
[Generate the documentation](../use/generate-the-documentation.md) and
[Render an output](../use/render-an-output.md).

### `docs-index.py`

**What it does.** Derives the documentation index from the
documentation map: it writes `README.md` of the documentation
directory, one line per page. The pages are grouped by section in the
order start, use, about, extend, reference; each line is the page's
title linked to its relative path, with the entry's `line` (the first
sentence of its `says` where an entry has no `line`). Before the
sections stand the reader paths of the map's `## Paths` section. After
the sections stands a section Articles where `articles/` of the
documentation directory holds any: each file's title linked, with its
first paragraph as its line. The same map and the same articles give
the same index; no model is involved. The index is never edited by
hand.

**Synopsis.**

```
python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]
```

**Writes.** `README.md` of the documentation directory.

**Needs.** Python 3.8 or newer; `docs_map.py` beside it. It is run by
the documentation command: see
[Generate the documentation](../use/generate-the-documentation.md).

### `docs-state.py`

**What it does.** Computes the state of every page of the
documentation from the content of its inputs and prepares the writers'
tasks. For every entry of the map it hashes the entry's text (its
`state` line excepted) together with the content of every input the
entry names: a whole file, or the part of a file named after `#` (a
section by its heading, an item by its ID), hashed as that part. The
generator is hashed with the inputs, that is the writer's definition
and the contract, each with its whitespace normalised. The page at the
entry's path carries the hash it was made from as `inputs-hash` in its
front-matter; the two are compared and the entry's `state` is set in
the map:

- `new`: no page at the path
- `regenerate`: a page exists and its hash differs
- `keep`: a page exists with the same hash

A page under the documentation directory that no entry names, and the
page of an entry the planner marked `remove`, are listed as `remove`
(the index `README.md` excepted). For every `new` or `regenerate`
entry one task file is written: the engine root, the page's path, the
date, the version the page is made for, the hash the page is to carry,
the entry verbatim and the links of the pages it links to. An input
that the map names and the disk does not have is reported and hashed
as missing.

**Synopsis.**

```
python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
python scripts/docs-state.py <map> --previous <path>
```

**Forms.** With `--previous <path>` it writes the map as git last
committed it to `<path>` and prints the path, or prints `none` where
the map was never committed or the project is outside git.

**Writes.** The `- state:` lines of the map and the task files in
`<tmp-dir>`, every `*.md` there removed first; with `--previous` only
the file at `<path>`.

**Needs.** Python 3.8 or newer; `docs_map.py` beside it. It serves the
run of the documentation command: see
[Generate the documentation](../use/generate-the-documentation.md).

### `forge-branch.py`

**What it does.** Switches one repository to a branch, creating it
from the current state where it does not exist, or reports the branch
it is on. `main` switches back. Without a branch name it reports the
current branch and lists the branches the repository has.

**Synopsis.**

```
python scripts/forge-branch.py <slug | path> [branch]
```

**Forms.** The repository is named by its slug or path; `forge`
switches both repositories together, the engine and the forge's own
project. There is no bare form. Unsaved changes stop the switch: save
first with `forge-save.py`. Merging, deleting and pushing branches stay
with git: a new branch reaches the remote by the first save made on it.

**Writes.** Git of one repository where a branch is named: the branch
made where missing and checked out. Nothing where it only reports.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it.

### `forge-check.py`

**What it does.** Runs the mechanical clauses of a check as a program
instead of a model. It runs the clauses of one check's lens that are a
comparison of files and prints a report in the shape of the check
contract: the verdict line, the findings ranked by severity, each with
where it stands (file and line, relative to the project), the rule with
its owner and one fix, marked "immediate fix:" where it is pure
bookkeeping. No ID is given; the command that files the report numbers
it. A section "Left to reading" closes the report and names the clauses
of the lens that the script does not verify.

**Synopsis.**

```
python scripts/forge-check.py light <slug | path> [--out PATH]
```

**Forms.** `light <slug>` runs the bookkeeping clauses of the light
check on one project. With `--out PATH` the report is written to that
file instead of printed, its directory made where missing.

**Exit codes.** 0 always; the report is the result.

**Writes.** Nothing; with `--out` the report, to that file.

**Needs.** Python 3.8 or newer; git on PATH (the ledger asks it about a
closed thread); `forge_check.py`, `forge_docs.py`, `forge_repos.py`,
`forge_tools.py` and `forge-ledger.py` beside it; the templates.

### `forge-ci.py`

**What it does.** Says how what GitHub ran on the head of a
repository's origin ended. It fetches nothing: it takes the commit the
origin's branch stands at as git last saw it and reads through gh how
what GitHub ran on it ended: passing, failing, running or none. A
failed job is named with its workflow and the step it stopped at, and
below it stands what says why. Everything GitHub ran on the commit is
read, a deployment as much as a test.

**Synopsis.**

```
python scripts/forge-ci.py [slug | path] [--wait] [--limit <minutes>]
```

**Forms and options.**

- Bare, it reads the engine and every project that is a repository.
- With a slug or a path it reads that one.
- `--wait` asks again every quarter of a minute until no job is
  running, then says how they ended. A repository that carries
  workflows and shows no job yet is waited for as well, for two
  minutes.
- `--limit <minutes>` ends the waiting after that many minutes, 20
  where not given, with the word that jobs still run.

**Exit codes.** It ends green whatever the jobs did, because a state
said is no failure of the report. Whatever keeps it from reading (no
gh, no login, no network, an origin that is not on GitHub) is one line
saying so. A repository without an origin, without an upstream or with
nothing run on its head is said in a line and passed.

**Command.** The header names the reading after a push, in `/save` and
`/release`.

**Writes.** Nothing.

**Needs.** Python 3.8 or newer; git on PATH; gh on PATH and logged in;
`forge_repos.py` and `forge_tools.py` beside it.

### `forge-cite.py`

**What it does.** Checks that every web address a research note cites
opens, or measures how far the notes of two engines are independent.

**Synopsis.**

```
python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20]
    [--out <report.md>]
python scripts/forge-cite.py --independence <bundle-dir>
```

**Forms.**

- With a note or a bundle directory it collects every `http` and
  `https` address with the entry it stands in, opens each once (GET,
  redirects followed, the time limit per address) and classifies it:
  - `ok`: 2xx
  - `dead`: 404 or 410, the page is gone or never existed
  - `unverifiable`: 401, 403, 429, a timeout or a network error
  - `mismatch`: an arXiv abstract page whose title shares too few words
    with the note's entry
  It prints one line per address and a count.
- With `--independence <bundle-dir>`, for every card of a bundle that
  has a note from more than one engine, it prints the addresses the
  notes share and the sentences they have in common, as counts, and a
  verdict. The sentences counted are the longer ones, over sixty
  characters. No network is touched.

**Options.**

- `--timeout` is the time limit per address.
- `--out <report.md>` writes the same report as Markdown to that file.

**Exit codes.** 0 when nothing is dead or mismatched, 1 otherwise, 2 on
a usage error.

**What it does not do.** It does not judge content, does not open
paywalls and does not check a quote against its page. Nothing is
written into the note.

**Writes.** Nothing; with `--out` the report, to that file.

**Needs.** Python 3.8 or newer; the network, except for
`--independence`; `forge_tools.py` beside it. See
[Research a topic](../use/research-a-topic.md).

### `forge-clone.py`

**What it does.** Clones an existing project's repository into
`projects/<repository name>`. The directory name falls out of the
address, and an existing directory is never overwritten. The script
sets no commit identity and carries no identity and no address.

**Synopsis.**

```
python scripts/forge-clone.py <url>
```

**Forms.** Afterwards it reports facts:

- the origin and the last commit
- the commit identity git resolves for the fresh clone; where git
  resolves none, it prints a hint: run `/setup`, or
  `python scripts/forge-config.py --identity <host> <name> <email>`,
  or set a local identity; saving commits nothing until then
- the project file: its kind and language, or what a project without
  the file is. A project with neither file nor ledger was not
  scaffolded by the forge, which is a fact and no defect.

**Writes.** A new directory under `projects/`, the clone of the
repository.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it.

### `forge-config.py`

**What it does.** Shows or sets the global git configuration the forge
needs, always through `git config --global`, so that it lands in the
file git itself reads. A key that already carries the value asked is
reported and left. A key that carries another value is reported and
left as well, never overwritten, unless `--replace` is given for an
identity. Values are compared as git stores them.

**Synopsis.**

```
python scripts/forge-config.py
python scripts/forge-config.py --register [--zdiff3]
python scripts/forge-config.py --guard [--unset-identity]
python scripts/forge-config.py --identity <host> <name> <email> [--replace]
```

**Forms.**

- Bare: shows what is there (the file git reads, the registration of
  the merge driver ours, the guard, a global identity and the per-host
  identity stanzas) and changes nothing.
- `--register`: writes the merge driver ours and the settings it
  needs, once per place: `merge.ours.driver true`,
  `merge.renormalize true`, `rebase.backend merge` and
  `rerere.enabled true`. `--zdiff3` adds `merge.conflictStyle zdiff3`.
- `--guard`: writes `user.useConfigOnly true`. It bites only once no
  global `user.name` or `user.email` is left; `--unset-identity`
  removes them.
- `--identity <host> <name> <email>`: writes the two stanzas of one
  host (`includeIf` on the `https` and on the `git@` form of the
  remote address), each with `path = .gitconfig-<host>`, a path
  relative to the global file; then the identity file beside it with
  `[user]` name and email, where it is missing. A stanza that carries
  another path and an identity file that carries another name or
  e-mail are reported and left; `--replace` rewrites them.

**Writes.** The global git configuration and, with `--identity`, the
identity file beside it. Nothing when run bare.

**Needs.** Python 3.8 or newer; git 2.36 or newer on PATH;
`forge_repos.py` and `forge_tools.py` beside it. The header names
`/setup` as where the reason for the guard is kept.

### `forge-engine.py`

**What it does.** Runs one packet on a model of another family and
brings its answer back as a note. The login is the user's, made once
outside the forge in the engine's own tool; the forge carries no key,
account or configuration.

**Synopsis.**

```
python scripts/forge-engine.py <engine> --packet <dir> --out <file>
    [--model <word>] [--effort low|medium|high|xhigh|max]
    [--timeout <seconds>] [--schema <file.json>] [--allow-all]
    [--sandbox] [--no-profile] [--prompt <text>]
```

**The engine table.** `ENGINES` holds one row per engine: here the row
`antigravity`, whose tool is `agy`. A new engine is a row and its pair
in `COMMANDS`. The header names codex, claude and copilot as rows to
add when wanted.

**What happens.**

1. It finds the engine's tool on PATH and checks its version against
   the floor (antigravity: 1.1.1); below it the script refuses.
2. It reads the packet folder, which must hold `packet.md`, the whole
   context of the run. The engine runs with that folder as its
   workspace, under the project's `tmp/`, never the engine root.
3. It gives the engine a profile of its own for the run, in
   `<run>/.home/`: a copy of the user's settings with permissions
   added. Reading web addresses is allowed. Shell commands, file
   writes and file reads are denied for every entry of the engine root
   but `tmp/`, and for the folder `hold/` of the run. The engine is
   started with `HOME` and `USERPROFILE` pointing at that profile. The
   user's global settings are not touched.
4. It records a fingerprint of every file in the packet folder (the
   envelopes and logs of earlier runs left out), runs the engine once,
   non-interactively, and compares the folder afterwards. A run that
   changed or added anything in it is refused and nothing is filed.
5. It reads the envelope: `status` must say success and `response`
   must be non-empty. The envelope is saved beside the packet as
   `envelope.json`; the run folder is kept.
6. It writes the answer to `--out` as a note, with `engine`, `model`,
   `usage`, `run` and `status: immutable` put into its front-matter.
   The caller files and indexes the note.

**Flags.**

- `--model <word>` names the model; the word is recorded in the note,
  else "engine default".
- `--effort low|medium|high|xhigh|max` sets the effort.
- `--timeout <seconds>` limits the run, 1800 by default; it is passed
  to the engine where it has a flag and enforced here a minute later.
- `--schema <file.json>` is a JSON schema the engine must shape its
  final answer by; off by default.
- `--allow-all` passes the engine's flag that approves every tool call;
  it is needed where the engine's web tools would otherwise wait for a
  permission nobody can give in a headless run.
- `--sandbox` passes the engine's sandbox flag where it has one.
- `--no-profile` runs the engine under the user's own settings, with no
  per-run profile: a trial, never a research.
- `--prompt <text>` is the one sentence the engine is started with;
  by default it reads `packet.md` in the workspace and does what it
  says.

**Exit codes.** 0 when the note is written. 1 for a refusal with the
reason on stderr: the tool missing, the version below the floor, a
packet without `packet.md`, the folder changed by the run, the envelope
unreadable or the answer empty. The engine's own non-zero exit is
reported with its stderr.

**Writes.** The note at `--out`; the envelope of the run into the
packet folder; the engine's profile, `.home/`, into the folder above
it.

**Needs.** Python 3.8 or newer; the engine's own tool on PATH at or
above the floor (antigravity: `agy`), with the login made once in it;
`forge_tools.py` beside it. See
[Research a topic](../use/research-a-topic.md) and
[Add an engine](../extend/add-an-engine.md).

### `forge-github.py`

**What it does.** Reads one issue or discussion of a repository on
GitHub with its comments, or posts one reply to it; nothing else on
GitHub. The repository is the one the origin of the engine names, or
with `--project` the origin of that project. The script carries no
address and takes none, so it reaches no repository but one cloned
here. GitHub is asked through gh.

**Synopsis.**

```
python scripts/forge-github.py read <number> [--project <slug | path>]
    [-o <file>]
python scripts/forge-github.py reply <number> -F <file>
    [--project <slug | path>] [--dry-run]
```

**Forms.**

- `read` finds what carries the number, a discussion or an issue, and
  prints it as Markdown in the shape of a source file: a heading with
  the kind, the number and the title; the source, the author, the day
  opened and, for a discussion, its category; the state at download
  with the count of comments and the day; the text as its author wrote
  it; every comment under `## Comment by <login>, <day> <time> UTC`,
  a reply under `### Reply by ...` after it. With `-o` it writes that
  to a new file and refuses one that exists. Every comment is read,
  page by page; where a comment carries more replies than one request
  returns, the script refuses and writes nothing.
- `reply` posts the text of the file `-F` names, as it stands, as one
  comment on that issue or discussion, under the login gh carries, and
  prints the address of the comment. A reply cannot be taken back in
  silence, so Claude posts one only on the principal's word (the
  principal is whoever's thinking is being forged). `--dry-run` prints
  where the text would go, under which login, and the text, and posts
  nothing.

**What it refuses.** It exits 1 with the reason and writes or posts
nothing for:

- a project that does not exist
- an origin that is not on GitHub
- a number that is neither an issue nor a discussion there, a pull
  request among them
- whatever kept gh from answering, in gh's own words
- a file of `-o` that exists or whose directory does not
- a file of `-F` that does not exist, is not UTF-8 or is empty

It edits nothing, closes nothing and deletes nothing.

**Writes.** With `read -o` one new file; with `reply` one comment on
GitHub. Nothing with `read` alone or with `--dry-run`.

**Needs.** Python 3.8 or newer; git on PATH; gh on PATH and logged in;
`forge_repos.py` and `forge_tools.py` beside it. See
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).

### `forge-history.py`

**What it does.** Gathers the history of one item of a project, by its
ID, from the history logs, their archives and the places that cite it,
and prints it as one timeline. No model is involved. A short form such
as `pos580` is read as `POS.0580`. `forge` as the project is the
engine's own project. It prints three parts:

1. Today: the file that holds the item and its wording.
2. Timeline: one line per event, oldest first, each with its version,
   its date where the log has one and what happened: `born`,
   `changed`, `closed`, `removed` or `approved` from the records of
   the project's history logs; `mentioned by <ID>` from the records of
   other items that name it; `archive` from the rows of the history
   archives that mention it. A record's reason follows its line; its
   Action and its Was follow as marked lines, Was shortened to its
   first sentences unless `--full` is given.
3. Cited today: every other place in the project that names the ID, as
   file and line and the line, shortened.

An ID with no item and no record is said so. The pages of `docs/`, the
map, the renders, the resources and `tmp/` are never searched.

**Synopsis.**

```
python scripts/forge-history.py <ID> <slug | path> [--full]
```

**Options.** `--full` prints every Was in full.

**Command.** The history command prints it for one item: see
[Read the history of an item](../use/read-the-history-of-an-item.md).

**Writes.** Nothing.

**Needs.** Python 3.8 or newer; `forge_repos.py` and `docs_map.py`
beside it.

### `forge-ledger.py`

**What it does.** Makes the ledger of a project at read time from its
documents. The ledger is the file `ledger.md` that states the state of
a project; it is built, never written by hand, and kept out of git. The
script reads the kinds of document that carry state (the project file,
the artefacts' headers, the history logs, the decisions, the index of
the sources, the research notes, the reviews and the challenges, the
provenance of the renders and of the documentation index, the
published companions, the work specifications, the threads and the
ledger archive) and builds the ledger in the shape of the ledger
template. An unparsable file is a line `unparsed: <file>:<line>` in the
header, never a crash.

**Synopsis.**

```
python scripts/forge-ledger.py <slug | path> [--out PATH]
```

**Forms.** Without `--out` it writes `ledger.md` of the project, on a
project of the current shape whose ledger is out of git's index. With
`--out PATH` it writes that file in its place; this is the dry run of a
real project, going to `tmp/`. On a project of the shape before the
migration, and where the ledger is tracked by git, the script prints to
standard output or to `--out` and never writes `ledger.md`. The slug
`forge` is the engine's own project. The exit code is 0.

**Writes.** `ledger.md` of the project, or the file of `--out` in its
place; nothing where `ledger.md` is hand-kept or tracked by git.

**Needs.** Python 3.8 or newer; git on PATH; `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it; the ledger template.

### `forge-migrate.py`

**What it does.** Brings one project to the shape today's engine
reads. It is a dry run unless `--apply` is given, and `--undo` takes
the last apply back. The shape is a set of marks, one per step, never
an engine version in the project:

- the project file exists
- no header of an artefact, a specification, a recipe, an index or the
  map carries a field that changes with a round
- `threads/` exists, or the project has no threads file
- `.gitattributes` exists
- `ledger.md` is out of git's index

The dry run prints the marks and, for every step still missing, what it
would change. `--apply` runs the missing steps, each verifying its own
mark afterwards. A library takes the steps that do not concern threads.

**Synopsis.**

```
python scripts/forge-migrate.py <slug | path>            # dry run
python scripts/forge-migrate.py <slug | path> --apply    # perform
python scripts/forge-migrate.py <slug | path> --undo     # take back
python scripts/forge-migrate.py <slug | path> --comments [--apply]
python scripts/forge-migrate.py <slug | path> --blocker [--apply]
```

**Forms.**

- Bare: the dry run.
- `--apply`: performs the missing steps. It commits nothing; saving
  follows.
- `--undo`: takes back the last `--apply` from the script's own
  manifest in the engine's `tmp/`: changed and deleted tracked files
  are restored from the index, created files removed, the ledger put
  back into the index and the `.gitignore` line taken out.
- `--comments`: a step of its own, run on the owner's word and never a
  condition of a write. In every file made from a template that is not
  immutable, the skeleton's comment is replaced by the one line that
  names the skeleton; a file without the comment gets the line where
  the skeleton has it. A recipe whose genre the file does not tell is
  printed and left. Closed threads, archives, research and sources are
  not read. Dry without `--apply`.
- `--blocker`: a step of its own of the same kind. In the documents of
  the chain and the Markdown files of the work folder, a TBC that says
  whether it blocks in the wording before is brought to the one mark in
  its brackets, `blocker: X`. An item that cannot be brought over
  safely is printed and left for the hand. Histories, sources,
  research, reviews and threads are not read. Dry without `--apply`.

**What it refuses.** The author of every record it writes is the
handle of the instance file; without it the script refuses. Where the
project is a repository of its own, `--apply` refuses:

- a working tree with unsaved changes to tracked files
- a branch behind or diverged from its origin
- an origin that could not be reached
- any branch but `main`

**A project outside git.** It gets none of these refusals, because the
forge runs no git on it. The way back is the backup its user takes
before `--apply`, `--undo` refuses there, and a run that stops midway
is finished by running it again, the marks being the memory.

**Writes.** Nothing in a dry run. With `--apply` the files of the
project its steps change, git's index for `ledger.md` and the manifest
in the engine's `tmp/`; with `--undo` it restores them from git.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` and
`forge_tools.py` beside it; the templates for the project file, the
thread and the git attributes. See
[Migrate a project](../use/migrate-a-project.md).

### `forge-pull.py`

**What it does.** Pulls the latest Forge from its remotes, the engine
(its upgrade channel) and every project that has an origin,
fast-forward only. Without arguments it pulls the engine, then every
project that is a repository with an origin. With a slug or a path it
pulls that one repository; `forge` means the engine and the forge's own
project beside it.

**Synopsis.**

```
python scripts/forge-pull.py [slug | path]
```

**What it refuses.**

- A repository with unsaved changes is not touched: it is reported and
  skipped (bare) or refused (slug).
- A project without a repository or without an origin is reported and
  skipped.
- A repository whose history has diverged from its origin is refused
  and nothing is pulled. The command `/pull` offers what to do then.
  The script never merges on its own.

**The look before the pull.** It looks first, by the state of the
repository against its origin, and names a failure by what it was. An
origin that could not be reached is said as "unreachable", with git's
own reason, and left: the others are pulled as if it were not there,
and the run ends with an error naming every repository it could not
reach. A branch the origin does not have ("no upstream") has nothing to
pull and is no error. "Diverged" is said only of histories that
diverged.

**After a pull** it prints where the repository moved from and to
(before and after, a hash and a subject) and the subjects of the
commits between, so that the releases crossed can be read off and
their Action required lines looked up in `RELEASE-NOTES.md`.

**Writes.** Git and the working tree of every repository it pulls,
fast-forward only.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it.

### `forge-record.py`

**What it does.** Appends one record to a history companion, or one
decision to a project's `decisions.md`, at the end of the file and
nowhere else. No model, no git. The histories and the decisions are
append-only; this script is the way such a write is made, so that the
end of the file is found by a program. See
[Versioning and history](../about/versioning-and-history.md).

**Synopsis.**

```
python scripts/forge-record.py history <project> <document>
    --subject <subject> --kind <kind> [--reason <text>]
    [--action <text>] [--was <text>] [--instance <path>] [--dry-run]
python scripts/forge-record.py decision <project>
    --title <line> --decision <text> --reason <text>
    [--verdict "<ID> rejected"]... [--instance <path>] [--dry-run]
```

**Forms.**

- `history` takes the versioned document by its path inside the
  project and writes to its companion beside it,
  `<file>.history.md`, which must exist. The record is one line:
  `- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <action> | Was: <was>`.
  The date is today; the version is the one the document's header
  carries now; the author is the handle of the instance file.
  `--action` is what the reader must do after the change.
- `decision` writes the next decision of the project's sequence, ten
  above the highest, in the shape of the decisions template, with the
  decision and the reason wrapped at 72 columns.

**Options.**

- `--instance <path>` names the instance file the author is read from,
  in place of `CLAUDE.local.md` at the engine root.
- `--dry-run` prints what would be written and writes nothing.

**What it refuses.** It exits 1 with the reason printed and the file
untouched for:

- a project, a document or a companion that does not exist
- a kind outside `created`, `changed`, `closed`, `removed`, `approved`
- a record other than `created` without a reason, and a `created`
  record with one
- a line break in any field
- ` | `, `Action: ` or `Was: ` inside the subject, the kind, the reason
  or the action (`Was` comes last and may carry them); paragraphs of
  `Was` are divided by `<br>`
- an instance file that gives no author: the script names `/setup` and
  never guesses the handle

The line endings of the file are kept, and a file that does not end in
a line break gets one first. After the write it reads the last record
back and refuses if it is not the one it wrote.

**Writes.** One record at the end of a history companion, or one
decision at the end of `decisions.md`. Nothing with `--dry-run`.

**Needs.** Python 3.8 or newer; `forge_docs.py`, `forge_repos.py` and
`forge_tools.py` beside it; the instance file, for the author.

### `forge-report.py`

**What it does.** Gives a reviewer's report its unique name, renaming
the file in place. The command that files a report writes it under its
date, kind and name, `YYYY-MM-DD-<kind>-<name>.md`, and then calls this
script with the file's path. The script takes the local time to the
minute and the first four hex characters of the SHA-256 of the file's
bytes, renames the file to `YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md` and
prints the new path. Nothing else is read or written. No model, no git.

**Synopsis.**

```
python scripts/forge-report.py <path>
```

**What it refuses.** Exit 1 with the reason printed for:

- a path that is not a file
- a name that already carries the tail `-HHMM-<hash>`
- a name that ends in a run number (`-2.md`)
- a target name that exists

It changes no name but the one it was given.

**Command.** The header names `/critique`, `/challenge` and `/check` as
the commands that file a report and call it.

**Writes.** The name of the one file given, renamed in place.

**Needs.** Python 3.8 or newer. Nothing else.

### `forge-save.py`

**What it does.** Saves the Forge to git: commit and push, the engine
and every project that is a repository of its own. Without arguments it
visits the engine and every such project and gives each one with
changes its own commit. With a slug or a path it saves that one
repository only. With `forge` it saves the engine and the forge's own
project where it is cloned beside it, each its own commit, with one
message for both. A project directory without a repository is skipped
with a note (bare) or refused (slug); a directory the engine tracks is
the engine's and passed over.

**Synopsis.**

```
python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]
```

**The message.** It is a subject and, after a blank line, a body.

- `-m` gives it on the command line.
- `-F` reads it whole from a file, which is the way a message with a
  body reaches the script in one short command.
- Both at once are refused.
- Given neither, the script makes one: `save N file(s)`, with the files
  in the body, one to a line.

After the commit it prints the subject alone.

**The push.** Per repository: stage everything, commit, then push where
an origin is configured.

- The remote changes are integrated first, by rebase, only where the
  remote's branch has moved on as well, that is where the histories
  diverged.
- A branch that is merely ahead is pushed as it stands, so that a merge
  made by hand keeps its merge commit and nothing of the other side is
  replayed.
- A clean repository that is ahead of its upstream is pushed the same
  way.
- A branch with no upstream yet reaches the remote with its first
  commit.
- Without an origin the commit is kept locally and reported.

**A conflict.** A rebase that conflicts is left standing, with the
commit made and nothing lost. The script prints the files in conflict
and the step that follows; then this script again pushes the clean
repository that is ahead. See
[Settle a conflict](../use/settle-a-conflict.md). A repository with a
rebase or a merge already in progress is refused before anything is
staged, so that conflict markers are never committed.

**Tags.** `--tag <name>` needs one repository, so a slug is required.
The commit is tagged and the tag pushed with it; when there is nothing
to commit, the current HEAD is tagged. With `forge` the tag goes on
both repositories under one name, so that one release is one tag in
both. An existing tag is refused.

The script never sets an identity or a remote and never initialises a
repository. It never uses `git add -f` and never `git clean`.

**Writes.** Git of the engine and of the projects: every change
committed, a tag where asked, the commits rebased onto the origin and
pushed.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it.

### `forge-scripts.py`

**What it does.** Lists the forge's scripts, each with what it is for,
writes the list as their index page, prints the header of one and says
which headers are out of shape. It reads the scripts' text and runs
none of them and imports none. No model, no git, no network.

**Synopsis.**

```
python scripts/forge-scripts.py
python scripts/forge-scripts.py <name>
python scripts/forge-scripts.py --write [<file>]
```

**Forms.**

- Bare: reads every `*.py` beside itself and prints the commands, one
  entry each with the name and the first sentence of its header; then
  the shared modules, by name alone. A file is a command when it has a
  main guard. The listing is whole at every run and takes no word to
  search by.
- With a name (`forge-save` or `forge-save.py`): prints that script's
  whole header without running it. A hook, which takes no `--help`, is
  read the same way.
- With `--write`: writes the index, one row per command with its name
  and the first sentence of its header, and the modules by name, to
  `.claude/reference/scripts.md` or the file named, its directory made
  where missing. Where a header cannot be read nothing is written.

**The shape of a header.** Below the listing the script names every
command whose header is out of shape, with what is wrong. A header
opens `<name>.py - <what it is for>` and carries SYNOPSIS, WHAT IT
DOES, WHAT IT NEEDS and EXAMPLES under those names and in that order,
EXAMPLES last and any further section between them. WHAT IT DOES opens
with the line `Writes:`, what the script writes or `nothing`. Every
option the script gives its parser by `add_argument` stands in the
SYNOPSIS. The parser is made by `forge_tools.parser`, so that `--help`
prints the header. Whether a first sentence names every job of its
script, and whether a `Writes:` line is true, no program can say.

**Exit codes.** 0; 1 where a file has no header or cannot be read as
Python, where a header is out of shape and where no script carries the
name given; 2 on a usage error.

**Writes.** Nothing; with `--write` the index of the scripts.

**Needs.** Python 3.8 or newer; `forge_docs.py` and `forge_tools.py`
beside it. See [Add a script](../extend/add-a-script.md).

### `forge-status.py`

**What it does.** Reports the git state of the engine and every
project. First it reports the global configuration file git actually
reads and the registration of the merge driver ours in it: "ok", or the
keys that are missing. Then, for the engine and each project, or for
the one repository a slug or path names (`forge` means the engine and
the forge's own project beside it), it reports:

- unsaved changes, or "clean"
- the branch it is on and the last commit
- the origin, or "no origin" or "not under git"
- a rebase or merge in progress, with the count of files in conflict
- a `user.name` or `user.email` set in the repository itself, reported
  as a fact: it wins over the per-host identity, and the forge never
  sets it

**Synopsis.**

```
python scripts/forge-status.py [slug | path] [--remote]
```

**Options.** With `--remote` it also fetches each repository's origin
and reports:

- the branch against it: "up to date", "behind N", "ahead N" or
  "diverged (ahead N, behind M)"; "no upstream" where the origin was
  reached and has no such branch; "unreachable", with git's own reason,
  where the origin could not be reached. The script goes on to the next
  repository and ends green.
- the `github:` lines, under the `remote:` line, of what waits on
  GitHub outside git, read through gh: the open pull requests, the open
  issues and the discussions nobody of the repository has answered,
  one line each. Whatever keeps it from reading (no gh, an origin that
  is not GitHub, no login, no network) is one line saying so.
- the `ci:` lines, where GitHub ran anything on the commit the origin's
  branch stands at, saying how it ended (passing, failing or running),
  a failed job with its workflow, the step it stopped at and what says
  why. An open pull request's line ends with the state of its own.

Without the flag the script touches no network. The fetch changes
nothing in the working tree. The waiting for a run that has just begun
belongs to `forge-ci.py`.

**Writes.** Nothing; with `--remote` git's record of each origin, by a
fetch, the working tree untouched.

**Needs.** Python 3.8 or newer; git on PATH; `forge_repos.py` beside
it; gh on PATH and logged in for the `github:` line, and without it the
line says so.

### `forge-statusline.py`

**What it does.** Prints the forge's status line for Claude Code, or
switches it on or off in a user's own settings. Claude Code runs it at
every refresh with the session's JSON on standard input and shows what
it prints, two lines:

1. Where the session is: the project last named in `/forge` or
   `/thread` and the session's name; the thread taken up with
   `/thread <ID>` while it is open, else the count of the project's
   open threads with the high and the blocking among them; the model
   and its effort, the context, the prompt cache and the rate limits.
2. What is unsaved: the engine with its last tag and the commits since,
   the forge's own project where it is cloned, and the other projects
   that have changes, commits not pushed or commits not pulled.

It reads only: no network, no write but its cache files in the system
temp directory. A change of the transcript's shape, which is Claude
Code's own, leaves the project out and never the line.

**Synopsis.**

```
python scripts/forge-statusline.py
python scripts/forge-statusline.py --on [--replace] [--settings <file>]
python scripts/forge-statusline.py --off [--settings <file>]
```

**Forms and options.**

- Bare: the status line itself.
- `--on`: switches it on in the user's own settings, the engine's
  `.claude/settings.local.json` unless `--settings` names another file.
- `--replace`: a status line of the user's own is never replaced
  without it.
- `--off`: removes the forge's status line only.
- `--settings <file>`: the settings file to change.

The header names `/setup` as the command that offers it, and never in
the shared settings.

**Writes.** Its cache files in the system temp directory; with `--on`
or `--off` the status line in the user's settings file.

**Needs.** Python 3.8 or newer; git on PATH; `forge_docs.py`,
`forge_repos.py` and `forge_tools.py` beside it. See
[Switch on the status line](../use/switch-on-the-status-line.md).

### `hook-git.py`

**What it does.** A hook (a script that Claude Code runs on its own at
a fixed moment) on the Bash tool, run before every Bash command Claude
sends: the wall between reading git and writing it. It reads the
command from the hook's JSON on standard input, splits it at the
shell's separators and judges every part that calls git:

- a reading verb with reading flags: allow
- the commands that finish a conflict and its step, named one by one:
  ask, so that Claude Code puts the command to the principal and runs
  it on a yes. They are `add` without `--force` and without the
  interactive flags, `rebase --continue` and `rebase --abort`,
  `merge --continue` and `merge --abort`, `merge <branch>` with one
  name and no flag, and `checkout --ours` or `--theirs` on a file.
- everything else: deny, with the script of the forge to use instead
  where one exists. Denied are the writing verbs, a verb the script
  does not know, a reading verb with a writing flag, a global option
  that changes how git runs, git inside another command and a part the
  script cannot read.

A part that is not git is left to Claude Code. The hook answers deny
where any part is a git it refuses, ask where none is refused and one
is an asking git, allow where every part is a reading git, and nothing
otherwise. The reason of a deny names the rule and the door: the
scripts in `scripts/` are the door to a write of git, the ask the one
exception for the step of a conflict. The hook is for Claude's tools
alone; the principal's own git from the shell is his.

**Synopsis.**

```
python scripts/hook-git.py            # as a hook: the tool's JSON on stdin
python scripts/hook-git.py --judge    # one command on stdin, the verdict printed
```

**Forms.** `--judge` reads one command on standard input and prints the
verdict. Its cases, every command with the verdict expected of it, are
a test of the suite.

**Writes.** Nothing.

**Needs.** Python 3.8 or newer on PATH as `python`. Nothing else.

### `hook-walkthrough.py`

**What it does.** A hook that Claude Code runs on every prompt of the
principal; what it prints is added to the context of that turn. It
prints two lines on the walkthrough (the rule that every proposition
is closed by the verdict line, and the pointer to the skill that holds
the full shape) and then lines of conduct. Among them is the line that
points at the index of the scripts, `.claude/reference/scripts.md`, to
be read once in a conversation before anything else is done, and names
`python scripts/forge-scripts.py <name>` for the whole header of one.
The other lines say to run the forge's skill where one covers what is
asked, to explain and ask before running a command of one's own, to
change nothing that was not agreed, and that every question that asks
the principal to decide is a proposition closed by the verdict line.

It reads nothing, writes nothing and takes no arguments. It is
independent of the working directory.

**Synopsis.**

```
python scripts/hook-walkthrough.py    # no arguments; run by Claude Code at every prompt
```

**Writes.** Nothing.

**Needs.** Python 3.8 or newer on PATH as `python`. Nothing else.

### `md2docx.py`

**What it does.** Converts a Markdown render into a Word document. The
Markdown render stays the source of truth. Two engines, chosen by
`--engine`:

- `pandoc` (the default): the conversion is deterministic and nothing
  is interpreted by a model. It is the engine of `/render`.
- `claude`: a model does the conversion, run through headless Claude
  Code (`claude -p`) with the official docx skill, the recipe's Format
  section giving it its instructions. It is expensive and never the
  same twice. It is the engine of `/publish`.

The rest describes the pandoc engine. A YAML front-matter block at the
top of the render is read as metadata and does not appear in the
document. Mermaid diagrams are not rendered: they land in the document
as blocks of code. The output lands next to the input with the same
basename unless `-o` names a path.

**Synopsis.**

```
python scripts/md2docx.py <render.md> [--engine pandoc|claude]
    [--reference <styles.docx>] [--page-size A4|Letter]
    [--recipe <recipe.md>] [-o <file.docx>] [--model <model>]
```

**Options.**

- `--reference <path>` is a `.docx`, or a Word template `.dotx` or
  `.dotm`, whose styles are taken and whose content is ignored. The
  claude engine takes it as the template it starts from.
- `--page-size A4|Letter` is A4 when absent. Without `--reference` the
  script hands pandoc its own built-in reference with the page size
  written in. With `--reference` the page setup is the reference
  document's own and `--page-size` is not applied.
- `--recipe <recipe.md>` is the recipe the render was made from; the
  claude engine reads its Format section.
- `--model <model>` names the model of the claude engine.
- `-o <file.docx>` names the output path.

**Writes.** The `.docx` beside the render, or at the path of `-o`.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need and how each is installed.
The script installs nothing. See
[Render an output](../use/render-an-output.md).

### `md2pptx.py`

**What it does.** Generates a PowerPoint deck from a Markdown deck
definition. Two engines, chosen by `--engine`:

- `claude` (the default): a model does the conversion, run through
  headless Claude Code (`claude -p`) with the official pptx skill. The
  recipe may carry instructions for the model. It is expensive and
  never the same twice. It is the engine of `/publish`.
- `pandoc`: the conversion is deterministic, one slide per second-level
  heading, nothing interpreted by a model. It is a deck for reading,
  not for showing. It is the engine of `/render`.

The output lands next to the input with the same basename unless `-o`
names a path.

**Synopsis.**

```
python scripts/md2pptx.py <definition.md> [--engine pandoc|claude]
    [--template <file.potx>] [--recipe <recipe.md>] [-o <file.pptx>]
    [--model <model>]
```

**Options.**

- `--template <path>` is a `.potx` or `.pptx` file, typically kept in a
  library project. Without it the claude engine designs the visual
  style itself and the pandoc engine uses pandoc's built-in one.
- `--recipe <recipe.md>` is the recipe the definition was rendered
  from; the claude engine reads its Format section.
- `--model <model>` names the model of the claude engine; the default
  is `opus`.
- `-o <file.pptx>` names the output path.

**Writes.** The `.pptx` beside the definition, or at the path of `-o`.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it, whose header
says what pandoc and the claude engine need and how each is installed.
The script installs nothing. See
[Render an output](../use/render-an-output.md).

### `md2video.py`

**What it does.** Makes the format file of a screenplay render. It
reads a render of the genre `screenplay`: the front-matter for the
language, a title card, a card of what the viewer will see, scenes with
the real time of day, each with a caption of two parts (Now, Why) and a
fenced block of what the terminal shows, and an end card. It computes
the timeline from the pace and writes one of two formats, chosen by
`--format`:

- `video`: every frame painted with Pillow as a simulated terminal
  (1280x890) and piped into ffmpeg (H.264, 30 fps). The same file comes
  from the same render every time.
- `html-player`: the timeline as JSON of events for the player page of
  the engine, `docs/videos/index.html`, wrapped as a script
  (`forgeVideo({...})` in `<name>.html-player.js`) so that the page can
  load it from a file on disk as well as from GitHub Pages.

Where the output lands under the engine's `docs/videos/`, the player
page `index.html` is written anew from its template with the folder's
files listed and loaded.

**Synopsis.**

```
python scripts/md2video.py <render.md> --format video|html-player
    [--pace 4,8,16] [--date "28. 9. 2026"] [--section <name>]
    [--name <name>] [-o <file>] [--frame <seconds> <file.png>]
```

**Options.**

- `--pace` is three reading rates in words a second: the principal's
  lines, Claude's answers, and the lines that only report a file. The
  default is `4,8,16`.
- `--date` is the date shown in the tab bar.
- `--section <name>` names the section of the course the video belongs
  to; `--name <name>` is the name the list shows, in the render's
  language, in place of the title card's title. Both go into the
  html-player file's data. The page groups the videos by section,
  sections and videos alike in the order of the file names. A file
  without them is listed under its title, after the sections.
- `-o <file>` names the output path; without it the output lands next
  to the input with the render's basename, `<name>.mp4` or
  `<name>.html-player.js`.
- `--frame <seconds> <file.png>` paints one frame of the video at the
  given second to a PNG and stops: a check of the look without the
  whole render.

The pace, the date and the look come from the recipe's Format section,
as arguments; the render carries none of it.

**Writes.** `<name>.mp4` or `<name>.html-player.js` beside the render,
or at the path of `-o`; under `docs/videos/` also the player page
`index.html`; with `--frame` one PNG.

**Needs.** Python 3.8 or newer; `forge_tools.py` beside it. For
`video`: Pillow and ffmpeg on PATH. Fonts are taken from the system
where they exist, and Pillow's built-in font otherwise. The script
installs nothing. See
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

## Portability

The scripts are the only layer of the forge that is bound to a
platform, and they are written to run unchanged on Linux and macOS:
paths are composed with `pathlib`, and external tools (`git`,
`markitdown`, `pandoc`, `claude`) are resolved from PATH. Python 3.8 or
newer is the one prerequisite, run as `python scripts/<name>.py`; a
system that has only `python3` gives it that name.

The tests run in CI at every push on Linux and Windows: see
[Run the tests](../use/run-the-tests.md). The git scripts, the ledger,
the light check and the git hook's judgement are among what they run.
The conversions are tested for their failure without the tool alone.
The per-prompt hook, `hook-walkthrough.py`, is a writing rule and
nothing more until a run says otherwise.

Nothing has run on macOS: for it the whole set is the writing rule
alone.

## See also

- [Install what the forge needs](../start/install.md): installing what
  the scripts need.
- [Generate the documentation](../use/generate-the-documentation.md):
  the run the documentation scripts serve.
- [Render an output](../use/render-an-output.md): the render that runs
  the conversions and the one-file scan.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md):
  the job `md2video.py` serves.
- [Read the history of an item](../use/read-the-history-of-an-item.md):
  the command behind the history script.
- [Migrate a project](../use/migrate-a-project.md): the command behind
  the migration script.
- [Settle a conflict](../use/settle-a-conflict.md): the step the save
  script leaves standing.
- [Research a topic](../use/research-a-topic.md): the command behind
  the engine and the citation scripts.
- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md):
  the command behind the GitHub script.
- [Switch on the status line](../use/switch-on-the-status-line.md): the
  status line and how it is switched on.
- [Run the tests](../use/run-the-tests.md): the tests the scripts are
  changed with.
- [Versioning and history](../about/versioning-and-history.md): why a
  record is appended by a script and never by an edit.
- [Add a script](../extend/add-a-script.md): writing a script of one's
  own, its header and its row in the index.
- [Add an engine](../extend/add-an-engine.md): adding a row to the
  engine table.
- [Register a source](../use/register-a-source.md): the command behind
  the conversion of a file or a web page.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
