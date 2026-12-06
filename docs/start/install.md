---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: bea0592e35c144a5
inputs:
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#The system's own project
  - projects/forge/10-intent.md#POS.0830
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1980
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - scripts/hook-scripts.py
  - scripts/forge-config.py
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - scripts/forge-github.py
  - scripts/doc2md.py
  - scripts/forge_tools.py
  - scripts/md2video.py
  - scripts/forge-engine.py
  - .claude/skills/test/SKILL.md
  - .claude/skills/ingest/SKILL.md
  - .claude/skills/forge/SKILL.md
---

# Install what the forge needs

Installing the forge means putting a few programs on your machine,
in a set order, and cloning the engine. The engine is the repository
that holds the forge's commands, skills and scripts. This page is
for you if you are about to use Forge of Thought for the first time.
It names what must be on your machine before the forge runs, in the
order you need it, and the optional tools that single commands use.
What you are installing is described in
[What Forge of Thought is](what-it-is.md). Every term of the forge
is defined in one line in the [Glossary](../reference/glossary.md).

## When to use it

Use this page once per machine, before the first setup.

The forge runs in Claude Code, Anthropic's agent for the command
line. Claude is the model working inside it. The forge's scripts
are written to run unchanged on Linux and macOS as well as on
Windows. What has actually been run is narrower:

- The engine's tests run in CI (automatic runs on the public home at
  every push) on Linux and Windows. They cover the git scripts, the
  ledger (the state of a project, built from its documents), the
  light check and the judgement of the git hook, among others.
- The conversions are tested only for how they fail when their tool
  is missing.
- The per-prompt hook is a writing rule until a run says otherwise.
  A writing rule here means the code is written to run there, but no
  run has shown it yet.
- Nothing has run on macOS. There, the whole set is the writing rule
  alone.

## The command

The one line that brings the forge onto your machine, once git,
Python and Claude Code are in place:

```
git clone https://github.com/pche-broken-artist/forge-of-thought
```

## What happens

### 1. Install git

Install git. Version 2.36 or newer is needed where `/setup` is to
write the identity per host. The scripts that write git need nothing
beyond git.

You should now see git answer in a terminal, ready for the clone of
step 4.

### 2. Install Python as `python`

Install Python 3.8 or newer. It must be on PATH as a real executable
named `python`, not only `python3`.

The scripts and the hooks are Python. A hook is a script Claude Code
runs on its own at set moments: one at every prompt, two before
every command Claude sends to a shell. The settings start every hook
through `python` directly, without a shell. Because of that, a shell
alias named `python` does not reach them.

Where your system has only `python3`, give it the name `python`:

- On Debian or Ubuntu: install the package `python-is-python3`.
- Elsewhere on Linux and on macOS: make a symlink.

  ```
  ln -s "$(command -v python3)" /usr/local/bin/python
  ```

You should now see `python`, under that very name, start Python 3.8
or newer in a terminal.

### 3. Install Claude Code

Claude Code needs a paid Claude subscription. Its usage draws from
the same pool as Claude chat. Install it by one of these lines:

- Windows:

  ```
  irm https://claude.ai/install.ps1 | iex
  ```

- macOS or Linux:

  ```
  curl -fsSL https://claude.ai/install.sh | bash
  ```

- Anywhere with npm:

  ```
  npm install -g @anthropic-ai/claude-code
  ```

You should now see Claude Code ask you to sign in on its first run.

### 4. Clone the engine

Clone the engine from its public home with the command above. Clone
it, never copy it. The save script refuses an engine that is not a
git repository.

The engine is all you clone. The forge's own project,
`projects/forge`, is a repository of its own. No user needs it, and
nothing a user runs reads it. Only whoever develops the forge clones
it beside the engine, as
[Make a change to the forge](../extend/how-a-change-is-made.md)
describes.

You should now see a folder `forge-of-thought` holding the engine,
with a folder `projects/` that holds a line on what belongs in it
and no project.

### 5. Start Claude Code from the engine root

Always start `claude` from the engine root, the folder the clone
made. Only there do `CLAUDE.md` and `CLAUDE.local.md` load.

You should now see Claude Code running in the engine's folder.

### 6. Add the optional tools you need

Each of these tools is used by one command or one format only.
Every tool is found on PATH, and no script installs any of them. Add
one when you need what it serves.

