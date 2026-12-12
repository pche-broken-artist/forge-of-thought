---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: b531bd1545bb8e51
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

The engine is the one public git repository that holds Forge of
Thought itself. Every project worked with it lives in a repository of
its own, or in none, and the engine does not know it. This page
explains how the two stand beside each other, how the forge tells a
project under git from one outside it, and why the forge's own
project is one project among the others. It is written for a user who
wants to know where his work lives, for an extender who works on the
engine, and for an evaluator who weighs the design. Every term of the
forge is given in one line in the [Glossary](../reference/glossary.md).

## What it is

The forge is split into three parts:

- the engine: one public repository, the core and nothing else;
- the forge's own project, `projects/forge`: the thinking behind the
  engine, a public repository of its own beside it;
- the user's projects: each in a repository of its own, or in none.

The engine is what a user clones. It holds the core in its root:
`CLAUDE.md` for Claude, the `README.md` for humans, `templates/`,
`scripts/`, `.claude/`, `docs/`, `tests/`, `tmp/` and the root files.
It holds no project. The files of the root, one by one, are listed
on the page [Repository layout](../reference/repository-layout.md).

Every project lives under `projects/<slug>/`. The directory
`projects/` is ignored by the engine's git. The one file of it the
engine keeps is the directory's own `README.md`. A clone of the
engine therefore has the directory and a line on what belongs in it,
and no project. A project may have any remote and any visibility its
owner gives it, or no remote, or no repository at all.

A project has a kind. A thought project carries a chain of
documents. A library (a project of kind `library`, its directory
named `lib-<name>`) carries no chain. It is shared material that
other projects cite by path, a dependency taken knowingly.

## How it works

### The picture

```
<engine root>/                 the engine: one public repository
  CLAUDE.md  README.md  ...    the core and the root files
  templates/  scripts/  .claude/  docs/  tests/  tmp/
  projects/                    ignored by the engine's git
    README.md                  the one file the engine keeps here
    forge/                     the forge's own project:
                               a repository of its own, public
    <slug>/                    a thought project: a repository of
                               its own, any remote, or none
    lib-<name>/                a library: a repository of its own
```

The engine's ignore pattern is `projects/*` with the directory's
`README.md` re-included. The engine's `.gitignore` carries no line
of any project. Each project keeps its own `.gitignore`.

### Under git, or outside git

The scripts of the forge ask one question of a project's directory:
does git name this directory as the top of a repository? Where it
does, the project is under git, and the scripts run git on it. They
do not look for a `.git` directory. They ask git, and compare the
resolved paths, so a linked directory is recognised like any other.

Where git names some other directory as the top, or none at all, the
project is a project outside git. Two shapes are of this kind:

- a directory inside someone else's repository;
- a directory under no repository.

For a project outside git the forge writes its files to disk and
runs no git on it. The repository above it, if there is one, is
asked nothing, not even what it tracks.

A project outside git comes into `projects/` by hand: a copy or a
link. The forge knows it from then on. A project in a repository
with a remote comes in by `/import-project <git-url>`; the page
[Bring in an existing project](../use/bring-in-an-existing-project.md)
shows how.

`/new-project` and the other commands that create a project make
files only. They never touch git. Running `git init` and setting a
remote are the user's own one-off act. A project that starts "not
under git" has a property, not a defect.

### The project file

Every project has a project file, `project.md`. It is written once,
when the project is created, and never by a working round. It
declares three things:

- `project`: the slug of the project;
- `kind`: `thought` or `library`;
- `language`: the language of the project's artefacts, as an ISO
  639-1 code.

The rules of a kind live in the engine. The project carries only the
marker. What else a new project is made of is shown on the page
[Start a project](../use/start-a-project.md).

### A library

Another project cites a library document by its path. Only someone
who has both repositories can read such a citation. The citation
carries no version, because a library document is maintained by its
owner and changes by design. The citing project registers it as a
dependency in its ledger (the state of a project, made by a script
from its documents whenever it is read). The page
[Share material through a library](../use/share-material-through-a-library.md)
shows how a library is used.

### The forge's own project

`projects/forge` is Forge of Thought run through its own process: its
brief, its intent, its threads, its decisions. It is one project
among the others, under git like them. Its repository is public,
under the same account as the engine, and named `forge`. Because of
that name, `/import-project` brings it into `projects/forge` without
a rename.

A user clones the engine alone. Nothing he runs reads the forge's
own project.

Whoever develops the engine clones the project beside it. This holds
for a contributor, and for the principal (the person whose thinking
is forged, here the author of the forge) on any machine. The reason
is that the author's commands read the project:

- `/check engine`;
- `/document`;
- `/release forge`;
- `/new-artefact`;
- the renders of the README, the release notes and CONTRIBUTING.

