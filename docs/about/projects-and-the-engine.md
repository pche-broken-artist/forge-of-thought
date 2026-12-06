---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 678e687f4f3289d8
inputs:
  - CLAUDE.md#Repository layout
  - .claude/reference/repository-layout.md
  - .claude/reference/project-layout.md
  - .claude/reference/development.md#The system's own project
  - projects/README.md
  - templates/project.md
  - projects/forge/10-intent.md#POS.0550
  - projects/forge/10-intent.md#POS.0760
  - projects/forge/10-intent.md#POS.0940
  - projects/forge/10-intent.md#POS.0950
  - projects/forge/10-intent.md#POS.0960
  - projects/forge/10-intent.md#POS.1590
  - projects/forge/10-intent.md#POS.0970
  - projects/forge/10-intent.md#POS.1020
  - projects/forge/10-intent.md#POS.1030
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#REJ.0140
  - projects/forge/10-intent.md#REJ.0150
  - projects/forge/40-solution-design.md#SOL.0500
  - projects/forge/40-solution-design.md#SOL.0510
  - projects/forge/40-solution-design.md#SOL.0930
---

# Projects and the engine

The engine is the one public repository of Forge of Thought: the core
of the forge, and no project. Every project lives in a repository of
its own that the engine does not know, and the forge's own project is
one of them. This page explains how the engine and the projects stand
to each other, how the forge tells whether a project is under git,
and why it is built this way. It is written for anyone who uses the
forge, extends it or evaluates it.

## What it is

The engine is what a user clones. Its root holds the universal core
and nothing else:

- `CLAUDE.md`: the instructions Claude reads.
- `README.md` and the other root files: for humans.
- `templates/`: the canonical skeletons.
- `scripts/`: the scripts of the forge.
- `.claude/`: the skills, the agents, the reference files and the
  settings.
- `docs/`: the documentation.
- `tests/`: the engine's tests.
- `tmp/`: the engine's working folder.
- `projects/`: the directory where the projects live.

Every file of the root, with what it is for, is listed in
[Repository layout](../reference/repository-layout.md).

A project is a directory `projects/<slug>/`. It is a git repository of
its own, with any remote and any visibility its owner gives it, or
with none. The engine's git ignores everything under `projects/` but
one file, the directory's own `README.md`. That file is kept so that a
clone of the engine has the directory and a line on what belongs in
it.

A project has a kind:

- `thought`: a project that carries a chain of documents, from a
  brief through the intent to whatever layers it needs.
- `library`: shared material used across projects, with no chain.

A library is cited by another project by path. Such a citation is a
dependency taken knowingly: only someone who has both repositories
can read the cited document, and the citation carries no version. The
citing project registers it in its ledger (the state of the project,
built from its documents whenever it is read). How a library is used
is told in
[Share material through a library](../use/share-material-through-a-library.md).
Every term of the forge is in the [Glossary](../reference/glossary.md)
in one line.

## How it works

### The diagram

The engine root, the forge's own project beside it and the other
project repositories under `projects/`:

```
<engine root>/                 the engine: one public repository
  CLAUDE.md  README.md  ...    the root files
  templates/  scripts/  .claude/  docs/  tests/  tmp/
  .gitignore                   ignores projects/* but projects/README.md
  projects/
    README.md                  the one file of projects/ the engine keeps
    forge/                     the forge's own project: a repository of its own
    <slug>/                    a thought project: a repository of its own
    lib-<name>/                a library: a repository of its own
    <other-slug>/              a project outside git: a copy or a link, no repository
```

### The project file

Every project has a project file, `project.md`. It is written once, at
the creation of the project, and never by a round of work. It declares
three things:

- `project`: the slug of the project.
- `kind`: `thought` or `library`.
- `language`: the language of the project's artefacts.

The rules of each kind live in the engine. The project carries only
the marker. What else a new project is made of is told in
[Start a project](../use/start-a-project.md).

### Under git or outside git

A project is under git when git names its directory as the top of a
repository. That is the one question the scripts ask. A project whose
top lies elsewhere is a project outside git. Such a project may be a
directory inside someone else's repository, or it may have no
repository at all.

For a project outside git, the forge writes its files to disk and runs
no git on it. The repository above it, if there is one, belongs to its
owner and is asked nothing, not even what it tracks. A project outside
git comes in by hand, as a copy or a link into `projects/`, and the
forge knows it from then on.

Making a repository and giving it a remote is the user's own one-off
act. The command that creates a project creates files only and never
touches git. A project that starts outside git is a property, not a
defect. A project with no repository, or with a repository and no
remote, is a legitimate shape (for example, a sensitive project kept
on one machine). The second keeps the history that the renders and
recipes rely on; the first does not.

A project records no engine version. How a project follows the engine
is told in [Upgrades and migration](upgrades-and-migration.md).

### Instance facts and behaviour

An instance is one installation of the forge. Its facts (who the
principal is, that is the person whose thinking is forged, and the
language the conversation runs in) live in `CLAUDE.local.md`. That
file is kept out of the engine's repository. The git identities live
in the user's own git configuration, outside the engine.

The forge's behaviour lives in the engine, never in the private memory
that Claude Code keeps per directory. A working method, a rule of a
command or a convention learnt there is written into `CLAUDE.md`, the
commands or the templates.