| Tool | What it serves | How it is installed |
|---|---|---|
| markitdown | The conversions of `/ingest` (Word, PowerPoint, PDF, Excel and web pages to Markdown) | `pip install "markitdown[docx,pptx,pdf,xlsx,xls]"` |
| pandoc | The plain Word and PowerPoint files of `/render` | From https://pandoc.org/installing.html (Windows: `winget install JohnMacFarlane.Pandoc`; macOS: `brew install pandoc`; Linux: your package manager) |
| Pillow | The video format of a screenplay render | `pip install pillow` |
| ffmpeg | The video format of a screenplay render, beside Pillow | From https://ffmpeg.org (Windows: `winget install Gyan.FFmpeg`; macOS: `brew install ffmpeg`; Linux: your package manager) |
| document-skills plugin | `/publish`, the designed Word and PowerPoint files | From an interactive Claude Code session, once: `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills` |
| `agy` | A research on two model families | The tool's own documentation |
| `gh` | What waits on GitHub, how GitHub's runs ended, and `/github` | Not given by the forge |

Some of these need a word more:

- **The player format of a screenplay** needs nothing beyond Python.
  Only the video format needs Pillow and ffmpeg.
- **The document-skills plugin** is not needed where Claude Code
  already brings the docx and pptx skills.
- **The second engine.** A research on two model families sends the
  same work to a model of another family through that engine's own
  command-line tool, as [Research a topic](../use/research-a-topic.md)
  describes. The one engine the forge has a row for is
  `antigravity`, and its tool is `agy`, at version 1.1.1 or newer.
  The forge asks only that the tool is on PATH and signed in once.
  How it is installed and signed in is described in the tool's own
  documentation. The forge carries no key and no account for it.
- **`gh`**, GitHub's command-line tool, must be on PATH and logged
  in. It serves three things:
  - the lines of the state map (the overview `/forge` gives) that say
    what waits on GitHub and how what GitHub ran ended;
  - the reading of that result after a push;
  - `/github`, which reads and answers an issue or a discussion.

  Without `gh` those lines say that they could not read and why. Everything
  else works.

What each script needs is listed in [Scripts](../reference/scripts.md).

You should now see each command that uses a tool find it. Where a
tool is missing, the command that needs it fails naming the tool and
how it is installed. For markitdown, `python scripts/doc2md.py
--list-tools` checks that it is reachable.

### 7. Only for a contributor: pytest

A user never runs the engine's tests and installs nothing for them.
A contributor who runs them installs one thing beyond `python`:

```
python -m pip install pytest
```

How the tests are run is described in
[Run the tests](../use/run-the-tests.md).

You should now see `/test` report the sum of the tests as pytest
prints it.

## What you have afterwards

You have git, Python as `python` and Claude Code on your machine,
the engine cloned, and Claude Code started from its root. You have
the optional tools you chose. The next step is the first run,
`/setup`, described in [Set up the forge](setup.md).

## If something goes wrong

- **A hook does not run although `python3` works.** The hooks are
  started through `python` without a shell, so an alias does not
  reach them. Give `python3` the name `python` as step 2 shows.
- **The save script refuses the engine.** The engine was copied, not
  cloned. Clone it as step 4 shows.
- **`CLAUDE.md` is not followed.** Claude Code was started outside
  the engine root. Start `claude` from the engine root.
- **A conversion stops.** markitdown is not on PATH. Install it with
  the line of step 6. Then `python scripts/doc2md.py --list-tools`
  checks that it is reachable.
- **A research on two model families refuses to run.** `agy` is not
  on PATH or is older than 1.1.1. Install or update it by its own
  documentation and sign in once.
- **The GitHub lines of the state map say they could not read.** `gh`
  is missing, not logged in, the origin is not on GitHub, or there
  is no network. The line says which. Everything else works.
- **`/test` says `No module named pytest`.** The tests did not run.
  Install pytest with `python -m pip install pytest`.

## A worked example

One install on Linux or macOS where only `python3` is present, typed
in order. `<folder>` stands for the folder name you choose for the
engine.

```
ln -s "$(command -v python3)" /usr/local/bin/python
curl -fsSL https://claude.ai/install.sh | bash
git clone https://github.com/pche-broken-artist/forge-of-thought <folder>
cd <folder>
claude
```

Claude Code asks you to sign in on this first run. Inside it, type
`/setup` as [Set up the forge](setup.md) describes.

## See also

- [What Forge of Thought is](what-it-is.md): what you are installing,
  in one paragraph.
- [Set up the forge](setup.md): the first run, `/setup`.
- [Research a topic](../use/research-a-topic.md): the research that
  uses a second engine.
- [Run the tests](../use/run-the-tests.md): the tests a contributor
  runs with `/test`.
- [Make a change to the forge](../extend/how-a-change-is-made.md): how
  whoever develops the engine clones the forge's own project beside it
  and sends a change.
- [Scripts](../reference/scripts.md): every script with what it needs
  and its options.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
