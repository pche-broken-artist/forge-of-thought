---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 53d7baccc2354b5c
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
  - scripts/hook-shell.py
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
  - .claude/skills/render/SKILL.md
---

# Install what the forge needs

The forge runs on a few programs that must be on your machine before
its first run: git, Python, Claude Code and a clone of the engine (the
forge's own git repository). This page takes a newcomer through them
in the order they are needed, and then through the optional tools that
only some commands use. What you are installing is described in
[What Forge of Thought is](what-it-is.md). Terms of the forge are
explained in one line each in the [Glossary](../reference/glossary.md).

## When to use it

Use this page once, on a machine where the forge has not run yet.
The person whose thinking is forged is called the principal. On a new
machine the principal installs these programs before the first setup.

## The command

There is no single command. The steps below are typed one after the
other. The one line that brings the forge itself onto your machine is
the clone of the engine from its public home:

```
git clone https://github.com/pche-broken-artist/forge-of-thought
```

## What happens

1. **Install git.** The forge keeps every document under git. The
   scripts that save, pull and release need nothing beyond git. Take
   git version 2.36 or newer where `/setup` is to write your git
   identity per host, because that part of the setup needs a feature
   of git 2.36.

2. **Install Python 3.8 or newer, on PATH as a real executable named
   `python`.** The forge's scripts are Python, and so are its hooks.
   A hook is a script Claude Code runs by itself at set moments, such
   as at every prompt or before a command. Claude Code starts every
   hook through the command `python`, directly and without a shell in
   between. A shell alias therefore does not reach the hooks. Where
   your system has only `python3`, give it the name `python`:

   - On Debian or Ubuntu, install the package `python-is-python3`.
   - Elsewhere on Linux and on macOS, make a symlink:

     ```
     ln -s "$(command -v python3)" /usr/local/bin/python
     ```

3. **Install Claude Code.** Claude Code is Anthropic's agent for the
   command line, and the forge runs in it. It needs a paid Claude
   subscription. Install it by one of these lines:

   - Windows (a PowerShell line):

     ```
     irm https://claude.ai/install.ps1 | iex
     ```

   - macOS or Linux:

     ```
     curl -fsSL https://claude.ai/install.sh | bash
     ```

   - Or through npm:

     ```
     npm install -g @anthropic-ai/claude-code
     ```

   You should now see Claude Code ask you to sign in when you run it
   for the first time. Its usage draws from the same pool as Claude
   chat.

4. **Clone the engine from its public home.** Never copy the engine
   as a folder. The script that saves your work refuses an engine that
   is not a git repository.

   ```
   git clone https://github.com/pche-broken-artist/forge-of-thought
   ```

   The engine is all you clone. The forge's own project,
   `projects/forge`, is a repository of its own: no user needs it, and
   only whoever develops the forge clones it beside the engine, as
   [Make a change to the forge](../extend/how-a-change-is-made.md)
   describes.

5. **Always start `claude` from the engine root.** The engine root is
   the folder the clone made. `CLAUDE.md` and `CLAUDE.local.md` load
   only when Claude Code starts there.

   ```
   cd forge-of-thought
   claude
   ```

6. **Add the optional tools you need.** Each tool below is used by
   some commands only. The forge finds each one on PATH. No script of
   the forge installs any of them: you install each yourself, once.

   - **markitdown**, for the conversions of `/ingest`, which run
     through `scripts/doc2md.py`:

     ```
     pip install "markitdown[docx,pptx,pdf,xlsx,xls]"
     ```

   - **pandoc**, for the plain Word and PowerPoint files that `/render`
     makes. Install it from https://pandoc.org/installing.html. The
     install lines per system are:
     - Windows: `winget install JohnMacFarlane.Pandoc`
     - macOS: `brew install pandoc`
     - Linux: your package manager.

   - **Pillow and ffmpeg**, for the video format of a screenplay that
     `/render` makes. The player format of a screenplay needs nothing
     beyond Python. Pillow is also what draws a picture that a recipe
     asks for in the format `png`.
     - Pillow: `pip install pillow`
     - ffmpeg, on PATH (https://ffmpeg.org):
       - Windows: `winget install Gyan.FFmpeg`
       - macOS: `brew install ffmpeg`
       - Linux: your package manager.

   - **The document-skills plugin**, for `/publish`. You need it only
     where Claude Code does not already bring the docx and pptx
     skills. Install it once from an interactive Claude Code session
     (a running conversation with Claude Code at its prompt), by these
     two lines in turn:

     ```
     /plugin marketplace add anthropics/skills
     /plugin install document-skills@anthropic-agent-skills
     ```

   - **The command-line tool of a second engine**, for a research on
     two model families (see [Research a topic](../use/research-a-topic.md)).
     The one engine the forge has for it is `antigravity`, and its tool
     is `agy`, at version 1.1.1 or newer. The forge asks only that the
     tool is on PATH and that you have signed in to it once. How the
     tool is installed and signed in is described in the tool's own
     documentation. The forge carries no key and no account for it.

   - **GitHub's command-line tool `gh`**, on PATH and logged in. It is
     used for three things:
     - the lines of the state map (the overview `/forge` gives of a
       project) that say what waits on GitHub and how what GitHub ran
       ended;
     - the reading of that result after a push;
     - the command `/github`, which reads and answers an issue, a
       discussion or a pull request.

     Without `gh` those lines say that they could not read, and why.
     Everything else works.

   - **pytest**, for a contributor only. It is the one thing a
     contributor installs beyond `python` to run the engine's tests
     (see [Run the tests](../use/run-the-tests.md)). A user never runs
     the tests and installs nothing for them.

     ```
     python -m pip install pytest
     ```

   What each script needs, and its options, is listed in
   [Scripts](../reference/scripts.md).

## What you have afterwards

You have git, Python as `python`, Claude Code signed in, a clone of
the engine, and the optional tools you chose. Claude Code started from
the engine root loads `CLAUDE.md` and `CLAUDE.local.md`.

The forge's scripts are written to run unchanged on Linux and macOS.
The engine's tests run in CI (an automatic run on GitHub) on Linux and
Windows at every push. They cover, among others, the git scripts, the
ledger (the forge's table of the state of a project), the light check
and the judgement of the hook that guards git. The conversions are
tested only for how they fail when their tool is missing. The
per-prompt hook is a writing rule (written to hold, not yet shown by a
run) until a run says otherwise. Nothing has run on macOS: there the
whole set is a writing rule alone.

The next step is the first run, `/setup`, described in
[Set up the forge](setup.md).

## If something goes wrong

- **The hooks do not find Python, though `python` works in your
  shell.** A shell alias does not reach the hooks, because Claude Code
  starts them without a shell. Give Python the name `python` as a real
  executable, as step 2 shows.
- **The save of your work is refused because the engine is not a git
  repository.** The engine was copied, not cloned. Clone it from its
  public home, as step 4 shows.
- **A line of the state map says it could not read GitHub.** `gh` is
  missing, not logged in, or cannot reach GitHub. The line says why.
  Everything else works without it.
- **A research on a second engine is refused.** The engine's tool is
  missing from PATH or below its version floor (for `agy`, 1.1.1).
  Install or update it, and sign in to it once, as its own
  documentation says.
- **`/test` says the tests did not run (`No module named pytest`).**
  Install pytest with `python -m pip install pytest`. This concerns a
  contributor only.

## A worked example

A first install on Linux or macOS, in a folder of your choice
(`<your-folder>` is a placeholder), once git and Python 3.8 or newer
are installed. The symlink line is needed only where the system has
`python3` alone and is not Debian or Ubuntu:

```
ln -s "$(command -v python3)" /usr/local/bin/python
curl -fsSL https://claude.ai/install.sh | bash
cd <your-folder>
git clone https://github.com/pche-broken-artist/forge-of-thought
cd forge-of-thought
claude
```

Claude Code asks you to sign in on this first run. Then run `/setup`.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
