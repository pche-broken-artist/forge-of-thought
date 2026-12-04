---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 92d9a9b1894d89e2
inputs:
  - CLAUDE.md#Repository layout
  - .claude/reference/repository-layout.md
  - .claude/reference/project-layout.md
  - CLAUDE.md#The system's own project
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
Thought itself, and every project is a git repository of its own
that the engine does not know. This page explains how the two are
kept apart, how the forge tells a project under git from one outside
it, where the forge's own project stands among the others, and why
the relation has this shape. It is written for anyone who uses the
forge, extends it or weighs it up.

## What it is

The engine is the core and nothing else.
Its root holds:

- `CLAUDE.md`: the universal core, read by Claude.
- `.claude/`: the skills, the agents, the reference files and the
  settings.
- `scripts/`: the scripts of the forge and the modules they share.
- `templates/`: the canonical skeletons.
- `docs/`: the documentation.
- `tests/`: the engine's tests.
- `tmp/`: the engine's working folder, whose contents never enter
  git.
- The root files: the README, the release notes, CONTRIBUTING, the
  security policy, the code of conduct, the licence and the git
  settings among them.

The engine holds no project.
Every project lives in a directory of its own, `projects/<slug>/`,
under a `projects/` directory that the engine's git ignores.
One file of that directory enters the engine: its own `README.md`.
It is kept so that a clone of the engine has the directory and a
line on what belongs in it.
A project's repository may have any remote and any visibility, or
none.

A project is one of two kinds, declared in its project file:

- **thought**: a project with a chain of documents, from a brief and
  an intent downwards.
- **library**: material shared across projects, with no chain; its
  directory name starts with `lib-`.

The forge's own project, `projects/forge`, is the thinking behind
the engine: its brief, its intent and its records.
It is one project among the others.
The file-by-file layout of the engine's root and of a project is on
[Repository layout](../reference/repository-layout.md); every term
of the forge has its line in the [Glossary](../reference/glossary.md).

## How it works

### The engine ignores the projects

The engine's ignore file carries the pattern `projects/*`, with the
directory's `README.md` named as the one file taken back in.
The pattern is `projects/*` and not `projects/`, because with
`projects/` the taking back fails without a word.
The engine's ignore file carries no line of any single project.
Each project's own ignore file keeps its own derived files, such as
its ledger (the state file the forge makes from the documents at
read time), out of its own git.

### Under git or outside git

A project is under git when git names its directory as the top of
a repository.
That is the one question the scripts ask: git itself is asked where
the top of the repository lies, and no `.git` directory is looked
for.
The reason for asking git rather than looking for a `.git`
directory is not recorded.

A project whose top lies elsewhere is a project outside git.
So is a project with no repository at all.
A directory inside another person's repository is the common case
of a top that lies elsewhere.
For a project outside git:

- the forge writes its files to disk;
- the forge runs no git on it;
- the repository above it, if there is one, is asked nothing, not
  even what it tracks.

A project outside git comes in by hand, as a copy or a link into
`projects/`, and the forge knows it from then on.
Being outside git is a property of a project, not a defect.
`/new-project` and the other commands that create a project write
files only and never touch git.
Running `git init` and adding a remote is the owner's own one-off
act.

### The project file

Every project has a project file, `project.md`, written once when
the project is created.
It declares three things:

- `project`: the project's slug.
- `kind`: `thought` or `library`.
- `language`: the language of the project's artefacts, as an
  ISO 639-1 code.

A round of work never rewrites it.
The rules of each kind live in the engine.
The project carries only the marker of its kind.

### A library

A library is a project of kind `library`.
It holds a ledger, `sources/` and `research/` with their indexes,
and a README rendered from its recipe.
Its documents are kept by their owner, who may overwrite them or
put a new version beside an old one.
Another project cites a library document by its path.
Such a citation is a dependency taken knowingly.
Only someone who has both repositories can read the cited document.
The citation carries no version, because the document is meant to
move.
The citing project registers each such document in its ledger, so
that the dependency is written down where state lives.
How a library is used is on
[Share material through a library](../use/share-material-through-a-library.md).

### What the engine does not carry

The engine carries no instance facts.
An instance is one installation of the forge.
Who the principal is (the person whose thinking is forged), the
language the conversation runs in and the principal's handle live
in `CLAUDE.local.md` at the engine root.
That file is kept out of the engine's repository.
How the forge behaves lives in the engine: in `CLAUDE.md`, the
commands and the templates.
It never lives in the private memory of the assistant.
What the assistant learns there about how the forge should work is
written into the engine and removed from its memory.

A project records no engine version; how a project follows the
engine is on [Upgrades and migration](upgrades-and-migration.md).
The engine is the one public place of an instance: what a project
shows in public goes out as a file into the engine, as
[The public folders of the engine](the-public-folders.md) explains.

### The forge's own project

The forge's own project is a repository of its own beside the
engine.
It is public under the same account as the engine.
Its repository is named `forge`, so that `/import-project` brings it
into `projects/forge` without a rename.

Who clones it depends on the work:

- **Someone who only uses the forge** clones the engine alone.
  Nothing that person runs reads the forge's own project.
- **Whoever develops the engine** (the author on any machine, and a
  contributor) clones the project beside the engine.
  The author's commands read it: `/check engine`, `/document`,
  `/release forge`, `/new-artefact` and the renders of the README,
  the release notes and CONTRIBUTING.

