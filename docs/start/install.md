---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 04d1c028727ecaa9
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

This page lists what must be on your machine before the forge runs,
and the order in which to put it there. It is for anyone installing
the forge for the first time. What the forge is, in one paragraph,
is on [What Forge of Thought is](what-it-is.md). The forge runs in
Claude Code, Anthropic's agent for the command line. Everything else
on this page serves Claude Code and the forge's scripts. The optional
tools come last: each is needed only by one command.

## When to use it

Use this page once per machine, before the first run of the forge.
The first run itself is `/setup`, described on
[Set up the forge](setup.md).

## What you do

Install git, Python and Claude Code, then clone the engine (the
forge's own repository) and start Claude Code in it:

```
git clone https://github.com/pche-broken-artist/forge-of-thought
```

## What happens

1. **Install git.** The scripts that save and read your work need
   nothing beyond git. Take git 2.36 or newer. The reason is that
   `/setup` writes your git identity per host, and that needs
   git 2.36 or newer.
   You should now see nothing of the forge yet: no sign of this step
   is recorded, and the first use of git is the clone in step 4.

2. **Install Python 3.8 or newer, on PATH as `python`.** The
   forge's scripts are Python. So are its two hooks (scripts Claude
   Code runs on its own: one at every prompt, one before every
   shell command Claude sends). `.claude/settings.json` starts both
   hooks through `python` directly, without a shell. Because no
   shell runs, a shell alias named `python` does not reach them.
   `python` must therefore be a real executable of that name.
   Where your system has only `python3`, give it that name:
   - on Debian or Ubuntu, install the package `python-is-python3`;
   - elsewhere on Linux and on macOS, make a symlink:
     `ln -s "$(command -v python3)" /usr/local/bin/python`.

   You should now see nothing of the forge yet: no sign of this step
   is recorded; the hooks first run once Claude Code is started in
   step 5.

3. **Install Claude Code.** You need a paid Claude subscription.
   Install Claude Code by one of these lines:
   - Windows: `irm https://claude.ai/install.ps1 | iex`
   - macOS and Linux: `curl -fsSL https://claude.ai/install.sh | bash`
   - with npm: `npm install -g @anthropic-ai/claude-code`

   Sign in on the first run. Usage draws from the same pool as
   Claude chat.
   You should now see Claude Code ask you to sign in when you first
   start it.

4. **Clone the engine.** The engine is the forge's repository,
   cloned from its public home,
   `https://github.com/pche-broken-artist/forge-of-thought`. Clone
   it with git; never copy its files. The reason is that the save
   script refuses an engine that is not a git repository.
   You should now see a folder `forge-of-thought` that is a git
   repository, with `CLAUDE.md` at its root.

5. **Start `claude` from the engine root.** Always start Claude Code
   in the engine's top folder. Only there do `CLAUDE.md` and
   `CLAUDE.local.md` load. `CLAUDE.md` tells Claude how the forge
   works. `CLAUDE.local.md` holds the facts of your installation and
   is made by `/setup`.
   You should now see Claude Code running in the engine root, ready
   for `/setup`.

The engine is all a user clones. The forge's own project,
`projects/forge`, is a repository of its own. No user needs it, and
nothing a user runs reads it. Only whoever develops the engine
clones it beside the engine. How that is done is on
[Make a change to the forge](../extend/how-a-change-is-made.md).

### On which systems it runs