### The engine as the public place

The engine is the one public place of an instance. What a project
shows in public goes out as a file into the engine, while the project
itself stays wherever its sources require. Which files go out, and
where, is told in
[The public folders of the engine](the-public-folders.md).

### The forge's own project

The forge's own project, `projects/forge`, is the thinking behind the
engine: Forge of Thought run through its own process. It is one
project among the others. It is a repository of its own beside the
engine, public under the same account. Its repository is named
`forge`, so that `/import-project` brings it into `projects/forge`
without a rename. How a project is cloned into `projects/` is told in
[Bring in an existing project](../use/bring-in-an-existing-project.md).

A user clones the engine alone. Nothing a user runs reads the forge's
own project.

Whoever develops the engine clones the project beside it, because the
author's commands read it:

- `/check engine`
- `/document`
- `/release forge`
- `/new-artefact`
- the renders of the README, the release notes and CONTRIBUTING

The paths `projects/forge/...` that the documentation cites are the
paths of that clone.

What stays special about this project is in its recipes (the
versioned files a render is made from), not in the scripts. Its root
renders land in the engine root, because the `output:` of their recipe
points there. So a release of the engine lands in two commits:

- one in the forge's own project: its documents.
- one in the engine: its derived files.

How the renders work, these root renders among them, is told in
[Renders and recipes](renders-and-recipes.md).

The word `forge` means two things, depending on the command:

- In the commands of git (`/save`, `/pull`, the branch script and
  `/release`), `forge` names the whole: the engine and the project
  beside it. Each gets its own commit. A release puts a tag on both
  under one name, so that one release is one tag in both repositories.
  The scripts label the two `forge (engine)` and `forge (project)`.
- In the commands over documents, `forge` is the project.

A change of how the forge behaves that touches both repositories is
merged in both or in neither, in one sitting, with no release between
the two. How a contributor works with the two side by side is told in
[Make a change to the forge](../extend/how-a-change-is-made.md).

## Why

The engine and the forge's own project contain nothing sensitive and
no instance facts, so both are public. Users keep their projects
wherever they choose. They are themselves responsible for what those
projects contain and where they live, generated decks carrying
corporate branding included. A gitignored `projects/` keeps the
material of every project out of the engine's repository.

A project outside git is left alone because the repository above it
is its owner's. The forge asks it nothing, not even what it tracks.

The project file exists because the slug, the kind and the language
need a home in git. The ledger is made when it is read and never
enters git, so it cannot hold them.

The forge's behaviour lives in the engine so that every instance of
the forge behaves the same. A new user meets the same forge as the
principal.

The engine is the public place so that a project can stay private
while a chosen file of it is shown. The engine carries the file only.
Its recipe or specification, its render and its history stay in the
project, and whoever has the project can make the file again.

The forge's own project is a repository of its own, rather than a
filtered branch of the engine made for users. That choice became
possible once the ledger was made at read time and nothing a user runs
read the project. Any further reason for preferring it is not
recorded.

### The shapes rejected

- Git submodules, subtree and worktrees: they model a dependency, and
  the relation between the engine and a project is not one.
- The engine as a template repository, or the engine copied into each
  project: every comparable project that does so ends in manifests,
  override layers and migrations.
- A plugin as the only shape: rejected for now. The reason is not
  recorded beyond that.
- A folder `local/` for files that stay on the user's machine: it
  existed only to keep company material out of the repository, which
  the gitignored `projects/*` now does. Material shared across
  projects lives in a library and is named by path.

## A worked example

A user clones the engine. The clone has `projects/` with its
`README.md` and no project.

The user creates a project `my-project`. The forge writes its files
into `projects/my-project/` and touches no git. Until the user runs
`git init` there, the project is outside git: the forge writes its
files and runs no git on it.

The user runs `git init` in `projects/my-project/` and adds a remote
of their choice. Git now names `projects/my-project/` as the top of a
repository, so the project is under git. From then on the forge's git
commands work on it in its own repository. The engine's git never
sees it.

The user also keeps notes in a directory `team-notes/` of another
repository, and links it into `projects/team-notes/`. Git names the
top of that repository somewhere above `projects/team-notes/`, not
the directory itself. The forge treats it as a project outside git:
it writes the project's files and leaves the other repository alone.

The user never clones `forge`, the forge's own project, because
nothing they run reads it.

## See also

- [Start a project](../use/start-a-project.md): what `/new-project`
  creates for a thought project and for a library.
- [Share material through a library](../use/share-material-through-a-library.md):
  using a library.
- [Bring in an existing project](../use/bring-in-an-existing-project.md):
  cloning a project, the forge's own among them, into `projects/`.
- [Upgrades and migration](upgrades-and-migration.md): why a project
  records no engine version and how it follows the engine.
- [The public folders of the engine](the-public-folders.md): the
  public files a project sends into the engine.
- [Renders and recipes](renders-and-recipes.md): the renders, the
  root renders of the forge's own project among them.
- [Make a change to the forge](../extend/how-a-change-is-made.md): how
  a contributor works with the engine and the forge's own project side
  by side.
- [Repository layout](../reference/repository-layout.md): the layout,
  file by file.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
