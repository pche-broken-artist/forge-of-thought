---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 5e8049fb6e909f29
inputs:
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
  - CLAUDE.md#Portability
  - CLAUDE.md#The system's own project
  - projects/forge/10-intent.md#POS.0830
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1980
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - scripts/forge-config.py
  - scripts/forge_repos.py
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

The forge is a set of files (the engine) that Claude runs inside
Claude Code, Anthropic's command-line tool. This page lists what must
be on your machine before the forge runs, in the order you need it,
and the optional tools that only some commands use. It is for anyone
installing the forge for the first time. What you are installing is
described in [What Forge of Thought is](what-it-is.md); the words of
the forge are explained in one line each in the
[Glossary](../reference/glossary.md).

## When to use it

Use it once on each machine where you want to work with the forge,
before the first setup. Come back to the optional tools of the last
step when a command tells you that one is missing.

The scripts are written to run unchanged on Linux and macOS as well as
on Windows. The engine's tests run in CI on Linux and Windows at every
push. They cover, among others, the git scripts, the ledger (the
summary of a project's state that a script makes from its documents),
the light check and the git hook's judgement of a command. The
conversions are tested only for how they fail when their tool is
missing. The per-prompt hook is a writing rule (a rule the code is
written to, not yet proved by a run) until a run says otherwise.
Nothing has run on macOS: there, the whole set is the writing rule
alone.

## The command

The one command that gives you the forge, once git, Python and Claude
Code are installed:

```
git clone https://github.com/pche-broken-artist/forge-of-thought
```

## What happens

1. **Install git.** The forge's git scripts need nothing beyond git.
   Version 2.36 or newer is needed where the first setup is to write
   your git identity per host, because that setting uses a form of
   git's configuration that 2.36 introduced.
   You should now see a git version of 2.36 or newer when you run
   `git --version`.

2. **Install Python 3.8 or newer, on PATH as a real executable named
   `python`.** The forge's scripts are Python, and so are its two
   hooks (small scripts that Claude Code runs on its own, one at every
   prompt and one before every shell command Claude sends). Claude
   Code starts both hooks as `python` directly, without a shell. A
   shell alias from `python` to `python3` therefore does not reach
   them: the name must exist as a real executable.
   - On Debian or Ubuntu, install the package `python-is-python3`.
   - Elsewhere on Linux and on macOS, make a symlink:
     `ln -s "$(command -v python3)" /usr/local/bin/python`.

   You should now see Python 3.8 or newer when you run
   `python --version`.

3. **Install Claude Code.** It needs a paid Claude subscription. Its
   usage draws from the same pool as Claude chat. Install it by one of
   these lines:
   - Windows: `irm https://claude.ai/install.ps1 | iex`
   - macOS and Linux: `curl -fsSL https://claude.ai/install.sh | bash`
   - with npm: `npm install -g @anthropic-ai/claude-code`

   Sign in when you run `claude` for the first time.
   You should now see Claude Code start and wait for your prompt.

4. **Clone the engine from its public home.** Clone it with git, by
   the command above; never copy its files into a folder. The scripts
   refuse an engine that is not a git repository.

   The engine is all you clone. The forge's own project (the forge
   developed through its own process, in `projects/forge`) is a
   repository of its own. No user needs it, and nothing a user runs
   reads it. Only whoever develops the engine clones it beside the
   engine; how is described in
   [Make a change to the forge](../extend/how-a-change-is-made.md).
   You should now see a folder `forge-of-thought` whose folder
   `projects/` holds no project.

5. **Always start `claude` from the engine root.** The engine root is
   the top folder of your clone. Started there, Claude Code loads
   `CLAUDE.md` and `CLAUDE.local.md`, the files that tell Claude how
   the forge works on this machine.
   You should now see Claude Code running in the `forge-of-thought`
   folder.

6. **Install an optional tool when you want the command that needs
   it.** None of these is needed to start. Each is found on PATH, and
   no script of the forge installs any of them.
   - **markitdown**, for the conversions of `/ingest` (Word,
     PowerPoint, PDF, Excel and web pages into Markdown):
     `pip install "markitdown[docx,pptx,pdf,xlsx,xls]"`
   - **pandoc**, for the plain Word and PowerPoint files that
     `/render` makes: install it once from
     https://pandoc.org/installing.html.
   - **Pillow and ffmpeg**, for the video format of a screenplay
     render: `pip install pillow`, and ffmpeg on PATH. The player
     format of a screenplay needs nothing beyond Python.
   - **The `document-skills` plugin**, for `/publish`, unless Claude
     Code already brings the docx and pptx skills. Install it once
     from inside Claude Code by these two commands in turn:
     `/plugin marketplace add anthropics/skills`, then
     `/plugin install document-skills@anthropic-agent-skills`.
   - **The command-line tool of a second engine**, for a research that
     asks the same questions of two model families (see
     [Research a topic](../use/research-a-topic.md)). Today this is
     `agy`, the engine named `antigravity`, at version 1.1.1 or newer;
     the forge refuses an older one. The forge asks only that the
     tool is on PATH and that you have signed in to it once, in the
     tool itself. How it is installed and signed in is described in
     the tool's own documentation. The forge carries no key and no
     account for it.
   - **GitHub's command-line tool `gh`**, on PATH and logged in. With
     it, the state map (the overview of the engine and your projects
     that `/forge` shows) says what waits on GitHub outside git and
     how what GitHub ran ended. The same tool reads that result after
     a push. `/github` uses it to read an issue or a discussion and to
     post a reply. Without it, those lines say that they could not
     read and why, and everything else works.
   - **pytest**, for a contributor only:
     `python -m pip install pytest`. It is the one thing a contributor
     installs beyond `python` to run the engine's tests through
     `/test` (see [Run the tests](../use/run-the-tests.md)). A user
     never runs the tests and installs nothing for them.

   What each script needs, one by one, is listed in
   [Scripts](../reference/scripts.md).
   You should now see the command that needed the tool run without
   saying that the tool is missing.

## What you have afterwards

A clone of the engine, Python reachable as `python`, and Claude Code
signed in and started from the engine root. The next step is the
first run of `/setup`, described in [Set up the forge](setup.md).

## If something goes wrong

- **A script says "The engine is not the top of a git repository
  (clone it, do not copy it)."** The engine was copied, not cloned.
  Clone it with `git clone` as in step 4 and work in the clone.
- **The hooks do not run, although `python3` works in your shell.**
  The name `python` exists only as an alias. Install
  `python-is-python3` or make the symlink, as in step 2.
- **A line of the forge says it could not read GitHub.** The line
  names the cause: no `gh`, no login, an origin that is not on GitHub,
  or no network. Install `gh` and log in where you want those lines;
  nothing else depends on it.
- **A research on two engines refuses the second engine.** Its tool is
  not on PATH, or its version is below the floor. Install or update it
  by its own documentation and sign in to it once.
- **`/test` says `No module named pytest`.** Install it with
  `python -m pip install pytest`.

## A worked example

One installation on Linux or macOS, as typed, with `<folder>` standing
for the folder where you keep your clones:

```
git --version
python --version
curl -fsSL https://claude.ai/install.sh | bash
cd <folder>
git clone https://github.com/pche-broken-artist/forge-of-thought
cd forge-of-thought
claude
```

Inside Claude Code, signed in, you then type `/setup`.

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