The paths `projects/forge/...` that the documentation cites are the
paths of that clone.
How a contributor works with the two repositories side by side is on
[Make a change to the forge](../extend/how-a-change-is-made.md);
bringing the project into `projects/` is on
[Bring in an existing project](../use/bring-in-an-existing-project.md).

What stays special about the forge's own project lies in its
recipes, not in the scripts.
Its root renders (the engine's README, release notes and
CONTRIBUTING) are made from recipes of the project.
Each such recipe sends its output into the engine root by its
`output:` path.
So a release of the engine lands in two commits: the project's
documents in the project's repository, the engine's derived files in
the engine's.
The renders are explained on [Renders and recipes](renders-and-recipes.md).
The project's own README on GitHub is a render as well, made from a
recipe of its own.

The word `forge` means two things, depending on the command:

- **In the commands of git** (`/save`, `/pull`, the branch script
  and `/release`), `forge` names the whole: the engine's repository
  and the project beside it, where it is cloned.
  Each gets its own commit.
  A release puts a tag on both under one name, so that one release
  is one tag in both repositories.
  The scripts label the two as `forge (engine)` and
  `forge (project)`.
- **In the commands over documents**, `forge` is the project.

### The layout in a picture

```
<engine root>/                  one public repository: the engine
├── CLAUDE.md                   the universal core
├── CLAUDE.local.md             instance facts, never in git
├── .claude/  scripts/  templates/  docs/  tests/  tmp/
├── README.md  RELEASE-NOTES.md  CONTRIBUTING.md   root renders,
│                               made from recipes of projects/forge
└── projects/                   ignored by the engine's git
    ├── README.md               the one file the engine keeps
    ├── forge/                  repository of its own: the forge's
    │                           own project, public, cloned by
    │                           whoever develops the engine
    ├── <slug>/                 repository of its own: a thought
    │                           project, any remote, any visibility
    ├── lib-<name>/             repository of its own: a library
    └── <other-slug>/           no repository: a project outside git
```

## Why

The engine and the forge's own project hold nothing sensitive and no
instance facts, so both are public.
Users keep their projects wherever they choose.
They answer themselves for what those projects contain and where
they live, generated decks with an employer's branding included.

A project without a repository, or with a repository and no remote,
is a legitimate shape: a sensitive project kept local is one.
The difference between the two is the history.
A project with a repository keeps the history that its renders and
recipes rely on; a project without one does not.

A project outside git is asked nothing and has no git run on it.
The repository above it belongs to its owner.

The project file exists because the slug, the kind and the language
need a home in git.
The ledger is made at read time and kept out of git, so it cannot
be that home.
A library's repository is, at its creation, the project file alone.

The rules of a kind live in the engine and not in the project,
because carrying them in the project would copy the engine into it.

The forge's behaviour lives in the engine and not in the
assistant's memory, so that every instance of the forge behaves the
same.
A new user then meets the same forge as the principal.

The forge's own project was made a repository of its own rather than
a filtered branch of the engine offered to users.
That choice became possible once the ledger was made at read time and
nothing a user runs read the project.
No further reason for the choice is recorded.

A change of how the forge behaves that touches both the engine and
the forge's own project is merged in both or in neither, in one
sitting, never with a release between the two.
Git merges no two repositories as one.
The release is where the engine and the intent are read together.

### The shapes rejected

These shapes of the relation between the engine and the projects
were weighed and rejected:

- **Git submodules, subtree and worktrees**: they model a
  dependency, and the relation between the engine and a project is
  not one.
- **The engine as a template repository, or copied into each
  project**: every comparable project that does so ends in
  manifests, override layers and migrations.
- **A plugin as the only shape**: rejected for now; the reason is
  not recorded.
- **A `local/` directory for files of one user**: it existed only
  to keep company material out of the repository, and the ignored
  `projects/*` now does that.
  Shared material such as deck templates lives in a library and is
  named by its path.

## A worked example

Someone clones the engine and finds `projects/` holding only its
README.

They create a project with `/new-project my-project`.
The forge writes `projects/my-project/` with its project file
(`kind: thought`, the language of its artefacts) and the files of a
new chain.
It runs no git: the directory is not the top of a repository, so
`my-project` is a project outside git, and the forge writes its
files and leaves git alone.

Later they run `git init` in `projects/my-project/` and give it a
private remote.
Git now names that directory as the top of a repository, and the
scripts treat `my-project` as a repository of its own.
The engine's git still sees nothing of it, because `projects/*` is
ignored.

They also keep deck templates in a second repository, brought into
`projects/lib-decks/` with `/import-project <git-url>`, its project
file saying `kind: library`.
A recipe of `my-project` names a template there by its path, and the
ledger of `my-project` registers that document as a dependency.

They never clone `projects/forge`: nothing they run reads it.

## See also

- [Share material through a library](../use/share-material-through-a-library.md): using a library.
- [Bring in an existing project](../use/bring-in-an-existing-project.md): cloning a project, the forge's own among them, into `projects/`.
- [Upgrades and migration](upgrades-and-migration.md): why a project records no engine version and how it follows the engine.
- [The public folders of the engine](the-public-folders.md): the public files a project sends into the engine.
- [Renders and recipes](renders-and-recipes.md): the renders, the root renders of the forge's own project among them.
- [Make a change to the forge](../extend/how-a-change-is-made.md): how a contributor works with the engine and the forge's own project side by side.
- [Repository layout](../reference/repository-layout.md): the layout, file by file.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
