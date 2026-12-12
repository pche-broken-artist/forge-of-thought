# Project layout — a project and a library

The layout of a thought project and of a library, file by file, each
with what it is for. The root of the engine is
`.claude/reference/repository-layout.md`; the entries of the root that
carry a rule stand in CLAUDE.md, Repository layout, which names this
file.

```
projects/<slug>/           # kind: thought — the chain
  .git/                               # the project's own repository
  .gitattributes                      # the ways of merging by path
                                      # (templates/gitattributes)
  .gitignore                          # what never enters git: the
                                      # ledger, Office lock files, the
                                      # noise of the operating systems
                                      # (templates/gitignore)
  README.md  RELEASE-NOTES.md         # renders (CLAUDE.md, Document
                                      # chain, Renders)
  docs-map.md  docs/                  # the documentation and its map
                                      # (CLAUDE.md, Document chain,
                                      # Documentation)
  logo.png                            # optional project avatar
  LICENSE                             # optional: the licence of a
                                      # project published openly
  project.md                          # the project file: slug, kind,
                                      # language (POS.1590)
  00-brief.md  10-intent.md           # the trunk of every project
  NN-<layer>.md                       # layers below the intent, as
                                      # the project needs them
  threads/THR.NNNN.md                 # the project's threads, one file
                                      # each, open and closed (/thread)
  00-brief-<name>.md                  # later briefs, one per whole
  <file>.history.md                   # history companion
                                      # (CLAUDE.md, Versioning & status)
  <file>.history.archive.md           # a history written before the
                                      # log: its table as it stood,
                                      # immutable, the log beginning
                                      # with the next version, the
                                      # history of an item a search of
                                      # both (POS.0310)
  decisions.md  ledger.md             # decisions; the ledger
                                      # (CLAUDE.md, Ledger)
  ledger.archive.md                   # the hand-kept ledger at the
                                      # migration, immutable
  sources/00-INDEX.md                 # resource index (rewritten)
  sources/<name>.<ext>                # immutable external inputs, one
                                      # form each: <slug>.md extract of
                                      # a binary, or the binary itself
  sources/.gitignore                  # originals converted in place
  sources/<slug>/                     # bundle of related files = one
                                      # source, one ledger entry;
                                      # catalogued by its 00-INDEX.md
  research/00-INDEX.md                # resource index (rewritten)
  recipes/<recipe>.md                 # render recipes: inputs, audience,
                                      # instructions, template — iterated
  recipes/readme.md                   # the two recipes every thought
  recipes/release-notes.md            # project carries
  recipes/<recipe>.history.md         # the recipe's history
  renders/<recipe>.md                 # generated outputs, overwritten by
                                      # /render, provenance front-matter
  renders/<recipe>.<lang>.md          # one render per language where the
                                      # recipe declares languages
  renders/<recipe>.pptx               # the plain file of a render, made
  renders/<recipe>.docx               # by /render through pandoc where
                                      # the recipe names a format
  renders/<recipe>.<lang>.mp4         # the plain file of a screenplay,
  renders/<recipe>.<lang>.html-player.js  # by md2video; or in the
                                      # engine's docs/videos/ by output:
  renders/<recipe>.png                # a picture its renderer drew,
                                      # the format png (SOL.0940); or
                                      # in the engine's docs/articles/
                                      # by output:
  renders/state.md                    # the ledger as a render, written
                                      # by /release on main (POS.1650)
  published/<recipe>.pptx             # the designed file, made by
  published/<recipe>.docx             # /publish through a model
  published/<recipe>.md               # the companion: the provenance
                                      # of the published file (/publish
                                      # step 6), read by the Published
                                      # table
  renders/<own>.*  published/<own>.*  # the principal's own files, made by
                                      # hand from the forge's (POS.1910)
  work/<name>.spec.md                 # a work product: the specification,
  work/<name>.spec.history.md         # the way and the why, with its
  work/<name>.<ext>                   # history; and the file, the content;
                                      # a copy in the engine's
                                      # docs/articles/ by output:
  reviews/YYYY-MM-DD-critique-<lens>-HHMM-<hash>.md  # immutable
                                      # critique runs; the name
                                      # completed by forge-report
  reviews/YYYY-MM-DD-check-<name>-HHMM-<hash>.md  # immutable check
                                      # reports, filed when a check
                                      # finds something
  challenges/YYYY-MM-DD-challenge-<persona>-HHMM-<hash>.md  # immutable
                                      # peer reviews
  research/YYYY-MM-DD-<topic>.md      # immutable research notes
  research/YYYY-MM-DD-<topic>/        # a research of several
    00-plan.md                        # questions: the plan and the
    <card>.<engine>.md                # synthesis, one note per card
                                      # per engine (/research)
  CLAUDE.md                # optional project-specific polish; note
                           # that Claude Code's /export writes into
                           # the working directory — export outside
                           # the project or gitignore it
projects/lib-<name>/       # kind: library — material shared across
  .git/  project.md        # projects, no chain: only the project
  .gitattributes           # file, the attributes, the ignore of
  .gitignore  ledger.md    # the ledger, sources and research; documents
  README.md  logo.png      # maintained by their owner; README =
  recipes/readme.md        # the catalogue, a render of its recipe
  recipes/readme.history.md
  sources/00-INDEX.md
  research/00-INDEX.md
```
