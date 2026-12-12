# Developing the forge

What holds only while the forge itself is developed: the portability
of its scripts, the files of its public repository and its own
project. CLAUDE.md, The system's own project, names this file and
carries none of these rules; whoever only uses the forge needs none
of them.

## Portability
The forge runs beyond Windows; `scripts/` is the only
platform-bound layer and is written to run unchanged on Linux and macOS;
the tests run in CI at every push (POS.1960, `/test`; the matrix:
`.github/workflows/tests.yml`) and how a run ended is read after
every push and by the map (POS.2070), the conversions tested for their
failure without the
tool alone and the per-prompt hook a writing rule until a run says
otherwise: Python 3.8 or newer, run as `python scripts/<name>.py`
(`python` on PATH is the one prerequisite of the scripts; a system that
has only `python3` gives it that name), with nothing Windows-only —
paths composed with `pathlib`, external tools (`git`, `markitdown`,
`pandoc`, `claude`) resolved from PATH, usage examples in the scripts'
help free of Windows-specific paths and invocations (POS.0830). Each
script carries its help in its module docstring; what several scripts
share lives in a module beside them (`forge_repos.py`, `forge_tools.py`,
`forge_docs.py`, `docs_map.py`, `forge_check.py`), never twice.

## GitHub
What calls `git` serves any remote and belongs to the framework; what
calls `gh` serves GitHub alone and belongs here. The requests to
GitHub go through `gh` from one module, `forge_repos.py` (`gh_graphql`,
`gh_rest`, `gh_rest_send`), and are made by `forge-github.py` (the
issues, discussions and pull requests read and answered, the release
of the engine),
`forge-ci.py` and `forge-status.py` (how a run on GitHub ended, what
waits there).

Every release of the engine gets a release on GitHub, made by
`/release` step 7 through `forge-github.py release`: its tag the
release's, its body a summary written for the release and the
sections of `RELEASE-NOTES.md` since the last release, and an
announcement in the Discussions, category Announcements. Text posted
to GitHub is not hard-wrapped, since GitHub keeps a line break of a
paragraph: `forge-github.py` (`joined`) joins the lines of every
paragraph it posts, and the rule lives there alone.

Git runs through the Bash tool alone: `hook-git.py` hangs on the Bash
and the PowerShell tool (`.claude/settings.json`) and refuses git in
PowerShell, so that one shell is the same experience on every system.
A developer on Windows may take the PowerShell tool away on their own
machine, with `"deny": ["PowerShell"]` in `.claude/settings.local.json`;
the shared settings never do.

## The files of the public repository
```
SECURITY.md                # the security policy — the principal's
                           # own text, no render (POS.1920)
CODE_OF_CONDUCT.md         # the code of conduct — the Contributor
                           # Covenant 3.0 word for word, no render
                           # (POS.1920)
```

An output in the engine's `docs/videos/` is
in a public folder, served by GitHub Pages and left alone by
`/document`; so is the file a work specification sends into
`docs/articles/` by the `output:` of its `## Making` (POS.1540).

## The system's own project
`projects/forge/` is Forge of Thought itself run through its own
process, a repository of its own beside the engine, public under the
same account, cloned beside it by whoever develops the engine and
needed by no user (POS.1980): its brief, intent (design positions
POS, rejected directions REJ) with its threads (THR), decisions and
ledger; its README and release notes are the engine's, renders per
CLAUDE.md, Document chain, Renders from `projects/forge/recipes/`,
whose root renders land in the engine root by their `output:`, so a
release of the engine lands in two commits.
