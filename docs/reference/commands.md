---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 777772749df6617e
inputs:
  - .claude/reference/commands.md
  - .claude/skills/setup/SKILL.md
  - .claude/skills/new-project/SKILL.md
  - .claude/skills/new-artefact/SKILL.md
  - .claude/skills/new-reviewer/SKILL.md
  - .claude/skills/github/SKILL.md
  - .claude/skills/import-project/SKILL.md
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ingest/SKILL.md
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/thread/SKILL.md
  - .claude/skills/work/SKILL.md
  - .claude/skills/critique/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - .claude/skills/research/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - .claude/skills/history/SKILL.md
  - .claude/skills/check/SKILL.md
  - .claude/skills/test/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/pull/SKILL.md
  - .claude/skills/end/SKILL.md
  - .claude/skills/spinoff/SKILL.md
  - .claude/skills/migrate/SKILL.md
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
---

# Commands

This page lists every slash command of the forge with its signature,
its purpose and its arguments. It is for the user who looks a command
up, for the extender who adds one and for the evaluator who wants to
see what the forge can be asked to do. The principal is the person
whose thinking is forged; a project is one directory under
`projects/`, and `[slug]` names it.

Square brackets mark an argument that may be left out, angle brackets
one that must be given, and a bar separates alternatives. Where the
project slug is left out, Claude takes it from the context and asks
if it is ambiguous.

## The commands at a glance

| Command | Purpose | Arguments | Skill file |
|---|---|---|---|
| `/setup` | First run after cloning the engine: prepare the instance | none | `.claude/skills/setup/SKILL.md` |
| `/new-project` | Scaffold a project by kind: a thought project or a library | `<slug>` | `.claude/skills/new-project/SKILL.md` |
| `/new-artefact` | Add a new kind of artefact to the forge | `<name>` | `.claude/skills/new-artefact/SKILL.md` |
| `/new-reviewer` | Add a new reviewer to the forge | `<critic \| challenger \| check> <name>` | `.claude/skills/new-reviewer/SKILL.md` |
| `/import-project` | Bring an existing project into `projects/` | `<git-url>` | `.claude/skills/import-project/SKILL.md` |
| `/forge` | The state map of a project, or iterate one artefact | `[slug]` or `<state> [slug]` | `.claude/skills/forge/SKILL.md` |
| `/ingest` | Store, register and index external input in `sources/` | `[file \| address] [slug] [--bundle name]` | `.claude/skills/ingest/SKILL.md` |
| `/render` | Regenerate a render from its recipe | `<recipe> [slug]` | `.claude/skills/render/SKILL.md` |
| `/publish` | Make the designed file from a render, through a model | `<recipe> [slug]` | `.claude/skills/publish/SKILL.md` |
| `/document` | Generate the documentation into `docs/` | `[slug]` | `.claude/skills/document/SKILL.md` |
| `/recipe` | Compose or iterate a render recipe by genre | `[genre \| recipe] [slug]` | `.claude/skills/recipe/SKILL.md` |
| `/thread` | Work the threads of a project | `[text \| THR.NNNN] [slug]` | `.claude/skills/thread/SKILL.md` |
| `/work` | Work a work product: its specification and its file | `[name] [slug]` | `.claude/skills/work/SKILL.md` |
| `/critique` | Run a critic lens on the quality of the documents | `[lens] [artefact \| path] [slug]` | `.claude/skills/critique/SKILL.md` |
| `/challenge` | Run a challenger persona against the substance | `[persona] [artefact \| path] [slug]` | `.claude/skills/challenge/SKILL.md` |
| `/research` | Research a topic from a plan the principal confirms first | `[--quick \| --deep [--engine <name>]] <topic> [slug]` | `.claude/skills/research/SKILL.md` |
| `/ledger` | State report from the ledger | `[slug]` | `.claude/skills/ledger/SKILL.md` |
| `/history` | The history of one item | `<ID> [slug]` | `.claude/skills/history/SKILL.md` |
| `/check` | Run a check on a project or on the engine | `[check] [slug]` | `.claude/skills/check/SKILL.md` |
| `/test` | Run the engine's tests | `[pytest arguments]` | `.claude/skills/test/SKILL.md` |
| `/save` | Save one repository, or every one with changes | `[slug] [-m "message"] [-F file] [--tag name] [--quick]` | `.claude/skills/save/SKILL.md` |
| `/release` | Release one repository from `main` | `[slug] [-m "message"] [--tag name] [--auto]` | `.claude/skills/release/SKILL.md` |
| `/pull` | Look at the remote and pull a clean repository that is behind | `[slug]` | `.claude/skills/pull/SKILL.md` |
| `/github` | Take up what a visitor wrote on GitHub | `[number] [slug]` | `.claude/skills/github/SKILL.md` |
| `/end` | End a session | none | `.claude/skills/end/SKILL.md` |
| `/spinoff` | Split a group into its own project | `<project> <group> <slug>` | `.claude/skills/spinoff/SKILL.md` |
| `/migrate` | Bring a project to the shape of a release that changed the shape of files | `[slug] [--comments \| --blocker]` | `.claude/skills/migrate/SKILL.md` |
| `/man` | The forge's manual, read from its own definitions | `[command \| method \| question]` | `.claude/skills/man/SKILL.md` |
| `/manual` | Alias of `/man` | `[command \| method \| question]` | `.claude/skills/manual/SKILL.md` |