The paths `projects/forge/...` that the documentation cites are the
paths of that clone.

What stays special about this project lies in its recipes, not in
the scripts. Its root renders name an `output:` in the engine root,
so the README, the release notes and CONTRIBUTING land there. A
release of the engine therefore lands in two commits:

- one in the forge's own project, with its documents;
- one in the engine, with its derived files.

The page [Renders and recipes](renders-and-recipes.md) explains
renders and their recipes. How a contributor works with the engine
and this project side by side is the page
[Make a change to the forge](../extend/how-a-change-is-made.md).

### What `forge` names

The word `forge` names different things in two groups of commands.

- In the commands of git (`/save`, `/pull`, the branch script and
  `/release`), `forge` names the whole: the engine and the forge's
  own project beside it, where it is cloned. Each gets its own commit.
  The scripts label them `forge (engine)` and `forge (project)`. A
  tag of a release is set on both under one name, so that one release
  is one tag in both repositories.
- In the commands over documents, `forge` is the project.

### What lives where, beyond the projects

Instance facts live in `CLAUDE.local.md` at the engine root. An
instance is one installation of the forge, and its facts are who the
principal is, the language of the conversation and the handle that
signs records. The file is kept out of the repository. The forge's
behaviour lives in the engine: in `CLAUDE.md`, the commands and the
templates. It never lives in the assistant's private memory, which
Claude Code keeps per directory outside the repository. Only what is
personal to one principal is left there.

A project records no engine version. The page
[Upgrades and migration](upgrades-and-migration.md) explains why and
how a project follows the engine.

The engine is the one public place of an instance. What a project
shows in public goes out as a file into the engine, as the page
[The public folders of the engine](the-public-folders.md) explains.

## Why

### Why projects are repositories of their own

The engine and the forge's own project hold nothing sensitive and no
instance facts. Both are public. Users keep their projects wherever
they choose. They answer themselves for what those contain and where
they live, generated decks carrying corporate branding included.

A project without a repository, or with a repository and no remote,
is a legitimate shape. It is the shape of a sensitive project kept
local. The second keeps the history that renders and recipes rely
on; the first does not.

### Why a project outside git is left alone

The repository above a project outside git belongs to its owner. The
forge therefore asks it nothing and runs no git on it.

### Why the project file

The ledger is made at read time and kept out of git. Without a file
of their own, the slug, the kind and the language of a project would
have no home.

### Why the rules of a kind stay in the engine

A project's optional `CLAUDE.md` stays polish and never holds the
rules of a kind. Rules of a kind written into a project would copy
the engine into the project.

### Why a library citation is registered

A citation of a library document is a dependency taken knowingly.
Knowingly means written down where state lives. It is not to be
discovered when a render loses its template.

### Why behaviour lives in the engine and not in memory

Every instance of the forge is to behave the same. A new user is to
meet the same forge as the principal.

### Why the forge's own project is a repository of its own

The choice was a repository of its own against a filtered branch of
the engine for users. The record names what made it possible: the
ledger made at read time, and nothing on a user's path reading the
project. Beyond that, the reason for preferring it over a filtered
branch is not recorded.

The project's repository is named `forge`, so that `/import-project`
brings it in without a rename.

### The shapes rejected

- Git submodules, subtree and worktrees for relating the engine to
  its projects. They model a dependency, and this relation is not
  one.
- The engine as a template repository, or the engine copied into
  projects. Every comparable project that does so ends in manifests,
  override layers and migrations.
- A plugin as the only shape now. The reason is not recorded.
- A `local/` directory as the home of user-local files. It existed
  only to keep sensitive material out of the repository. The ignored
  `projects/` now does that. Deck templates live in a library project
  and are named by path.

## A worked example

A user clones the engine. The clone has `projects/README.md` and no
project.

He creates a project with `/new-project my-idea`. The forge writes
the files of `projects/my-idea/` and touches no git. The project file
says `project: my-idea`, `kind: thought` and the language of its
artefacts. The scripts ask git for the top of `projects/my-idea/`.
Git names the engine root, not this directory, and the engine tracks
nothing there. The project is outside git: the forge writes its files
and runs no git on it.

He then runs `git init` in `projects/my-idea/` and gives it a
private remote of his choice. Git now names `projects/my-idea/` as
the top of a repository. The project is under git, and the git
commands of the forge, such as `/save`, serve it from then on. The
engine's own repository still ignores the whole directory.

Had he instead kept `my-idea` as a folder inside another repository
of his and linked it into `projects/`, git would name that other
repository's directory as the top. The project would stay outside
git, and the forge would ask that repository nothing.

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
  a contributor works with the engine and the forge's own project
  side by side.
- [Repository layout](../reference/repository-layout.md): the layout,
  file by file.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
