# Scripts

The scripts of the forge, each with what it is for, the first sentence
of its header. The page is made from the headers by
`python scripts/forge-scripts.py --write` and never edited by hand.
A script is run as `python scripts/<name>`; its whole header, the
synopsis and what it does, is printed by
`python scripts/forge-scripts.py <name>`.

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
| `forge-clone.py` | bring an existing project into the Forge - clone its repository into projects/, or list the repositories the GitHub account reaches |
| `forge-config.py` | show or set the global git configuration the forge needs, through git alone: the registration of the merge driver ours, the guard against a guessed identity, and the identity per git server |
| `forge-engine.py` | run one packet on a model of another family and bring its answer back as a note |
| `forge-github.py` | read one issue, discussion or pull request of a repository on GitHub with its comments, post one reply to it, or make the GitHub release of a tag with its announcement; nothing else on GitHub |
| `forge-history.py` | the history of one item of a project, by its ID, gathered from the history logs, their archives and the places that cite it, printed as one timeline |
| `forge-ledger.py` | make the ledger of a project at read time from its documents (SOL.0680 of the forge solution design; POS.1600 to POS.1640) |
| `forge-migrate.py` | bring one project to the shape today's engine reads, a dry run unless --apply and taken back by --undo; --comments and --blocker are two later steps of the same kind, for the templates' comments and for the blocking mark of a TBC |
| `forge-prerequisites.py` | say what the forge needs of this machine and what of it is there: each tool with what it serves, found with its version and path or missing with what does not work without it; run by /setup, and whenever a tool is in doubt or the user asks what is installed |
| `forge-pull.py` | pull the latest Forge from its remotes - the engine (its upgrade channel) and every project that has an origin |
| `forge-record.py` | append one record to a history companion, or one decision to a project's decisions.md, at the end of the file and nowhere else |
| `forge-report.py` | give a reviewer's report its unique name, renaming the file in place, and take the path of this machine out of its text |
| `forge-save.py` | save the Forge to git: commit and push - the engine and every project that is a repository of its own |
| `forge-scripts.py` | list the forge's scripts, each with what it is for, write the list as their index page, print the header of one, and say which headers are out of shape: the way to a script when a job is at hand (POS.2100, SOL.1050) |
| `forge-status.py` | report the git state of the engine and every project: unsaved changes, the branch, the last commit; with --remote also the state against the origin, what waits on GitHub and how its runs ended |
| `forge-statusline.py` | print the forge's status line for Claude Code, or switch it on or off in a user's own settings (POS.2090) |
| `hook-git.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: the wall between reading git and writing it, and git kept to the Bash tool (POS.0550, POS.1200, SOL.0520) |
| `hook-scripts.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: the scripts that run without asking are the ones git has as committed |
| `hook-shell.py` | PreToolUse hook of the engine on the Bash and the PowerShell tool: a shell runs a script of the forge or reads git, and never reads, searches or writes a file (POS.2220, THR.0400) |
| `hook-walkthrough.py` | UserPromptSubmit hook of the engine: repeats the one-item walkthrough rule at every prompt (POS.1170) |
| `md2docx.py` | convert a Markdown render into a Word document: the plain document with pandoc, or the designed one through headless Claude Code |
| `md2pptx.py` | generate a PowerPoint deck from a Markdown deck definition: the designed deck through headless Claude Code, or a plain deck through pandoc |
| `md2video.py` | make the format file of a screenplay render: a video, or the timed events its player plays in the browser |

Modules the commands share, imported and never run: `docs_map.py`,
`forge_check.py`, `forge_docs.py`, `forge_repos.py`, `forge_shell.py`,
`forge_tools.py`.