A command that writes starts on the principal's word, as every
command's page says.

## Entries

### /setup

- Signature: `/setup`
- Purpose: first run after cloning the engine; prepares the instance.
- Arguments: none.
- What it covers: it creates and fills the instance's private
  `CLAUDE.local.md` by interview, sets the session model to the forge's
  default, offers the forge's status line, the git identity per host,
  the global guard and the registration of the merge driver `ours`.
  It never overwrites. A session is one running conversation with
  Claude.

### /new-project

- Signature: `/new-project <slug>`
- Purpose: scaffold a project by kind, a thought project or a library.
- Arguments: `<slug>`, the name of the new project.
- What it covers: it creates files from the templates and never
  touches git. A thought project carries the chain; a library carries
  material only.

### /new-artefact

- Signature: `/new-artefact <name>`
- Purpose: add a new kind of artefact to the forge.
- Arguments: `<name>`, the name of the new kind.
- What it covers: its position in the forge intent, its definition
  and template, its prefixes and its reviewers.

### /new-reviewer

- Signature: `/new-reviewer <critic | challenger | check> <name>`
- Purpose: add a new reviewer to the forge.
- Arguments:
  - `critic`: a lens of the critic.
  - `challenger`: a persona of the challenger.
  - `check`: a check.
  - `<name>`: the name of the new reviewer.
- What it covers: the decision in the forge intent and the agent file
  made from the skeleton.

### /import-project

- Signature: `/import-project <git-url>`
- Purpose: bring an existing project into `projects/`.
- Arguments: `<git-url>`, the address of the repository.
- What it covers: the clone is made by `scripts/forge-clone.py`, which
  reports the commit identity git resolves.

### /forge

- Signature: `/forge [slug]` and `/forge <state> [slug]`
- Purpose: the bare form is the state map of a project; the form with
  a state iterates the target artefact through its definition.
- Arguments:
  - `[state]`: the target artefact's state; left out, the command
    gives the state map.
  - `[slug]`: the project.

### /ingest

- Signature: `/ingest [file | address] [slug] [--bundle name]`
- Purpose: store, register and index external input in `sources/`.
- Arguments:
  - `[file | address]`: a file, or a web page by its address; text
    pasted into the conversation is also taken. Bare, the command
    sweeps `sources/`.
  - `[slug]`: the project.
  - `--bundle name`: put the input into the bundle of that name.
- What it covers: it stores, asks what the input is for, catalogues,
  and does nothing more.

### /render

- Signature: `/render <recipe> [slug]`
- Purpose: regenerate a render from its recipe in `recipes/`.
- Arguments: `<recipe>`, the recipe; `[slug]`, the project.

### /publish

- Signature: `/publish <recipe> [slug]`
- Purpose: make the designed `.pptx` or `.docx` from the render of a
  recipe, through a model.
- Arguments: `<recipe>`, the recipe; `[slug]`, the project.
- What it covers: it is started by the principal only.

### /document

- Signature: `/document [slug]`
- Purpose: generate the documentation of the engine or of a project
  into `docs/`, as pages of one topic each with their index, from a
  map.
- Arguments: `[slug]`, the project; left out, the engine.

### /recipe

- Signature: `/recipe [genre | recipe] [slug]`
- Purpose: compose or iterate a render recipe by genre.
- Arguments:
  - `[genre | recipe]`: a genre starts a guided composition; bare, the
    command prints the genre roster.
  - `[slug]`: the project.

### /thread

- Signature: `/thread [text | THR.NNNN] [slug]`
- Purpose: work the threads of a project. A thread is one matter set
  aside to be taken up later.
- Arguments, three forms:
  - bare: the open threads.
  - a text: the birth of a thread.
  - an ID (`THR.NNNN`): that thread taken up.
  - `[slug]`: the project.

### /work

- Signature: `/work [name] [slug]`
- Purpose: work a work product, that is its specification and its
  file.
- Arguments:
  - `[name]`: the work product; its specification is iterated and its
    file made. Bare, the command prints the roster of the project's
    work products.
  - `[slug]`: the project.

### /critique

- Signature: `/critique [lens] [artefact | path] [slug]`
- Purpose: run a critic lens on the quality of a project's documents.
- Arguments:
  - `[lens]`: the critic lens. Bare, the command prints the lens
    roster.
  - `[artefact | path]`: the target.
  - `[slug]`: the project.

### /challenge

- Signature: `/challenge [persona] [artefact | path] [slug]`
- Purpose: run a challenger persona against the substance of any chain
  artefact.
- Arguments:
  - `[persona]`: the challenger persona. Bare, the command prints the
    persona roster.
  - `[artefact | path]`: the target.
  - `[slug]`: the project.