The scripts are the one part of the forge bound to a platform. They
are written to run unchanged on Linux and macOS. The engine's tests
run in CI (GitHub's automatic run at every push) on Linux and
Windows. Among what they cover:
- the git scripts;
- the ledger (the file of a project's state, made by a script);
- the light check (the quick mechanical check of a project);
- the git hook's judgement over a command.

The conversions are tested only for their failure without the tool.
The per-prompt hook is a writing rule until a run says otherwise:
it is written to run everywhere, and no run has shown it yet.
Nothing has run on macOS. There the whole set is the writing rule
alone.

### The optional tools

Each tool below is needed only by the command named with it. Each is
found on PATH, and no script of the forge installs it: you install it
yourself, once. Every script with what it needs is on
[Scripts](../reference/scripts.md).

- **markitdown**, for the conversions of `/ingest` (Word,
  PowerPoint, PDF, Excel and more, and a web page, to Markdown):
  `pip install "markitdown[docx,pptx,pdf,xlsx,xls]"`
- **pandoc**, for the plain Word and PowerPoint files of `/render`:
  from `https://pandoc.org/installing.html` (Windows:
  `winget install JohnMacFarlane.Pandoc`; macOS:
  `brew install pandoc`; Linux: your package manager).
- **Pillow and ffmpeg**, for the video format of a screenplay
  rendered by `/render`: `pip install pillow`, and ffmpeg on PATH
  from `https://ffmpeg.org` (Windows: `winget install Gyan.FFmpeg`;
  macOS: `brew install ffmpeg`; Linux: your package manager). The
  player format, played in the browser, needs nothing beyond Python.
- **The `document-skills` plugin**, for `/publish`, unless Claude
  Code already brings the docx and pptx skills. Install it once
  from an interactive Claude Code session:
  `/plugin marketplace add anthropics/skills`, then
  `/plugin install document-skills@anthropic-agent-skills`.
- **The command-line tool of a second engine**, for a research on
  two model families (see [Research a topic](../use/research-a-topic.md)).
  The one engine the forge has is `antigravity`, and its tool is
  `agy`, at version 1.1.1 or newer. The forge asks only that the
  tool is on PATH and that you have signed in once in the tool
  itself. How it is installed and signed in is said by the tool's
  own documentation. The forge carries no key and no account.
- **GitHub's command-line tool `gh`**, on PATH and logged in. It is
  needed for:
  - the lines of the state map (what `/forge` shows of a project)
    that say what waits on GitHub and how what GitHub ran ended;
  - the reading of that result after a push;
  - `/github`, which reads an issue or a discussion and posts a
    reply.

  Without it those lines say that they could not read, and why.
  Everything else works.
- **pytest**, `python -m pip install pytest`. It is the one thing a
  contributor installs beyond `python`, to run the engine's tests
  with `/test` (see [Run the tests](../use/run-the-tests.md)). A user
  never runs the tests and installs nothing for them.

## What you have afterwards

You have git, Python as `python`, Claude Code signed in, and a clone
of the engine with Claude Code started at its root. Any optional
tool you chose is on PATH. The next step is the first run, `/setup`,
on [Set up the forge](setup.md). Any term of the forge you meet
there is explained in one line on the [Glossary](../reference/glossary.md).

## If something goes wrong

- **The save refuses the engine.** The save script refuses an engine
  that is not a git repository. The engine was copied, not cloned.
  Clone it as in step 4.
- **`python` is only an alias in your shell.** An alias does not
  reach the hooks. Because they are started without a shell. Make
  `python` a real executable as in step 2.
- **`/test` says `No module named pytest`.** The tests did not run.
  Install pytest with `python -m pip install pytest`.
- **A conversion of `/ingest` cannot find markitdown.**
  `python scripts/doc2md.py --list-tools` checks that markitdown is
  reachable. Install it with the line above, or name it with
  `--markitdown-path`.
- **A research on a second engine refuses to start.** The engine's
  script refuses where the tool is missing from PATH or below its
  version floor. Put `agy` on PATH at 1.1.1 or newer and sign in once
  in it.
- **The state map says it could not read GitHub.** Something kept
  `gh` from reading: no `gh`, no login, an origin that is not on
  GitHub, or no network. One line says so, and everything else
  works.

## A worked example

A fresh Linux machine that has only `python3`, installing the forge
into the default folder:

```
ln -s "$(command -v python3)" /usr/local/bin/python
curl -fsSL https://claude.ai/install.sh | bash
git clone https://github.com/pche-broken-artist/forge-of-thought
cd forge-of-thought
claude
```

Claude Code asks you to sign in. Then you type `/setup`.

## See also

- [What Forge of Thought is](what-it-is.md): what you are
  installing, in one paragraph.
- [Set up the forge](setup.md): the first run, `/setup`.
- [Research a topic](../use/research-a-topic.md): the research that
  uses a second engine.
- [Run the tests](../use/run-the-tests.md): the tests a contributor
  runs with `/test`.
- [Make a change to the forge](../extend/how-a-change-is-made.md):
  how whoever develops the engine clones the forge's own project
  beside it and sends a change.
- [Scripts](../reference/scripts.md): every script with what it
  needs and its options.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