### /research

- Signature: `/research [--quick | --deep [--engine <name>]] <topic> [slug]`
- Purpose: research a topic from a plan the principal confirms first,
  into notes; the result is indexed.
- Arguments:
  - `--quick`: one card on the session model alone, filed as a single
    note; it takes no `--engine`.
  - `--deep`: a plan of several cards, a bundle of notes with a
    synthesis.
  - `--engine <name>`: with `--deep` only; adds a second engine beside
    the session model. The option may be repeated for a third engine.
  - `<topic>`: the topic.
  - `[slug]`: the project; it is the last token, if it names a
    directory under `projects/`.
- When neither depth is given, Claude proposes one.

### /ledger

- Signature: `/ledger [slug]`
- Purpose: report project state from the ledger. The ledger is the
  state report made from the documents each time it is read.
- Arguments: `[slug]`, the project; left out, every project.

### /history

- Signature: `/history <ID> [slug]`
- Purpose: the history of one item by its ID.
- Arguments: `<ID>`, the item; `[slug]`, the project.
- What it covers: the item's wording today, its records, the archive
  rows that mention it and every citation, gathered by a script;
  Claude adds a few sentences of its own. The command writes nothing.

### /check

- Signature: `/check [check] [slug]`
- Purpose: run a check on the conformance of a project or of the
  engine with the conventions.
- Arguments:
  - `[check]`: the check. Bare, the command prints the check roster.
  - `[slug]`: the project.

### /test

- Signature: `/test [pytest arguments]`
- Purpose: run the engine's tests.
- Arguments: any arguments of pytest, passed through; the command runs
  `python -m pytest -q` from the engine root with them.
- What it covers: it returns the sum, and a red test as pytest printed
  it. Nothing is fixed and nothing is written.

### /save

- Signature: `/save [slug] [-m "message"] [-F file] [--tag name] [--quick]`
- Purpose: save the forge to git: the light check, then commit and
  push, then how the runs on the remote ended. No renders are made.
- Arguments:
  - `[slug]`: one repository; left out, every one with changes.
  - `-m "message"`: the commit message.
  - `-F file`: the commit message read from a file; used for a message
    with a body.
  - `--tag name`: tag the commit with that name.
  - `--quick`: leave the light check out.

### /release

- Signature: `/release [slug] [-m "message"] [--tag name] [--auto]`
- Purpose: release one repository from `main`.
- Arguments:
  - `[slug]`: the repository.
  - `-m "message"`: the release message.
  - `--tag name`: the tag.
  - `--auto`: run through and stop only at a serious thing.
- What it covers: the tests, the checks settled by walkthrough, the
  documentation, the README and the release notes, then `/save` with
  the release message and the tag at an approved major. A walkthrough
  is a list of items worked one per message, each closed with a
  verdict line.

### /pull

- Signature: `/pull [slug]`
- Purpose: look at the remote and pull a clean repository that is
  behind.
- Arguments: `[slug]`, one repository; left out, every one with an
  origin.
- What it covers: after a pull of the engine, the Action required
  lines are crossed and the checks are offered.

### /github

- Signature: `/github [number] [slug]`
- Purpose: take up what a visitor wrote on GitHub.
- Arguments, two forms:
  - bare: what waits.
  - a number: that issue or discussion is read, then registered,
    threaded and answered on the principal's word.
  - `[slug]`: the project.

### /end

- Signature: `/end`
- Purpose: end a session.
- Arguments: none.
- What it covers: what lives only in the conversation, what is unsaved
  and what a shutdown would lose. The command writes nothing; every
  remedy is an offer.

### /spinoff

- Signature: `/spinoff <project> <group> <slug>`
- Purpose: spin a requirement group off into its own project.
- Arguments: `<project>`, the source project; `<group>`, the group's
  name; `<slug>`, the new project.
- What it covers: it runs only on the principal's explicit
  instruction.

### /migrate

- Signature: `/migrate [slug] [--comments | --blocker]`
- Purpose: bring a project to the shape of a release that changed the
  shape of files.
- Arguments:
  - `[slug]`: the project.
  - `--comments`: replace the skeletons' comments by the line that
    names the skeleton.
  - `--blocker`: bring a TBC's mark of blocking to the one wording.
- What it covers: a dry run first, the migration on the principal's
  word, the threads' origins judged, then `/save`.

### /man

- Signature: `/man [command | method | question]`
- Purpose: the forge's manual, read from its own definitions.
- Arguments, three forms and bare:
  - bare: the commands and the working methods.
  - a command: its purpose, arguments and roster.
  - a method: its paragraph and skill.
  - a question in free words: the way the forge has for the need.

### /manual

- Signature: `/manual [command | method | question]`
- Purpose: alias of `/man`.
- Arguments: the same three as `/man`.

## See also

- [Look up a command, or ask how to do something](../use/look-up-a-command.md): the same, printed in the session by `/man`, which also answers a need said in free words.
- [Add a command](../extend/add-a-command.md): adding a command of one's own, and how a command that writes waits for the principal's word.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
