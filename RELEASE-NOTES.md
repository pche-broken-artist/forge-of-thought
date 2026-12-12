---
project: forge
render: release-notes
generated: 2026-12-12
recipe: recipes/release-notes.md v0.15
inputs:
  - projects/forge/10-intent.history.md
  - projects/forge/10-intent.history.archive.md
  - projects/forge/40-solution-design.history.md
  - projects/forge/10-intent.md v7.41
  - projects/forge/decisions.md
  - RELEASE-NOTES.md
---

# Forge of Thought — Release Notes

One section per release of the engine, newest first, for the user who
takes upgrades through `forge-pull`; Action required comes first in
every section; the fine-grained log with the reasons lives in
`projects/forge/10-intent.history.md`.

## 7.41 — 2026-12-12

### Changed
- A recipe's `output:` line holds for every file the recipe makes, a
  picture as well as a video's file: `/render` writes a `png` to the
  recipe's `output:` where it declares one, the recipe skeleton says so
  at its output line, the layouts and the development reference name
  `docs/articles/` as a place a recipe sends a file to, and without an
  `output:` the file stays in the project (POS.1540, SOL.0940, the
  operating layer). For you: a recipe that draws a picture for the
  engine's public folders sends it there by its `output:` line, and any
  other picture stays in your project's `renders/`.

### Fixed
- `/publish` stops where a recipe's Format is `png`, `video` or
  `html-player`, which have no designed file, and finds the Markdown
  render in `renders/` or at an `output:` that names the Markdown file
  itself (FND.6100). For you: `/publish` no longer tries to design a
  picture or a video, and finds a render sent out of `renders/`.
- A release renders the release notes first and the README after them,
  since the README's recipe reads `RELEASE-NOTES.md` and the two
  launched at once had left the README derived from the previous
  edition (the operating layer). For you: the README of a release is
  made from the release notes of that same release.
- The recipes of the forge's own pictures carry their Format in the
  three fields of the skeleton and no sentence under the link, and
  their long lines are re-wrapped with the wording unchanged (FND.6110,
  FND.6120, FND.6140). For you: nothing to do.

## 7.40 — 2026-12-12

### Changed
- The positions and the parts of the solution design say their present
  shape with one date, and the way to each, its trials, incidents and
  earlier dates, is moved into its record, the stance unchanged
  (POS.0850, POS.1990, POS.2010, POS.1100, POS.1710, POS.0940,
  POS.1980, POS.1090, POS.1930, POS.1540, POS.2230, POS.2210,
  POS.2220, POS.0220, POS.1780, SOL.0030, SOL.0330, SOL.0460,
  SOL.0550, SOL.0700, SOL.0720, SOL.0730, SOL.0950, SOL.1000,
  SOL.1010, SOL.1080, SOL.1090, SOL.1100, FND.5940 to FND.5980). For
  you: nothing changes in how the engine behaves; why an item changed
  is found through `/history <ID>`.
- The scripts, flags and commands still named in five positions are cut
  from them and stand in the solution design alone (POS.1490, POS.0550,
  POS.1040, POS.1940, POS.1050, FND.5840, FND.5860 to FND.5890). For
  you: nothing to do; a position carries the stance, and how it is
  built is read in the solution design.
- Two matters that stood only in the solution design are given their
  position: a pull brings every tag of the origin to the clone and
  moves no tag the clone has, and the forge's own project stands under
  the engine's licence (POS.1100, POS.1980, FND.5830, FND.5850). For
  you: `forge-pull` never moves a tag you already have.
- More rules of the operating layer are stated once and cited from
  their owners: the skills critique and challenge launch their agent as
  the skill check does, five one-liners in the skills cite their owner,
  the skill release says once what its steps say, the skill github
  cites the script's header, the Lens of the check `sad` and the
  critic's Calibration cite the template and the Aims, the comments of
  the SAD template cite its definition, the recipe skeleton's Format
  placeholder cites the skill render, the development reference names
  the index of the scripts, and the rule of the history archive stands
  at its file in the layout of a project (FND.5910, FND.6000 to
  FND.6090). For you: nothing to do; a rule you look up stands in one
  place.

### Fixed
- A check files its report with the ID a known finding already has, so
  that a finding the check reopens is read as open by the ledger, which
  had read a reopened finding as resolved (the operating layer). For
  you: a finding reopened by a check stands open in the ledger.
- The settings entry of the layout of the engine names the hooks
  without a count, the hook of the shell among them, and the layout
  names the renderer and the researcher among the agents (FND.5580,
  FND.5900, POS.2220). For you: the layout describes the settings and
  the agents truly.
- The comment of the tests workflow cites the development reference
  for portability, and four items that cited the brief `collaboration`
  by its version alone name it (POS.1770, POS.1790, REJ.0340, REJ.0350,
  FND.5920, FND.5990). For you: nothing to do.
- Six prose lines past the hard wrap are re-wrapped with the wording
  unchanged (FND.5930). For you: nothing to do.

## 7.39 — 2026-12-12

### Fixed
- The prose lines past the hard wrap are re-wrapped at about 72
  columns, the wording unchanged, in the intent, the solution design,
  two recipes, the four work specifications and a thread, the parking
  of the finding ended with the merge of pull request #2 (FND.5610,
  FND.5640, FND.5820, DEC.0580). For you: nothing to do; a re-wrap with
  the wording unchanged leaves a made work file as it was.
- The description of the skill recipe says compose or iterate and
  names the recipe as an argument, as its body and the table of
  commands do (FND.5780). For you: the list of skills describes
  `/recipe` truly.

## 7.38 — 2026-12-12

### Action required
- in a SAD made before this, write `Blocks approval: yes` or `no` as
  `blocker: yes` or `no` inside the owner's brackets of each TBC

### Added
- The SAD, `50-sad.md`, is an artefact of the chain, merged from pull
  request #2: what one solution is built from, its building blocks and
  interfaces each classified, and what that does to the architecture as
  it stands, citing by ID whatever a layer above already holds and
  carrying in full only what nothing above holds, its views for its
  readers renders from recipes (POS.2230, POS.1310, SOL.1100). For you:
  a project that needs one works its SAD with `/forge sad`, from the
  definition `.claude/skills/forge/states/sad.md` and the template
  `templates/sad.md`.
- Every element of a SAD carries one category, its role in the change
  at hand, new, used, changed or eliminated, and an interface is an
  element of its own with its own category, naming the element that
  provides it, the elements that use it and what crosses it (POS.2150,
  POS.2160). For you: the lifecycle of an element beyond the change
  stays in your organisation's own repository, and a render may show it
  where a reader needs it.
- The items of a SAD take two prefixes of their own, BB for a building
  block and INT for an interface, beside TBC, and an open question of a
  SAD carries `blocker: yes | no` in its owner's brackets as in the
  other layers (POS.0230, POS.2040). For you: an element of a SAD is
  cited by its ID like every item of the chain.
- What the architects decide on the impact a SAD shows enters the layer
  above as a position or a constraint, intent-first, and binds the
  solution design from there; a SAD may be made before the solution
  design so that the impact is judged first, yields to a layer it draws
  on when that layer is born or changes, and after its approval goes
  back to its approver when it yields (POS.2170, POS.2180). For you: a
  SAD binds nothing by itself, and the solution design never reads it.
- A SAD gathers the architecture decisions made along the chain and
  makes none of its own, holds how the solution is deployed and
  operated, and says of each principle the organisation holds, given to
  the project as a source, how the solution meets it, which decision
  trades it off or which open question keeps it undecided (POS.2190).
  For you: give the project your organisation's architecture principles
  as a source where it has them.
- A SAD is worked by the principal of its project, approved by an
  architect or an architecture board outside the forge, the approval
  recorded in `decisions.md` where you want it kept, and read by the
  supplier, the analysts and operations through renders made for them
  (POS.2200). For you: the engine carries no board and no procedure of
  one, and a SAD stands in the project whose chain it cites.
- The reviewers of a SAD are `clarity` and `essence` with the critic's
  contract calibrated, a challenger persona `architecture-board` that
  challenges as the approving board would and approves nothing, and a
  check `sad` for the mechanics, and the recipe genre `sad-impact`
  renders every building block and interface with its category and
  effect and marks what is missing (POS.2210, POS.0770, SOL.1100). For
  you: run `/challenge architecture-board` and `/check sad` after a
  pass of `/forge sad`, and compose the first view with `/recipe
  sad-impact`.

### Changed
- Items of the SAD's round were renumbered at the merge of pull request
  #2, the position on the SAD as POS.2230 from POS.2140, its part of the
  design as SOL.1100 from SOL.1080 and its decision as DEC.0610 from
  DEC.0580, the records of both sides keeping their numbers (POS.0220,
  POS.1790, SOL.1100, DEC.0610). For you: cite the SAD by its numbers of
  today; the records keep the old ones.

### Rejected
- The text of TOGAF 10 in a project's sources is dropped, since the
  licence of its evaluation copy forbids use for training or developing
  generative AI systems and the forge's sources are read by one
  (REJ.0590). For you: what TOGAF says enters your project as your own
  word from your own reading, never as its text.
- A position of the forge on which content of a project is sensitive is
  not taken, a SAD's system data being held as any repository holds
  code (DEC.0610). For you: where a project is kept and who sees it is
  your choice under your organisation's rules.

## 7.37 — 2026-12-12

### Changed
- `/github <number>` reads a pull request as well as an issue or a
  discussion: it prints its commits, files and reviews, fetches its
  head under `refs/pull/<number>/head`, a ref that is no branch, tries
  the merge in memory and posts a reply to it as to an issue, the merge
  staying git's and the integrator's (POS.2060, SOL.1000). For you: the
  map's offer to look at a waiting pull request now works, and you
  merge it yourself with git once you have read it.

## 7.36 — 2026-12-06

### Added
- A hook on the session's shell, `scripts/hook-shell.py`, holds it to
  the forge's scripts, a reading of git and the tests: anything else is
  refused with the tool or the script to use instead, and the removing,
  moving and copying of a file and code run from the working folder,
  the drawing code of a picture today, are put to you (POS.2220,
  SOL.1090). For you: Claude reads and writes files through the
  harness's own tools, and a command the forge has no tool for is yours
  to run.

## 7.35 — 2026-12-06

### Added
- Claude and every agent of the forge read and write files with the
  harness's own tools, a shell running only a script of the forge or a
  reading of git, and an agent the forge runs is given no shell: the
  renderer writes the drawing code of a picture and the session runs
  it, and a research runs through the agent
  `.claude/agents/researcher.md` (POS.2220, SOL.0940, THR.1030). For
  you: the limits the harness sets on what a session may read hold for
  every agent, and a render or a research no longer stops for a prompt
  on a command of its own.

### Changed
- Mermaid diagrams stay code in the plain Word file and a drawn picture
  is a recipe's `png`, mermaid-cli not being taken (SOL.0440, TBC.0010,
  THR.0370). For you: install no mermaid-cli, and name `png` in a recipe
  where you want a picture drawn.

## 7.34 - 2026-12-06

### Added
- The forge's own scripts run without a prompt of the harness where
  they lie in the engine's `scripts/` folder as the last commit has
  them, and a script that is new, changed or outside the folder is put
  to you first, held by a third hook, `scripts/hook-scripts.py`, beside
  the git hook, while a test holds `.claude/` to text and settings alone
  (POS.2140, SOL.1080, SOL.0620, SOL.0900). For you: a release run
  through and the other commands of the forge no longer stop for
  permission on their own scripts, and a skill or agent slipped in from
  outside that brings code or new permissions makes a test fail.

### Changed
- Every release is tagged `v<version>`, a major alike; `/release
  --auto` asks at the start, stops once before the save and then runs
  alone to the release on GitHub, the stop at the tag of a major gone,
  and `forge-pull` fetches the tags as well (POS.1100, SOL.0530,
  SOL.1000, SOL.0510). For you: every version you pull has its tag, and
  a release with `--auto` needs your word at the start and once before
  the save.
- The release of the engine is posted on GitHub with its summary and
  announcement through the same door that answers a visitor, the text
  posted joined rather than wrapped (POS.2060, SOL.1000). For you:
  nothing to do; calling GitHub alone belongs to developing the forge.
- Git runs through the Bash tool alone: the git hook hangs on the
  PowerShell tool as well and its refusal there names the way to go
  (POS.1200, SOL.0520, SOL.0030). For you: a git command tried in
  PowerShell is refused with a pointer to the right way instead of a
  bare denial.
- The documentation run keeps the agents' reports as files, counts
  its writers by model and writes a failing page's failure into its
  task, and a long field of a record can be read from a file (SOL.0460,
  SOL.0950). For you: `/document` and the records need fewer steps by
  hand.

### Fixed
- The settings entry of `.claude/reference/repository-layout.md` names
  the three hooks, the allow rules of `python scripts/*`, the two
  denies and the attribution, as `.claude/settings.json` has them
  (FND.5580). For you: the layout describes the settings truly.
- The `/github` skill says it reads and posts one comment and that the
  release of the engine on GitHub is `/release`'s (FND.5590). For you:
  `/man github` describes the command truly.
- The README recipe names the hooks without a count in its portability
  line, the README taking it at this release (FND.5600). For you:
  nothing to do.

## 7.33 - 2026-12-05

### Added
- CLAUDE.md keeps what must hold in every message, and a block needed
  only at a moment no owner is read at goes to a file in
  `.claude/reference/` read on demand, which one sentence of CLAUDE.md
  names together with that moment; the table of the document kinds and
  what holds only while the forge is developed moved there, and the
  size of the always-loaded text is said in characters (POS.2110,
  POS.1080, POS.1170, POS.2100, POS.0950, SOL.1060, SOL.0010, SOL.0040,
  SOL.0100, SOL.0170, SOL.0640, SOL.0680, SOL.0800, SOL.0930,
  SOL.1050). For you: look a document kind up in
  `.claude/reference/document-kinds.md` and, when you develop the
  engine, its rules in `.claude/reference/development.md`; the
  documentation and the manual read them where they now stand.
- The parts of CLAUDE.md, the AI engine, the framework and
  development, are marked where the part changes by a hidden comment
  that is not loaded (POS.2120, SOL.1070). For you: nothing to do; the
  marks are a sorting, no rule of conduct, and cost no context.
- Honest opinion is a working method of its own: `??` alone at the end
  of your message, or as your whole message, asks for Claude's honest
  opinion of what you have just written, three points at most, marked
  as his own, nothing written or filed (POS.2130, POS.0860). For you:
  the sign works as before and is now listed among the working
  methods.

### Changed
- `forge-status --remote` says of a repository on a branch how it
  stands to the main of its origin, ahead and behind, in a line of its
  own (SOL.0510). For you: before a merge into main the forge tells you
  how far your branch has moved, and git need not be read by hand.

### Fixed
- A header carries nothing that changes with an operation, so that the
  version, which changes with a round, no longer contradicts the rule,
  and the header of `scripts/forge-migrate.py` says the same, its
  behaviour unchanged (POS.1570, FND.5480). For you: nothing to do; the
  version and the status stay in the header.
- The description of the `/research` skill says quick or deep, one
  note or a bundle of notes with a synthesis, and a second model family
  where `--engine` names one, as its body and the table of commands do
  (FND.5490). For you: the list of skills describes `/research` truly.
- In two parts of the solution design a sentence that stood after
  Where moved up into the description, wording unchanged (SOL.0670,
  SOL.0800, FND.5500). For you: nothing to do.

## 7.32 - 2026-12-05

### Action required
- the README recipe takes a section on the manual and its switch in the
  same round, the README re-rendered from it; /document regenerates
  docs/use/look-up-a-command.md at the next run

### Changed
- `/man --deep <question>` adds a second part to the answer, how the
  thing works in general, read from the article Behind the Forge
  (`docs/articles/behind-the-forge.md`) alone, each figure with the
  reservation and the reference the article gives it; without the
  switch the answer is the forge's way alone and closes by naming the
  switch, and the article is no longer found through the documentation's
  index, which still lists it (POS.1190, POS.1540, SOL.0140, SOL.1040).
  For you: ask with `--deep` when you want the general explanation
  behind a mechanism; a question on how to do a thing stays short.

## 7.31 - 2026-12-05

### Fixed
- The reason of the position on the project file no longer says that a
  library's repository is at its creation the project file alone, since
  `/new-project` gives a library seven files (POS.1590). For you:
  nothing to do.

## 7.30 - 2026-12-04

### Changed
- The layout of a project and of a library moved word for word from
  CLAUDE.md, Repository layout, into
  `.claude/reference/project-layout.md`, and CLAUDE.md keeps the root
  of the engine alone (SOL.0640, SOL.0670, SOL.0720, THR.0240). For
  you: the layout of a project is looked up in that file whenever a
  file of a project is made, placed, named or looked for.

### Fixed
- `/new-project` no longer keeps the template comments in the two
  recipes it scaffolds, only the line that names the skeleton, and its
  wording says "the slug filled" (FND.5370, FND.5380, POS.2030). For
  you: the recipes of a new project come out in the shape the templates
  ask for.
- The header of the `/ingest` skill names the web page and takes a file
  or an address, and the row of `/recipe` in the table of commands
  takes a genre or a recipe (FND.5390, FND.5400). For you: `/man` and
  the table of commands describe the two commands truly.
- The critic contract says what the Aim of the solution design says
  today and no longer lists a part whose detail is left to its file
  among what is never a defect (FND.5360, DEC.0490, POS.1400). For you:
  a critic run on a solution design reads it against its current Aim.
- Names and paths that a line break split inside their code span, in
  the intent and in the solution design, stand whole on one line, the
  wording left as it is (POS.0300, REJ.0340, SOL.0300, SOL.0330,
  SOL.0630, SOL.0680, SOL.0840, SOL.0930, FND.5350, FND.5410). For you:
  nothing to do.

## 7.29 - 2026-12-04

### Added
- `.claude/reference/scripts.md` is the index of the forge's scripts,
  one row per command with the first sentence of its header, made by
  `python scripts/forge-scripts.py --write` from the headers and held
  to them by a test, and the per-prompt hook tells Claude to read it
  once in a conversation before anything else is done (POS.2100,
  SOL.1050, SOL.0030, THR.0990). For you: Claude finds the script the
  forge has for a job instead of doing the job by hand, and
  `forge-scripts.py` run bare prints the listing, with a name the whole
  header of one script.

### Changed
- The header of every script has one shape, a name line whose first
  sentence is its row in the index, `SYNOPSIS` with every option, a
  `Writes:` line and the examples last, and `--help` prints it
  (SOL.0620). For you: `python scripts/<name>.py --help` prints the
  whole header of any command.
- The layout of the engine's root names the index of the scripts and
  no longer lists them (SOL.1050, SOL.0950, SOL.1000, SOL.1010). For
  you: a script is looked up in `.claude/reference/scripts.md`.

## 7.28 - 2026-11-30

### Changed
- `/ingest` takes a web address: `scripts/doc2md.py` downloads that one
  page by Python's standard library, no link on it followed, and the
  extract is cut to the page's own content (POS.1040, SOL.0220). For
  you: an article on the web is registered as a source by its address,
  without what the site puts around it and without a tool to install.

## 7.27 - 2026-11-29

### Changed
- A finding or a challenge that clashes with another of the same number
  is renumbered wherever the ledger reads its state, in the heading of
  every report that names it, in the subject of its `closed` record and
  in the ID of its Verdict line, and the ledger script reports two
  findings or two challenges with one number (POS.0220, POS.1640,
  SOL.0680). For you: after a merge or work in two windows, a clash of
  numbers is reported and settled everywhere it stands, so that a
  closed item never settles an open one.

### Fixed
- `scripts/hook-git.py` reads its input as UTF-8 whatever the system's
  encoding, so that every command is judged, and the forge's reads of
  git take no optional lock. For you: the guard of git holds on a
  system whose encoding is not UTF-8.

## 7.26 - 2026-11-29

### Fixed
- The list of guarded commands names `/new-reviewer`, as it names
  `/new-artefact` (POS.1090, FND.5170). For you: nothing to do.
- CLAUDE.md, Isolated reviewers, and the position on the model name the
  exceptions to the one model after the maxim that denied them
  (POS.0930, FND.5160). For you: nothing to do.
- The comment of Making in `templates/work.md` names the `output:` line
  (FND.5190). For you: the template tells you how the file of a work
  product is sent out of its project.
- The position on the solution design cites the open point where its
  matter stands in place of a closed thread, and in the design the
  first run and the status line each name their own files (POS.1420,
  SOL.0150, SOL.1030, FND.5180, FND.5210). For you: nothing to do.

## 7.25 - 2026-11-29

### Added
- A work specification may send its file into the engine's public
  folder `docs/articles/` by an `output:` line, as a recipe sends a
  video into `docs/videos/`; the documentation's index lists each
  article with its title and its opening paragraph (POS.1540,
  SOL.1040). For you: an article reads beside the documentation, and
  `/man` answers a question on why the forge works as it does from it.

### Changed
- The light check runs on Opus, named in its agent file, a third
  exception to the one model for the whole forge; every other check,
  the critic and the challengers stay on the session model (POS.0930,
  POS.0530, SOL.0600, SOL.0300). For you: a save spends less on
  bookkeeping, and you may ask for the light check on the session model
  at a run.

### Fixed
- The rows of `/critique` and `/challenge` in
  `.claude/reference/commands.md` carry the path (FND.5200). For you:
  the table names all the arguments of the two commands.

## 7.24 - 2026-11-29

### Added
- The forge offers a status line of its own, which names the project,
  the session, the thread taken up or the count of open threads, the
  model, the context, the prompt cache and the limits, and then the
  repositories with something unsaved; `scripts/forge-statusline.py`
  switches it on with `--on` and off with `--off` in your own settings
  (POS.2090, SOL.1030, SOL.0150, THR.0970). For you: `/setup` offers it
  once and a request in words switches it on or off later; whoever
  wants none has none, and a status line you already have is replaced
  only when you say so.

## 7.23 - 2026-11-28

### Added
- `/new-reviewer <kind> <name>` adds a lens of the critic, a persona of
  the challenger or a check, and leads from why it is wanted to its
  file, its neighbours and where it is offered (POS.2080, SOL.1020).
  For you: you can make the reviewer you need without knowing by heart
  what one is made of; it is born by your decision, only where what it
  finds genuinely differs, and for now in the engine.

## 7.22 - 2026-11-26

### Fixed
- The map counts the open pull requests truly and says how many it does
  not list, leaves a closed discussion out, and says how many
  discussions it did not read and where the later comments of one were
  not read (POS.1970, SOL.0910). For you: the map says nothing untrue of
  what it did not read on GitHub.
- The tests with Python 3.8 on Linux run in CI on the image
  `ubuntu-24.04`, the newest image having no Python 3.8 (SOL.0900). For
  you: the floor of Python 3.8 is unchanged; a fork takes the matrix
  with the pull.

## 7.21 - 2026-11-26

### Added
- What GitHub runs on a commit is read and said: after every push of a
  save or a release the forge waits for the runs and says passing or
  failing, a failed job with its workflow, the step it stopped at and
  what says why; `scripts/forge-ci.py` reads it, with `--wait` and
  `--limit` (POS.2070, SOL.1010, SOL.0530). For you: a red run is told
  to you after the push; nothing is fixed unasked, and a red run
  refuses no save.

### Changed
- A release does not start from a red run at the origin's head but on
  your word, and `/release --auto` stops at one (POS.1100, POS.2070,
  SOL.0530). For you: mend the run first, or say that the release goes
  on.
- The map and `/pull` print a `ci:` line for the origin's head, and the
  line of an open pull request ends with the state of what ran on it
  (POS.1970, POS.2070, SOL.0910, SOL.1010). For you: a red run is seen
  whenever you open the map, whoever caused it.

## 7.20 - 2026-11-26

### Changed
- The map lists every open issue, answered or not, between the pull
  requests and the discussions, the newest twenty with a line saying
  how many older ones are not listed (POS.1970, SOL.0910, TBC.0120).
  For you: an issue of your repository stays in sight until you close
  it on GitHub.

## 7.19 - 2026-11-26

### Added
- `/github` takes up what a visitor wrote on GitHub: bare it shows what
  waits, and with a number it reads that issue or discussion with its
  comments and, each on your word, registers it as a source, opens a
  thread from it and posts a reply through `scripts/forge-github.py`
  (POS.2060, SOL.1000). For you: you see the whole text of a reply
  before it goes out under your own login; the forge edits, closes and
  deletes nothing on GitHub.

### Changed
- The forge answers an issue or a discussion on your word, so the
  position that it answers nothing on GitHub no longer holds; the map
  itself only reads (POS.1970, SOL.0910). For you: closing an issue
  stays your own act there.

## 7.18 - 2026-11-24

### Action required
- add the block of operating-system noise of `templates/gitignore` to
  the `.gitignore` of every project you keep, by hand

### Added
- `forge-save` reads the commit message from a file through `-F`,
  refused together with `-m`, and the save skill writes a message with
  a body to a file in `tmp/` (SOL.0990). For you: such a save arrives
  as one short command.

### Changed
- `templates/gitignore` and the `.gitignore` of the engine ignore the
  files macOS, Linux and Windows leave in a folder by themselves, the
  engine's also the caches of the tools of Python (POS.1690,
  SOL.0730). For you: a new project is born with the block, so that a
  `.DS_Store` is never committed by a save; an existing project takes
  it by hand.

## 7.17 - 2026-11-24

### Changed
- A commit message is a subject, a short clause that says the one thing
  the commit does, and a body with the rest; the message `forge-save`
  makes from the files has the same shape, and the script prints the
  subject alone after the commit (POS.2050, SOL.0990). For you: `/save`
  and `/release` draft the message so and you confirm it as before; a
  commit made earlier keeps its message.
- No prefix names the repository in a subject, the prefix `forge:` of
  the two commits of `forge` included (POS.2050, POS.1980, SOL.0510).
  For you: the subject opens with what the commit does; a release's
  still opens `release <intent version>:`.

### Rejected
- The type of Conventional Commits at the head of a subject, with a
  type of its own for a release, is dropped (REJ.0570). For you: write
  no `feat:` or `fix:` before a subject.
- A check of the shape of a commit message, in `/save`, in the script
  or by a linter in CI, is dropped (REJ.0580). For you: the shape is
  drafted and you confirm it; nothing stops a save for it.

## 7.16 - 2026-11-24

### Added
- An open question is written one way wherever a document holds one, a
  TBC item with its owner, and in a BRD, a solution design and user
  stories with one mark of blocking in its brackets,
  `(owner: <who>; blocker: yes | no)` (POS.2040, SOL.0980). For you:
  use the mark in those three layers; the assignment and the work
  specification carry the owner alone.
- `/migrate` carries `--blocker`, a step of its own that brings a
  document written before to the new mark and prints any item it leaves
  to the hand; the ledger script reads the two old wordings as the mark
  for one release (SOL.0980). For you: run it on a project whose BRD or
  solution design carries the old wording.

### Changed
- The questions of a user story are TBC items inside their story, each
  with its owner and whether it blocks the delivery; `check-user-stories`
  verifies them and the skeleton of the export recipe prints each with
  its ID and its owner, a blocking one marked (POS.2010, POS.2020,
  POS.0230, SOL.0920). For you: a question of a story can be cited by
  its ID and stands in the ledger where it has no owner or blocks.
- A question's line under Waiting on principal says that it blocks and
  no longer what (POS.1620, SOL.0680). For you: the document named in
  the line tells you what it keeps from being done.

### Rejected
- One set of fields for a TBC in every layer, the owner, what would
  close it and the mark of blocking, is dropped (REJ.0560). For you:
  write only the fields that the layer's template has.

## 7.15 - 2026-11-19

### Changed
- Waiting on principal lists what a document still lacks: the open
  questions of your own, the ones written `owner: unassigned` and the
  ones that block, whoever owns them, the unowned and the blocking
  first (POS.1620, SOL.0680, THR.0920). For you: the ledger shows a
  question nobody owns and one that blocks; a question that has an
  owner and blocks nothing stays in its document.

## 7.14 - 2026-11-18

### Changed
- A release, the documentation and a migration refuse a repository
  whose origin could not be reached, `/release --auto` stops at one,
  and a publish goes on there only on your word (POS.1710, POS.1740,
  POS.1100, SOL.0510, THR.0900). For you: mend git's way to the origin
  before any of the three; a save commits and says that the push
  failed.
- The names of the forge's own things are notation and the conversation
  keeps them untranslated (POS.0060). For you: Claude says `hook` or a
  state word as the forge writes it, in whatever language you work.

### Fixed
- An origin git could not reach was read as up to date;
  `forge-status --remote` says unreachable with git's own reason and
  nothing of the branch, and no upstream only where the origin was
  reached and has no such branch (POS.1490, SOL.0510, THR.0900). For
  you: a state is said only of an origin the forge has just seen; on
  unreachable, take nothing as current until you have looked again.
- `forge-pull` no longer names an unreachable origin a diverged history
  nor ends at the first one: it says unreachable, goes on to the other
  repositories and ends with an error after the last (POS.1490,
  SOL.0510). For you: one repository out of reach keeps none of the
  others from being pulled.

## 7.13 - 2026-11-17

### Fixed
- The position on instance facts names what a subagent receives in
  place of "the session's whole context", which read as the
  conversation too; CLAUDE.md, Isolated reviewers, says a subagent
  sees nothing of the conversation (POS.0950, FND.4920). For you:
  nothing to do; a reviewer, a renderer or a documentation agent reads
  its inputs from disk and never your conversation, as before.
- The solution design is brought to what the engine does: the
  per-prompt hook repeats five lines of conduct since the line Skills,
  the tag of a release goes on both repositories under one name, the
  ledger script reports an ID taken twice and no version given twice,
  which is found at the merge, and the Research table of the ledger is
  read from the notes' own front-matter, a bundle's from its head
  (SOL.0030, SOL.0510, SOL.0840, SOL.0680, POS.1790, FND.4910,
  FND.4930, FND.4940). For you: nothing to do; the design and the
  header of `forge-ledger.py` say what the scripts already do.
- The documentation map is brought to its owners' wording at the run
  of 2026-11-17: two reasons are cut from their entries, POS.1750 is
  among the inputs of `docs/use/settle-a-conflict.md`, and the map's
  heading is the one `templates/docs-map.md` gives (FND.4350,
  FND.4900). For you: the pages carry the corrected wording from this
  release's `/document` run.

## 7.12 - 2026-11-17

### Added
- A skeleton's comment stays in the skeleton: the comment of a
  template says how a file is made and kept and is read there, and a
  file made from a template names its template in one line, a citation
  and never the wording, so that a change of a template's wording
  changes no file of any project (POS.2030, SOL.0970). For you: a new
  file of your project carries the line that names its template and
  none of the template's comments; a file made before may keep the
  comment it was born with, which nothing reads and no check reports.
- `/migrate` carries `--comments`, by which the owner of a project may
  have the old comments of his files replaced by the line; nobody is
  made to, and an immutable file keeps its comment (POS.2030,
  SOL.0970, FND.4860). For you: run it on your project if you want the
  old comments gone, or leave the files as they are.

### Changed
- The light check and the project check verify the shape of a file
  against the template it names, and the fixture's files carry the
  line in place of the skeletons' comments (SOL.0330, SOL.0830,
  SOL.0970). For you: a check no longer compares a comment in your
  file with its template; it reads the shape of the file against the
  template the file names.
- The comment of `templates/history.md` cites the thread skill for the
  records of a thread's birth and closing and no longer restates them;
  the change touches no file of a project, since no file carries the
  comment (FND.4830, POS.2030). For you: nothing to do.

### Fixed
- The row of `/migrate` in `.claude/reference/commands.md` carries
  `--comments` and what it does, the layout of the engine's root names
  the table of prefixes among the files of `.claude/reference/`, and
  CLAUDE.md, Repository layout, names `recipes/readme.md` and
  `recipes/release-notes.md` in the layout of a thought project
  (FND.4860, FND.4870, FND.4880). For you: nothing to do; the
  reference files and CLAUDE.md name what the engine already has.

## 7.11 - 2026-11-15

### Changed
- The table of commands stands in `.claude/reference/commands.md` and
  the layout of the engine's root in
  `.claude/reference/repository-layout.md`, both moved there on
  2026-11-16 (SOL.0640, SOL.0950, FND.4760, FND.4780). For you: look a
  command or a file of the engine up in `.claude/reference/`, or ask
  `/man`.
- A rejected finding is not raised again, as CLAUDE.md, Isolated
  reviewers, has it; the critic's contract drops its exception, and
  the check's contract cites `templates/ledger.md` for the state words
  (FND.4240). For you: a finding you rejected stays rejected at the
  next run of any reviewer.
- More rules are stated once and cited from their owners: the order of
  the Waiting list in `templates/ledger.md` alone, Handing over cited
  by the work skill and the definitions of the BRD and of the user
  stories, the BRD check and the comments of `templates/brd.md` citing
  the BRD's definition, the `output:` comment of the presentation
  skeleton citing `templates/recipe.md`, the research skill citing the
  headers of `forge-engine` and `forge-cite`, the docs writer citing
  its contract, and the two reviewer contracts naming the directory
  and `forge-report` for a report's name (FND.2880, FND.4210,
  FND.4220, FND.4790, FND.4800, FND.4810, FND.4820, FND.4850). For
  you: nothing to do; a rule you look up stands in one place.

### Fixed
- `forge_docs.py` strips a pair of quotes around a whole header value
  and keeps a quote that only ends or only begins the value, so that
  the ledger's Research table no longer drops the closing quotation
  mark of a `derived_from`; its test with it (the operating layer).
  For you: a research note whose `derived_from` ends in a quotation
  reads whole in the ledger.

## 7.10 - 2026-11-13

### Fixed
- `templates/history.md` cites the intent's definition for the rules
  of a thread again, the change of the same day taken back: one line
  of the comment had made a finding of every history companion, and
  the old citation still leads to the skill (the operating layer,
  SOL.0960, FND.4750). For you: the light check does not report your
  history companions for the comment they carry.

## 7.9 - 2026-11-13

### Changed
- A thread is born on the principal's command only, also where Claude
  writes it from a document or from his own synthesis; Claude may say
  that a matter deserves a thread and never opens one on his own
  judgement (POS.0120). For you: no thread appears in your project
  without your word.
- A thread may concern a recipe, a work product or any other document
  of the project, not an artefact alone, and a thread born or closed
  in a project that has no intent yet is recorded in the history of
  its brief (POS.1680, POS.0120, POS.1080). For you: `concerns` in a
  thread's header takes an artefact as `/forge` names it or a document
  by its path.
- The thread skill is brought to the positions: the birth of a thread
  names what will close it and says how an existing thread on the
  matter is continued, work that changes a document runs by its
  definition and what was decided is written there before the thread
  closes, a thread that closes gets a last dated paragraph saying how
  it ended, the header of a thread is described in the template
  alone, and the form of sorting a project's threads is no longer
  prescribed (the operating layer, SOL.0960). For you: a closed
  thread reads as the archive it is, and what it decided stands in
  the document it concerned.
- The map of `/forge` names the threads something waits on and the
  high ones and counts the rest, the full list being `/thread`'s (the
  operating layer). For you: the map shows the threads that press, and
  `/thread` shows them all.
- The light check is brought to the header of a thread as it now
  stands (SOL.0960, POS.1680). For you: nothing to do.

## 7.8 - 2026-11-12

### Added
- A thread's header carries three more fields, `owner`, `priority`
  (`high`, `medium` or `low`) and `blocks`, a short name of what waits
  on the thread; a thread without a priority is read as medium and one
  without an owner as owner not said, neither a finding, so that no
  project need be migrated (POS.1680, SOL.0720). For you: give a new
  thread its priority and, where something waits on it, what; your
  existing threads stand as they are.
- The rules of a thread stand in the skill `/thread`, moved there from
  the intent's definition, since a thread is born outside `/forge
  intent` too (SOL.0960, SOL.0720, THR.0870). For you: the threads of
  a project are worked through `/thread`.

### Changed
- What a thread is and what it holds is said in full: one matter of a
  project set aside to be taken up later, a task, a question, a
  decision to make or an idea, with what is known of it while it is
  unsettled, the plan of a change under way among it; not a second
  matter, which is a thread of its own, and not what has been decided,
  which goes into the artefact it concerns (POS.0120). For you: a
  thread may carry a new direction or a new feature with its plan, and
  a decision leaves it for the document it belongs to.
- The priority of a thread says when the matter is taken up, not how
  much an item binds; the priorities of items stay rejected (POS.1680,
  REJ.0050). For you: a priority belongs to a thread, never to a
  requirement.
- The ledger lists the open threads in the order of what waits and of
  priority, each with both in brackets (SOL.0680). For you: the top of
  the list is what something waits on.
- A request in free words is the command: what you ask for runs
  through its definition as if you had typed it, and what runs only on
  your word still does; a skill holds whenever its situation arises,
  not only after its command (POS.1070). For you: ask in your own
  words and the forge works by the same definition as the slash
  command.

## 7.7 - 2026-11-10

### Changed
- A pull request says in its description what it changes and why, item
  by item, and what was run, so that whoever merges it judges it
  without reconstructing it from the diff; one that does not is sent
  back to be described (POS.1440). For you: describe your pull request
  item by item and name what you ran.
- A pull request carries one matter and whatever that matter needs,
  never several unrelated changes; a second matter is a second pull
  request (POS.1440). For you: send unrelated fixes as pull requests
  of their own.

## 7.6 - 2026-11-10

### Added
- `scripts/forge-record.py`, with its test, appends every record of a
  history and every decision; CLAUDE.md, Versioning & status and
  Repository layout, names it, and the author is read by one function
  that `forge-migrate` shares (SOL.0950, the operating layer,
  THR.0880). For you: a record of your project's history or a decision
  is written through the script, never by an edit.

### Changed
- The end of an append-only file, a history or the decisions, is found
  by a mechanism and never by hand, after a record was placed above
  the last line (POS.0310, THR.0880). For you: the order of a history
  is the order of its changes, which the search of a history and the
  ledger read.

## 7.5 - 2026-11-10

### Changed
- The intent says what is wanted and why, and the mechanism is left to
  the solution design: the scripts, the files, the git commands and
  the order of steps are cut from twenty-five positions and stand in
  the design, as the check `boundary` found them in its first run
  (POS.1390, POS.1200, POS.1710, POS.1690, POS.1880, POS.1740,
  POS.1610, POS.1600, POS.1100, POS.1530, POS.1540, POS.1790,
  POS.1970, POS.1870, POS.1450, POS.0550, POS.1930, POS.1950,
  POS.1960, POS.1170, POS.0590, POS.1890, POS.1570, POS.1590,
  POS.1900, SOL.0730, SOL.0870, SOL.0800, SOL.0530, SOL.0840,
  THR.0640, CHL.0640, FND.4410 to FND.4660). For you: nothing changes
  in how the engine behaves; a position you read carries the stance,
  and how it is built is read in the solution design.
- The way to a position, its trials, measurements and earlier dates,
  is moved from the positions and from the parts of the design into
  their histories, each item keeping the one date of its present
  shape, the stance unchanged (FND.2760, FND.4670, FND.4690, FND.4700,
  FND.4710). For you: why an item changed is found through `/history
  <ID>`, not in the item.
- What is designed stands in the solution design, whole enough to
  build from, never only in the file that realises it; the cost, the
  same detail in the design and in a script's header, is accepted
  (POS.1400, POS.1420, DEC.0490). For you: a solution design of your
  project carries the detail of a part, and a file's header may repeat
  it.
- A change of how the forge behaves that touches both repositories,
  the engine's and the forge's own project's, is merged in both or in
  neither, in one sitting, never with a release between the two
  (POS.1980). For you: as a user nothing; as a contributor, send the
  two halves of such a change together.

## 7.4 - 2026-11-10

### Added
- The check `boundary` reads an intent with its solution design and
  reports where the division between them does not hold, each move
  proposed in full; it runs on the principal's word, and the division
  is kept by a check run again and again rather than by one pass by
  hand (POS.1140, POS.1390, CHL.0640). For you: after a round on the
  intent of a project that has a solution design, `/check boundary`
  tells you what belongs in the other document.

## 7.3 - 2026-11-10

### Added
- The format of a picture is its recipe's, the principal's choice
  recipe by recipe: mermaid inside the Markdown, or `png`, drawn by
  its renderer with the width stated in the recipe and the height
  following from the content; further formats may be added (POS.0590,
  SOL.0940). For you: where mermaid cannot draw the picture you want,
  name `png` in the recipe and give its width.

## 7.2 - 2026-11-09

Nothing for the user of the engine.

## 7.1 - 2026-11-08

### Changed
- A tag of a release goes on both repositories, the engine's and the
  forge's own project's, with one name, so that one release is one tag
  in both; `forge-save` tags both where `forge` names two, with its
  test (POS.1980). For you: as a user nothing, the tag you pull to is
  the engine's; whoever develops the engine finds the same tag on the
  project beside it.
- The operating layer states more of its rules once, the pass after
  the tag `v7`: `/forge` owns how the files of an artefact are made,
  `templates/recipe.md` owns `languages:` and `output:`, `/check` owns
  how a report is filed, with `/critique`, `/challenge` and
  `/document` filing as it does, CLAUDE.md, Isolated reviewers, owns
  how a filed finding is reported and the rule of isolation and of
  instance facts, the `/history` rule stands once in CLAUDE.md, and
  the line on what waits on GitHub is relayed by `/pull` and `/forge`
  as the script prints it (the operating layer, DEC.0460, FND.2890,
  FND.4190 to FND.4300, FND.4340). For you: nothing to do; a rule you
  look up stands in one place and is cited from the others.

### Rejected
- A global ignore of the Office lock files per machine, registered by
  `/setup` and reported by `forge-status` when missing, is dropped: it
  would not travel with git, every clone depending on its owner
  remembering a setup of his own (REJ.0550, DEC.0470). For you: the
  line travels in every project's own `.gitignore`, and `/setup` asks
  nothing for it.

## 7.0 - 2026-11-08 - approved

This major closes the forge's own project as a repository of its own
beside the engine, so that a user clones the engine alone, and is the
point to pull to, `v7`. Between 6.0 and 7.0 the scripts came under
test, pytest on a synthetic fixture with CI on Linux and Windows at
every push, the user stories became a layer of the chain below the
BRD, built by another person in a clone of their own and taken in
from the first merge request of two people, pull request #8, the
requirement verb became a rule of kind, an obligation in the
indicative in the artefact's own language, what waits on GitHub came
to be read into the map, and the code of conduct and the security
policy became the two fixed files of the root. The test of a major
ran on 2026-11-08 and was settled at 6.24, the check
`single-source-of-truth`, both critic lenses and the challenge `cto`,
the parked items whose condition had come walked; the major approves
the intent as the record of what the principal holds at this date,
the solution design staying a draft at 0.64 and the brief `next-gen`
pending, with the cut between the intent and the design, the re-test
of the walls and the single-source findings of the operating layer
carried into 7.x knowingly (DEC.0440, DEC.0450, DEC.0460) and the
open threads open. The sections of 6.1 to 6.21 and the records of
6.22 to 6.24 are folded here; the detail per version stays in
`projects/forge/10-intent.history.md` and
`projects/forge/40-solution-design.history.md`.

### Action required
- Version 7 approved: the forge cut out and tested (POS.0300,
  POS.1980). For you: `v7` is the point to pull to once released; a
  user does nothing more, `projects/forge` leaves his tree at the next
  pull of the engine; whoever develops the engine clones the forge's
  own project beside it once, `/import-project
  https://github.com/pche-broken-artist/forge.git`.
- every existing project anchors the three lines of its .gitattributes
  by hand or at its next migration
- /document regenerates docs/use/look-up-a-command.md and
  reference/commands.md at the next run; the README is re-rendered at
  the release.

### Added
- The forge's own project, `projects/forge`, is a repository of its
  own at `https://github.com/pche-broken-artist/forge`, public under
  the same account as the engine, born clean with one commit naming
  the engine commit it was cut from, with `templates/gitattributes`,
  its own `.gitignore`, a copy of the engine's LICENSE and a README of
  its own as the render of `recipes/readme-project.md`; the engine is
  what a user clones and no project, its `.gitignore` ignores
  `projects/*` whole but for the directory's own `README.md`, the one
  file that says what belongs there, and its `.gitattributes` keeps
  the three root files and `docs/**` alone; the scripts ask git two
  questions in place of the old exception, whether a project is a
  repository of its own and whether the engine tracks it, and in the
  commands of git `forge` names the whole, `forge-save` two commits
  with the tag on the engine alone, `forge-branch` and `forge-status`
  both, the root renders still landing in the engine root by their
  `output:`; eleven tests on a throwaway engine prove the word before
  the cut and after it; the cut was rehearsed on a copy of the engine
  with bare repositories as false origins, where the one surprise was
  the identity, which git resolves by the origin's host, so the remote
  is added before the first commit (POS.1980, POS.0760, POS.0940,
  POS.1690, THR.0780, DEC.0420, SOL.0930, SOL.0500, SOL.0510,
  SOL.0680, SOL.0730, SOL.0900, FND.4160, the operating layer). For
  you: a user clones the engine alone and nothing he runs reads the
  project; whoever develops the engine brings `forge` in beside it
  once with `/import-project`, and a release of the engine lands in
  two commits.
- The scripts have tests: `tests/` at the engine root, run with pytest
  from the engine root through `/test`, the one door, `python -m
  pytest` the command it runs; pytest is the one thing a contributor
  installs beyond `python`, and a user of the engine installs nothing;
  in proportion, enough to catch what a change of a script breaks, no
  coverage figure as a target; tested are the deterministic cores, the
  front-matter, the records of a history, the git hook's judgement
  over a command, the ledger made from the documents, the light check
  as a program, then the git scripts on the fixture, status, save,
  branch, pull, the step of a conflict and the ways of merging, and
  what calls pandoc, markitdown or the model for its failure without
  the tool; the git hook's built-in cases became the first test and
  its `--test` flag went (POS.1930, SOL.0900, THR.0790, `pytest.ini`,
  `tests/conftest.py`, the brief `tests`). For you: run `/test` after
  a change to a script; as a user you need nothing new, as a
  contributor `pip install pytest`, and a pull request on a script
  carries its test.
- The fixture is synthetic: `tests/fixture`, a thought project of the
  current shape with a made-up subject, one of each kind of document
  the scripts read, `fixture: true` in its project file, never a copy
  of a real project and never under `projects/`; a test works on a
  copy of it in a temporary directory, as a repository with a bare
  origin beside it where the test needs git, and the fixture itself is
  never changed; it conforms to the light check, so a template it no
  longer follows turns a test red (POS.1940, SOL.0830, DEC.0410). For
  you: a change to a template is proved by `/test` on the fixture, and
  no content of a real project enters the public engine.
- A script takes a project by its slug or by the path of its
  directory: a bare word is a slug and means `projects/<slug>`,
  anything with a separator or absolute is the directory itself; the
  project's name is the `project` field of its project file, the
  directory's name without one; one resolver,
  `forge_repos.project_path`, every script through it, `forge-status`
  by one repository as well; the commands of the forge call by slug as
  before (POS.1950, SOL.0620, DEC.0410). For you: `python
  scripts/forge-status.py <slug>` works as before, and a path reaches
  a project anywhere on the machine.
- The tests run in CI, GitHub Actions at every push and pull request
  of the engine, Linux and Windows, Python 3.8 and the newest, macOS
  not until someone asks for it; the git tests run git with an empty
  global configuration and no system one, the identity set in the
  throwaway repository alone, so that the user's guard, his stanzas
  and his registration of the merge driver change nothing, the
  registration tested by its presence and by its absence (POS.1960,
  `.github/workflows/tests.yml`). For you: a pull request on the
  engine is tested on both platforms before it is read, and your own
  git configuration never bends a test.
- The user stories, `35-user-stories.md`, are a layer of the chain
  below the BRD and above the solution design: the parent broken into
  behaviour seen from the outside, what the user or the business sees
  happen and under which conditions it is accepted, so that the
  stakeholders approve them as a whole, the delivery builds from them
  and the testers write their test cases from them; their parent is
  the BRD, or the intent where the change is small; handed over by
  default, Claude returns first the cut, the name of every story with
  what it covers and the items of the parent no story serves, and only
  on the cut agreed drafts the whole stories, walked story by story;
  built by a user of the forge in a clone of their own and accepted
  into the engine from pull request #8 (POS.1990, POS.2000, SOL.0920,
  the Essence, POS.1310, POS.1400, the user-stories definition and
  template). For you: between a BRD and a solution design your project
  may carry user stories, worked with `/forge user-stories`, and the
  solution design is derived from them where they exist.
- The shape of a story: one prefix of its own, US; a heading
  `US.NNNN - <name>`, a free sentence carrying who wants it, what
  happens and why, its acceptance criteria as bullets in the
  indicative, one behaviour each, and then only the parts it has under
  fixed English labels, `Edge cases`, `Risks`, `Note`, `Questions`,
  `Reference`,
  Reference the one part every story has; no vague word in a
  criterion, no priority, no estimate, no technical solution
  (POS.2010, POS.0230). For you: a story is read by its ID like every
  item of the chain, and a story that lacks a Reference or carries a
  priority is a finding of the check.
- The reviewers of the stories: no new critic and no new persona,
  `clarity` reads them with their Story style, `essence` compares them
  with their parent, and the check `user-stories` verifies the
  mechanics, every in-scope item of the parent served or said not to
  be, every Reference to an item that exists, the parts in their order
  and none empty, questions with an owner, risks with a mitigation or
  consequences, no vague word or conditional in a criterion; the
  export the instance hands over, pasted into a wiki or a tracker, is
  a render of the genre `user-stories-export`, one heading per story
  with its parts on lines of their own, which leaves out every POS,
  since a paste of a table ran each story into one paragraph
  (POS.2020, POS.1990, POS.0770, SOL.0920). For you: run `/check
  user-stories` after a pass of `/forge user-stories`, and compose the
  export with `/recipe user-stories-export`.
- `forge-status --remote` also asks GitHub, through `gh` on PATH, for
  what waits there outside git, the open pull requests and the
  discussions nobody of the repository has answered, each with its
  number, title, author and date, a pull request with the count of
  files it changes; the `/forge` map and `/pull` say it as a fact
  beside the state of the branch, with one offer, look at it before
  anything is written into the project, and whatever keeps it from
  reading, the line says so and the map goes on; the forge reads it
  only and merges, answers and closes nothing (POS.1970, POS.1490,
  POS.1710, SOL.0910, SOL.0510, `forge_repos.github_waiting`). For
  you: with `gh` installed and signed in, the map tells you on the
  morning it arrives that a pull request or a discussion waits on your
  repository; without `gh` the line says it could not read, and
  nothing else changes.
- Two fixed files at the engine root that are no render and derive
  from nothing in the chain: `SECURITY.md`, the security policy, the
  principal's own text, a problem reported through GitHub's private
  vulnerability reporting with the profile CONTRIBUTING names as the
  fallback and never a public issue, an acknowledgement within seven
  days, a fix or a decision told to the reporter first, supported the
  latest release on `main` only; and `CODE_OF_CONDUCT.md`, the
  Contributor Covenant 3.0 word for word under its own licence CC
  BY-SA 4.0 named in the README beside CC BY 4.0, its reporting
  sentence pointing at the private way of CONTRIBUTING; neither has a
  companion, a row or a check, and a change to either is the
  principal's word (POS.1920, the Repository layout of CLAUDE.md,
  `research/2026-11-01-code-of-conduct-on-github.md`). For you: report
  a security problem through the repository's private vulnerability
  reporting, never in a public issue, and read the code of conduct
  before you take part.
- `/release --auto` runs the whole release through and stops only at
  a serious thing, never past the tag of a major: it asks once, before
  anything runs, whether the documentation runs, the default yes, runs
  the checks and their agents without asking, and stops once more
  before the save with one proposition, what it fixed, the delta of
  the renders and the drafted message, the push on the principal's
  word; a release by hand offers `/document` as before (POS.1100,
  POS.1450, THR.0770, FND.3530, CHL.0700, the release skill, the
  Commands row). For you: a release becomes one command that pauses
  at its start for the documentation, at its end before the push, and
  in between only where something serious is found or a major is
  tagged.
- `.mailmap` at the engine root maps the author's names of the history
  to one handle, git's own mechanism, no rewrite of the history (the
  operating layer, THR.0790, the Repository layout of CLAUDE.md). For
  you: `git log` and `git shortlog` show one author where the history
  carries several names; nothing in your projects changes.
- Any file in `renders/` and `published/` that no recipe names is your
  own, derived by hand from the forge's files - a copy under a new name
  that you edit, a PDF saved from Word or PowerPoint, an HTML of a
  diagram - kept in git with no companion, no row and no check, and
  the forge never reads, overwrites or raises it (POS.1910). For you:
  keep your own exports beside the forge's files freely, and copy a
  forge file first when you want to change it, since the forge's own
  file stays untouched by hand.

### Changed
- The requirement verb is a rule of kind: an item of an assignment or
  a BRD is an obligation in the indicative, never a conditional, a
  permission or a wish, never MoSCoW; `shall` / `shall not` holds
  strictly in English, for the group's standard, an artefact in
  another language takes that language's own verb of obligation, the
  forge naming no word of it, and `shall` leaves the notation that is
  English throughout (POS.0250, POS.0110, THR.0810, THR.0540; CLAUDE.md
  prime directive 6 and Requirement style, the assignment and the BRD
  definitions). For you: an assignment or a BRD in your project's
  language is written with that language's own verb of obligation,
  and only an English one says shall.
- A TBC of a BRD is defined once, in Open questions; a BR or an NFR
  that rests on it cites it in brackets; the slot under a group leaves
  `templates/brd.md`, and the rule stands in the Requirement style of
  the BRD definition (THR.0800, the BRD template and definition). For
  you: a BRD no longer carries one open question twice, and the ledger
  no longer reports a TBC as defined twice.
- Prefixes of two letters are allowed: BR and UC already had two and
  US joins them; the scripts were the one limit and were widened, the
  ledgers of three projects unchanged (POS.0220, POS.0230). For you:
  an ID prefix is two or three letters, and the ledger reads both.
- The items of the user-stories layer were renumbered at the merge of
  pull request #8, POS.1990 to POS.2020 from POS.1930 to POS.1960,
  SOL.0920 from SOL.0900 and FND.3890 from FND.3820, since the
  engine's main had given those numbers to the tests in the same days,
  the younger renumbered; the contributor's rounds folded into this
  version, their records kept with their handle and dates (POS.0220,
  POS.1990, SOL.0920, FND.3890). For you: cite the user stories by
  their numbers of today; the records keep the old ones.
- A finding of a filed report that clashes with another finding's
  number at a merge is renumbered in the report itself, the one
  exception to a report's immutability, with its record in the
  history that says the clash and the old number (POS.0220, FND.3910,
  DEC.0430, the project check at the release of 6.21). For you: when
  two reports of one project carry one finding number after a merge,
  the younger report is edited to the new number and the record says
  so; nothing else of a filed report is ever edited.
- The first merge request of two people on the engine: the branch
  fetched onto the integrator's clone by his own hand, `git fetch
  origin pull/8/head:pr-8`, GitHub holding the head of every pull
  request on the origin; who owns that step stays open (FND.3580,
  DEC.0390, the operating layer). For you: to merge a pull request on
  your own clone, fetch its head from the origin that way and merge
  with git itself; the forge has no door of its own for it yet.
- A change of behaviour that touches the engine and the forge's own
  project goes as two pull requests, both or neither, the project's
  first and the engine's second, no release between (SOL.0930, the
  recipe contributing 0.10). For you: as a contributor, open the pull
  request on `forge` before the one on the engine, and expect the
  integrator to merge both or neither.
- Maps and rosters stay Claude's to start, and a run of a reviewer or
  a research is started on the principal's word, unguarded because the
  word is in the procedure; the sentence had counted the four reviewer
  commands among what Claude starts, against POS.0400 and POS.1140
  (POS.1090, FND.4070). For you: `/critique`, `/challenge`, `/check`
  and `/research` run on your word; their rosters Claude may show you
  unasked.
- The harness field `disable-model-invocation` is dropped from the
  thirteen guarded commands: it did not make Claude wait for the
  principal's word, it made him replay `/save`, `/document` and
  `/ingest` by hand outside the skill, unseen, until the mimicry was
  his standard; on the word the skill is invoked, never mimicked, and
  the guard is conduct, Step by step and the wall on git (POS.1090,
  SOL.0110, THR.0790). For you: a command that writes still starts on
  your word only, by slash or asked in words, and Claude invokes the
  skill itself instead of replaying its steps.
- The remote read of `forge-status --remote` is GitHub's for now,
  through `gh`; a project on another host gets the one line that it
  could not be read (POS.1970, CHL.0720). For you: on another host
  than GitHub the map says the remote could not be read and goes on;
  nothing else changes.
- The test of a major walks the parked items whose condition has come
  before the tag, so that a parking expires by a word and never by
  silence (POS.0300, CHL.0730, DEC.0440, DEC.0450). For you: at the
  release of a major, every finding or challenge parked until that
  major is put to you once more before the tag.
- A position of an intent written or rewritten carries one date and
  no trial, count or plan; the way to it goes into its record
  (POS.0120, FND.2760, the Course of the intent definition). For you:
  at the next `/forge intent` a position you rewrite gives its dates,
  trials and counts to its history record, where `/history` finds
  them.
- Every project's `.gitignore` from `templates/gitignore` keeps the
  ledger and the Office lock files out of git, the want of the dropped
  brief `pptx-gitignore` carried into the intent; the engine's list of
  attributes stands without the lines of `projects/forge`, which left
  it at the cut (POS.1690, FND.4170, DEC.0470). For you: nothing to
  do; the intent says what `templates/gitignore` already does.
- A work specification follows the artefacts in language, its file in
  the language its `## Making` says (POS.0060, FND.4130). For you:
  nothing to do; the intent says what CLAUDE.md already says.
- The checks and the ledger pass over your own files in `renders/` and
  `published/`, as `check-light` and `check-project` already did, the
  ledger reading only the files the recipes and the published
  companions name; the two fixed files of the root stand among what a
  user clones, kept by hand, no companion, no row, no check
  (SOL.0330, SOL.0680, SOL.0500, FND.4140, POS.1910, POS.1920). For
  you: nothing to do; the solution design says what the checks already
  do.
- The reader of the documentation map is among the cores tested,
  `tests/test_docs_map.py`, as the brief named it and the build had
  left out; the workflow runs the newest Python as `3.x`, resolved at
  each run, and its token is held to `contents: read` (POS.1930,
  SOL.0900). For you: nothing to do; a change to the map's reader
  turns a test red, and CI needs no hand when a new Python arrives.
- Portability is verified by the run of the tests in CI on Linux and
  Windows; the conversions are tested for their failure without the
  tool, and the per-prompt hook is a writing rule still (POS.0830,
  SOL.0620, CLAUDE.md Portability). For you: what runs on Linux is
  now said by CI, not by one user's run of October.
- A release of the engine runs the tests through `/test` before any
  check, a red test stops it, a missing pytest goes on only on the
  principal's word; a save never runs them (POS.1100, the release
  skill). For you: `/release` of the engine stops at a red test, and
  `/save` is as fast as before.
- The promise to two people on one project is verified by the tests
  on copies of the fixture, run by `/test` and in CI, no longer by
  hand on a project made by hand; the skip of a bare `/save` over a
  fixture project is dropped, since the fixture is no repository under
  `projects/` (POS.1750, POS.1590, SOL.0830). For you: nothing to do;
  `fixture: true` no longer makes a bare `/save` skip anything.
- The published companions are `ours` and the published files
  `binary` at a merge, never merged, as the list of the ways of
  merging has it (POS.1560, POS.1690, FND.3590). For you: nothing to
  do; the intent says what your `.gitattributes` already does.
- What `/document <slug>` reads for a project other than the engine
  is said in the intent, carried from the planner's definition; what a
  project wants documented beyond it is not a setting of its own
  (POS.1450, THR.0590, FND.3640). For you: the first `/document
  <slug>` on a project remains the test, and no setting of yours is
  read for it.
- The example of `forge-branch` is brought to the script's arguments,
  `forge-branch <slug> <name>` and `forge-branch <slug> main`
  (POS.1110, FND.3680). For you: call `forge-branch` with the slug
  first, as the script has always taken it.
- The group's standard the BRD leans on is a library document of the
  instance where it has one, and the fork the BRD was inspired by is
  named without its builder; no instance is named (POS.1800,
  FND.3650). For you: nothing to do; the engine names no organisation.
- The BRD definition's head points at POS.1800 with POS.1810 to
  POS.1850; the research skill's step 3 names the engine as `<name>`
  like its step 5; `forge-check.py`'s header says the trial of
  THR.0530 became the light check's mechanical clauses; the
  walkthrough skill's date is dropped; CLAUDE.md's layout comment
  names the driver's settings with the driver (FND.3650, FND.3670,
  FND.3680, the operating layer, the documentation run of 2026-11-01).
  For you: the pages take the corrected wording at the next
  `/document`.
- Every release runs in one order, the documentation before the
  README and the release notes, so that the README reads the index
  just made, and the save at its end runs without a second light
  check, the release's own checks being the condition (POS.1100, the
  release skill). For you: a release no longer repeats the light
  check at its save, and the README never lags behind the
  documentation.
- `docs-state.py` hashes the generator with its whitespace
  normalised, so that a re-wrap of the writer's definition or of the
  documentation contract regenerates no page (SOL.0460). For you: a
  change of line breaks alone in the generator no longer remakes
  every page at the next `/document`.
- `/forge <state>` on a library stops: a library has no chain and no
  artefact to iterate (the forge skill, the documentation run of
  2026-11-01). For you: a target state asked of a library is refused
  with that word, not worked.
- The tag before a migration is taken through `/save --tag` (the
  migrate skill, the documentation run of 2026-11-01). For you:
  before `/migrate`, mark the state with `/save --tag <name>` rather
  than with a tag of your own.
- Nothing has run on macOS: portability there is a writing rule alone
  until a run says otherwise (POS.0830). For you: on macOS the
  scripts are written to run unchanged, but nobody has yet run them.
- How an engine's tool is installed and signed in is the tool's own
  documentation's (POS.1880). For you: for another engine's CLI, read
  its own documentation; the forge does not describe it.
- The pages of the documentation are written in the project's
  language, as its artefacts are, and the README is no longer held to
  English; a page is never mended by hand, since the next run writes
  it again; what a run cannot place is filed as a check's report in
  `reviews/` and settled by walkthrough (POS.1450, SOL.0460, prime
  directive 6, the documentation contract, the document skill). For
  you: a project in another language gets its documentation in that
  language, and the leftovers of a `/document` run reach you as a
  report, not as a list in the conversation.
- A recipe stays 0.x unless the principal names an integer, from
  which the count goes on; Claude never proposes one, and the integer
  is the principal's own mark, not an approval (POS.0810, Versioning
  & status, the Document kinds table). For you: you may give a recipe
  an integer version when you want to mark it; the forge neither asks
  for it nor reads it as a sign-off.
- Three rules now carry their reason: a source and a research note
  are immutable because each is a record of a moment the forge did
  not make, a document in a new version being a further file of a
  bundle of one origin (POS.1040); a reviewer runs on the principal's
  word alone because of tokens, and the word may be given once in a
  command's definition (POS.0400); engines and tiers are named, never
  versions, because a name means the newest of its kind and nothing
  changes when a version arrives (POS.1880). For you: nothing changes
  in how you work; the documentation can say why.
- `/man` takes a need said in free words, `/man <question>`, and
  answers it with the way the forge has for it, read in the run from
  the documentation's index and the pages it routes to, never from
  memory, cited by path; where the forge has nothing, the answer says
  so and marks what Claude would do without a mechanism as his own
  (POS.1190, SOL.0140, THR.0680, the operating layer). For you: ask
  `/man` how to do something in your own words, and the alias
  `/manual` takes the same question.
- A version given twice on two sides is found by the conflict of the
  two tails of the history, not by the `version:` line, which git
  merges silently when both sides wrote the same number (POS.1790).
  For you: when two people raised one document to the same version,
  expect the conflict in its history companion and settle it there in
  the step of a conflict.
- The per-prompt hook is counted at four lines of conduct since the
  line Decisions, the fourth worded as every question that asks you to
  decide, in the intent, the solution design and the hook's own header
  (POS.1170, SOL.0030). For you: nothing to do; the documents now say
  what the hook already repeats.
- `forge-status` reports a standing conflict without the row of an
  internal plan, which meant nothing to a user (the operating layer).
  For you: the line of a standing conflict names only what you need to
  finish it.
- Every question that asks you to decide closes with the verdict line,
  in a walkthrough or outside it, and only a question for information
  Claude lacks ends bare; the rule stands in CLAUDE.md, Step by step,
  in the walkthrough skill and as the hook's line Decisions (POS.0850,
  the operating layer). For you: a choice, an either/or or a question
  whether to write arrives as one proposition with Claude's
  recommendation, answered by a letter.
- The example of a use case in the BRD definition is made generic, "the
  Customer submits the order" (the operating layer). For you: the
  definition carries no example tied to one domain.
- A new engine of `forge-engine` is a row and its pair of functions in
  the script's table of commands, as the header of the script and the
  solution design now say (SOL.0870). For you: adding an engine means
  one row and two functions, nothing else in the script.

### Fixed
- The three root patterns of `merge=ours`, `README.md`,
  `RELEASE-NOTES.md` and `CONTRIBUTING.md`, are anchored with a leading
  slash in the engine's `.gitattributes`, in `templates/gitattributes`
  and in the fixture, with a test: a bare filename matches at every
  depth and, with `core.ignorecase`, in every case, so
  `recipes/readme.md` was taken as ours without a conflict at the
  merge of pull request #8 (SOL.0730, the operating layer). For you: a
  merge in your project no longer takes your side silently on a file
  that merely shares the name of a root render, once the three lines
  are anchored as the Action says.
- `/save` rebases only a diverged branch; a branch merely ahead, a
  merge commit among its commits, is pushed as it stands, after the
  contributor of pull request #8 found his save replaying the engine's
  thirteen commits one by one and stopping at a conflict once he had
  merged the engine's main into his branch; reproduced on the fixture
  in both roles, two tests red on the old script and green on the new
  (POS.1690, SOL.0780, SOL.0900, THR.0820, `forge-save.py`). For you:
  a merge made by hand, the integrator's of a branch into main or
  yours of the upstream into your branch, keeps its merge commit at
  the next `/save`.
- CLAUDE.md mended at the release of 7.0 by two fixes of the engine
  check made under `--auto`: Versioning & status names the one
  exception to the immutability of a report, the renumbering of a
  clashing finding in the file, and the layout comment of `.claude/`
  names what `settings.json` carries beside the hooks, the two denies
  of the user's sensitive paths and the attribution switched off
  (POS.0220, POS.1200, POS.1090, FND.4320, FND.4330, the operating
  layer). For you: nothing to do; CLAUDE.md says what the settings and
  the renumbering rule already do.
- The genres of `/recipe` are read from the directory of the skeletons
  and listed nowhere else, after the fifth genre `user-stories-export`
  was added without the roster following (SOL.0130, SOL.0120,
  FND.4110). For you: bare `/recipe` names every genre the templates
  carry, `user-stories-export` among them.
- The documentation planner writes the map in parts, the head and the
  first section first and every further section appended to it,
  after the map of the engine, some 2 500 lines, exceeded what one
  answer may carry and the write was cut off with nothing written
  (the operating layer). For you: `/document` on a large project no
  longer loses its map to a cut-off write.
- `forge-check.py` no longer raises a recipe's integer version as a
  fault, since a recipe takes an integer on the principal's word and
  nothing guards it (POS.0710, FND.3510). For you: a recipe you have
  marked with an integer passes the check.
- `templates/recipe.md` says how an `output:` path is read: relative
  to the project root, a leading slash meaning the engine root, the
  form the engine's own recipes use (FND.3550). For you: a recipe
  that sends its render elsewhere than `renders/` writes its path as
  the template now shows.
- The documentation map brought to its owners' wording: a version
  given twice, the start page's evidence, the install page's
  addresses, the placeholder ID of the state map, the inputs of nine
  entries; the planner's task names the open map findings; CLAUDE.md
  says what Claude Code is, which three files have no kind and that
  the integrator merges on his own clone (FND.3040 to FND.3070,
  FND.3110 to FND.3170, FND.3290, FND.3320, FND.3460, FND.3490, the
  documentation run of 2026-11-01). For you: the pages take the
  corrected wording at the next `/document`.
- The documentation map brought to its owners' wording once more at
  the run of 2026-11-08: the entry of
  `docs/extend/how-a-change-is-made.md` links
  `change-a-documentation-page.md`, the user-stories page takes
  `templates/recipe-user-stories-export.md` among its inputs, the
  intent page takes a thread's header from the intent definition and
  `templates/thread.md`, the entry of upgrade-the-engine names no
  check before the migration, every claim of a says has a carrier and
  the rule applies to every entry (FND.3600 to FND.3620, FND.3930,
  FND.3950, FND.4060, DEC.0380,
  `reviews/2026-11-08-check-documentation-2201-fcc8.md`). For you:
  the pages carry the corrected wording from this release's
  `/document` run.
- The description of the BRD definition no longer offers a BRD made
  from a source put in, which the forge rejects, and names its roster
  as a library document of the instance instead of a path of one
  instance (the operating layer, FND.3000, FND.3010). For you: the BRD
  is derived from the assignment or the intent, and a source put in
  yields a work product.
- CLAUDE.md mended after the rewrap of its long lines: the heading of
  Persistence (git) stands on a line of its own again, the per-prompt
  hook is said to repeat four lines of conduct, and `forge_check` is
  named among the shared modules in the Repository layout (the
  operating layer). For you: nothing to do; the file reads as before
  the rewrap.

### Rejected
- `shall` kept in an artefact of every language and turned into the
  language's verb by a render is dropped: two wordings of one
  requirement, a translation at every render, and the document the
  stakeholders approve would not be the one the chain holds
  (REJ.0540). For you: the artefact the stakeholders approve is the
  one the chain holds, in its own words.
- An environment variable naming the projects' root, read by the
  scripts for the tests, is dropped: a setting hidden from the
  command, where a path is an argument everyone sees (REJ.0510,
  DEC.0410). For you: a script takes a path, never a variable.
- A branch in the scripts for a test project lying in `tests/` is
  dropped: production code with a path only the tests take, the
  variable in another coat (REJ.0520, DEC.0410). For you: the scripts
  carry no path that only the tests take.
- The fixture under `projects/`, or a copy of a real project, is
  dropped: `projects/` is gitignored and a fixture there reaches
  neither a contributor nor CI, and a real project's content does not
  belong in the public engine (REJ.0530, DEC.0410). For you: the
  fixture lives in `tests/fixture`, and nothing of yours is in it.
- A help command of its own, `/howto`, is dropped: the forge explains
  itself through one door, and a second name for a question is one
  more thing to learn (REJ.0500). For you: every question about the
  forge goes to `/man`.

## 6.0 - 2026-10-25 - approved

This major closes how the forge is worked by more than one hand and
how far it reaches below the intent, and is the point to pull to,
`v6`. Between 5.0 and 6.0 one integrator and contributors came to work
on git with the step of a conflict and the hook between reading and
writing git, the ledger came to be made at read time and the threads
became files, with a migration to that shape, the BRD became a layer
of the chain, and research came to be planned before it is searched,
on two model families on your word, every citation opened. The test of
a major ran on 2026-10-25 and was settled at 5.38: every check,
`single-source-of-truth` included, both critic lenses and the
challenge `cto`; the major approves the intent as the record of what
the principal holds at this date, the solution design staying a draft
at 0.46, the cut between the intent and the design and the re-test of
the walls parked into 6.x (DEC.0310, DEC.0320) and the open threads
open. The sections of 5.1 to 5.35 are folded here; the detail per
version stays in `projects/forge/10-intent.history.md` and
`projects/forge/40-solution-design.history.md`.

### Action required
- Version 6 approved: the forge shared and grounded (POS.0300). For
  you: `v6` is the point to pull to once released; a project of the
  shape before the migration runs `/migrate` once.
- The first release of the brief `collaboration` changes the shape of
  the files of every project: the project file, headers without the
  fields that change, the state in records, threads as files, the
  attributes, the ledger made at read time and the migration with its
  door `/migrate` (SOL.0670 to SOL.0730, SOL.0800). For you: on every
  machine that holds the engine: `forge-pull`, then `/setup` for the
  registration of the merge drivers; then every project you keep, each
  on one clone: `/migrate <slug>` and `/save <slug>`, a project already
  migrated elsewhere `/pull <slug>`.
- The generator of the documentation, the writer's definition and the
  contract, is hashed with the inputs of every page, so that a change
  of the rule a page is made by regenerates every page made by the old
  one; the choice against a switch that forces a run is recorded
  (SOL.0460). For you: run `/document` in a new session; every page
  regenerates, as its hash changed.
- The specification of a work product is `work/<name>.spec.md` with
  its history `work/<name>.spec.history.md`, and the file keeps the
  bare name `work/<name>.<ext>` (POS.1520, SOL.0640). For you: an
  existing work product's specification and history are renamed to
  `.spec.md` and `.spec.history.md`, its file to the bare name, the
  ledger's Work row and the file's header with them.
- A change of the way or the why of a work product made in its file,
  its task, its inputs, its method or what it assumes, is carried into
  the specification in the same round; the states of the work and its
  wording are the file's alone (POS.1520). For you: the light check
  gains the rule; /work step 5 cites it.
- A project is a repository of its own only where git names its
  directory as the top (POS.0550, SOL.0510, SOL.0680). For you:
  solution design (SOL.0510, SOL.0680, SOL.0800, SOL.0830), CLAUDE.md
  Persistence, the skills import-project and migrate, the scripts, the
  reply in the issue.
- A project outside git is migrated the same (POS.1740, SOL.0800). For
  you: SOL.0800, the skill migrate, scripts/forge-migrate.py.

### Added
- The BRD is an artefact of the chain, `30-brd.md`, below the
  assignment and above the solution design: the business requirements
  that break the parent into rules the stakeholders of each area
  review on their own, behaviour agreed as a sequence, and qualities
  with their values from the stakeholders, so that the delivery can
  estimate and the solution design can start; its definition is
  `states/brd.md` with `templates/brd.md`, the fifth pair of the
  chain, and the dispatcher reads both (POS.1800, POS.1310, SOL.0850,
  SOL.0120). For you: `/forge brd` works the layer in a project that
  needs it; the company's content, the roster of areas, the roles,
  the systems and the publishing convention, lives in your instance's
  library, the engine carries a generic Map only.
- Three ways into a BRD: the assignment read with the intent and the
  threads, the parent of an item a REQ; the intent alone where the
  project has no assignment, the parent a POS; and a file you put in,
  registered as a source, which yields a work product in `work/` and
  never an artefact of the chain; the first two make `30-brd.md`, or
  on your word a work product in `work/` as a quick look (POS.1810).
  For you: on your word the draft is built automatically, the
  provenance map from the parent first and the items from it, what
  the parent does not answer left as a TBC with an owner or an ASM,
  Claude's own reading marked as his; a BRD wanted in the chain from a
  transcript starts with an intent handed over from the same file.
- Four prefixes of its own, BR, UC, DEP and NFR, in the ID scheme of
  CLAUDE.md; OOS, ASM, TBC and SCR reused; a BR and a UC cite their
  parent, an NFR its parent or its category; the Requirement style of
  the BRD is the assignment's made stricter, testability mandatory,
  one idea per item, a role as owner, no value nobody gave, `shall`
  for a BR and an NFR and the active voice for the steps of a UC
  (POS.1830, POS.0230, the operating layer). For you: an item's type
  is told by its prefix and never by a number range; the stricter
  rules are the definition's, CLAUDE.md points at them.
- What the forge cannot know, it names: no value of a quality the
  stakeholders have not given, no behaviour of a system Claude has not
  read, no rule of a standard he has not been shown; in their place a
  DEP or a TBC with an owner, and every pass ends with the list of
  what must be supplied from outside, divided into what the forge
  already holds, by path, and what must be fetched; the resource
  indexes of the project and of its libraries are an input of every
  BRD, and an ASM never answers a TBC (POS.1820). For you: a standard
  or a report lying in your `sources/` or in a library is never
  called unknown, and what a BRD still needs from the supplier, the
  systems or the operations is handed to you as a list, not written
  from imagination.
- The reviewers of a BRD: the challenger persona `business-analyst`,
  which reads the resource indexes first and hunts what only someone
  who knows the business and its world would see, and the check
  `brd`, which verifies the mechanics, traceability both ways, a
  parent on every item, the sections that may not be silent, terms,
  links and skeleton residue; no new critic, `clarity` reads a BRD
  with its Requirement style and `essence` compares it with its
  parent (POS.1840, POS.0420). For you: `/challenge business-analyst`
  and `/check brd` after a pass of `/forge brd`; the two critic
  lenses as before.
- The sign-off of a BRD happens outside the forge, by RACI where the
  company does it; the forge records your approval as an integer
  version and, in the BRD's Stakeholders section, the roles with
  their involvement, never names; a report for a third party is a
  work product, not a BRD (POS.1850). For you: a decision in
  `decisions.md` where you want the sign-off kept, not a rule; which
  artefacts a coding agent is given, you decide.
- A research is planned before it is searched: `/research` shows the
  plan first, the purpose, the perspectives, the assumptions with a
  premortem, what is left out, the cards, each one question answered
  by one kind of evidence from one kind of source, and the agents, and
  you confirm it in a walkthrough; `--deep` runs one isolated agent
  per card into a bundle `research/YYYY-MM-DD-<topic>/` with the plan
  and the synthesis at its head, `--quick` one card into one note, and
  without the word Claude proposes the depth with his reason
  (POS.1860, POS.1140, SOL.0860). For you: the questions of a research
  are seen and judged before they cost anything; a second round runs
  only for gaps the notes name and on your word, never a third.
- Two model families on one plan: `/research --deep --engine <name>`
  adds a second engine, which reads the draft plan and says what it
  misses, then takes every card whole on the same packet, the two
  answers laid side by side in the synthesis; independence is
  measured, the first engine's notes held until the second's return
  and the URLs and sentences they share counted by `forge-cite
  --independence`, and an engine named but unusable is said in one
  sentence and skipped (POS.1870, POS.0790, SOL.0860, SOL.0880). For
  you: the second engine is asked for by name, since the time and
  money of a research are your choice; agreement of two families is
  consistency, never validation, and one engine's quota is spent one
  or two runs at a time.
- The link to another engine is one script, `scripts/forge-engine.py`,
  with a table of engines over the engine's own CLI, Antigravity
  (`agy`) of Gemini's family the first row: the login is yours, made
  once in the engine's own tool, the forge carries no key, the engine
  works in a packet folder under `tmp/` under a profile of its own
  that denies the forge's tree and the shell, and a run that changed
  anything is refused (POS.1880, SOL.0870). For you: your own settings
  are left untouched; the research is the first job on the link, the
  reviewers on it are not yet built.
- Every citation is opened before a note is filed:
  `scripts/forge-cite.py` opens every URL a note cites and reads an
  arXiv page for its title, a dead page or a wrong title sends the
  note back to its agent once, and a page that did not answer is
  unverifiable and never counted as a failure (POS.1890, SOL.0880).
  For you: a finding that rests on a citation still failing is named
  in the synthesis as without support.
- `tmp/` at the engine's root is the one working folder of the forge,
  for the packets, envelopes and profiles of runs on another engine,
  the tasks of a documentation run, a check's report before it is
  filed, a dry ledger and the manifest of a migration; it is in git
  with its README and `.gitignore`, its contents never (POS.1900,
  SOL.0890). For you: nothing in it is a source of truth, and a run
  kept there for inspection is deleted by hand.
- `/migrate [slug]` is the door to `scripts/forge-migrate.py`: it
  recognises the shape of a project by its marks, runs only the steps
  that are missing, verifies each, commits nothing, takes a tag per
  project before it applies and undoes through `--undo`; it refuses a
  repository that is not clean, is behind its origin or is not on
  `main`, and runs on a project outside git as well, none of the
  refusals of git applying there (POS.1740, POS.0820, SOL.0800). For
  you: a project is migrated once, on one clone, and every other clone
  of it pulls; a project of the old shape is read, not written, until
  it is migrated; take a backup before `/migrate` on a project outside
  git, where `--undo` is refused and a run that stops midway is
  finished by running it again.
- Every project has a project file, `project.md`, written once at its
  creation and carrying `project`, `kind` and `language`, read wherever
  the ledger's header was read (POS.1590, POS.0060, POS.0960,
  SOL.0670). For you: the kind and the language of a project are set
  in `project.md`, no longer in the ledger.
- The ledger is made at read time by `scripts/forge-ledger.py` from the
  documents and is no longer kept in git; an unparsable file drops its
  row aloud and the save goes on; the script reports two items with one
  ID and a THR cited with neither a file nor a `closed` record
  (POS.1600, POS.1640, SOL.0680). For you: never edit `ledger.md` by
  hand; the map, `/ledger`, `/end` and the checks call the script, and
  the hand-kept ledger of a migrated project lies in
  `ledger.archive.md`.
- Waiting on principal is a rule, not a hand-kept list: the open
  threads, the TBCs the principal owns, the open findings of a critic
  and the open challenges, the parked ones under a heading of their
  own (POS.1620). For you: free text without an ID has no place there.
- Where the state is wanted on the remote, a release on main writes
  `renders/state.md` from the ledger script (POS.1650). For you: the
  ledger itself never reaches git.
- Threads are files, `threads/THR.NNNN.md`, with a header of `id`,
  `concerns`, `origin` and `status`; a thread closes by `status:
  closed` and a `closed` record in the intent's history, and a closed
  thread is immutable and is its own archive (POS.1680, POS.0120,
  POS.0310, SOL.0720). For you: `threads.md` is gone; a thread is
  opened, worked and closed in its own file.
- Every project carries a `.gitattributes` from
  `templates/gitattributes`, and every file has one of three ways of
  merging: composed text, the record files among it, which are the
  histories, the decisions, the resource indexes and the documentation
  map, merging as text; derived documents, the renders, the
  documentation and the published companions, under `merge=ours` and
  made again; and immutable files with unique names, the published
  files `binary`; the engine carries a list of its own (POS.1560,
  POS.1690, SOL.0730). For you: no driver is needed for the record
  files on any machine, a conflict in them is two tails kept both, and
  a render or a page in conflict keeps one side and is made again.
- A conflicting rebase is left standing by `/save`, the commit made and
  nothing lost: the script prints the files in conflict and the step
  that follows, `forge-status` says a rebase or a merge is in progress,
  and the step of a conflict lays both sides out as a walkthrough, one
  conflict one question, Claude writing the chosen wording and a
  `changed` record (POS.1710, POS.1490, SOL.0840, SOL.0780). For you: a
  conflict at a save is settled in the session; then `/save` again.
- `/save` refuses a repository with a rebase or a merge already
  standing before it stages anything, pushes a branch without an
  upstream, and `forge-save` pushes a clean repository that is ahead
  of its origin (POS.1710, SOL.0530, SOL.0780). For you: conflict
  markers are never committed, a clone switched to a branch has a door
  to the push, and commits left unpushed go out with the next `/save`.
- IDs stay one sequence per project with no blocks; two items with one
  number from any cause, a merge or otherwise, are the one exception
  to "never renumbered", the younger by its `created` record renumbered
  with a record and a thread renamed with it, reported by the ledger
  script, which never writes, and settled in a walkthrough (POS.1790,
  POS.0220, POS.1110, DEC.0270). For you: an ID clash is mended by
  you, never by Claude alone; the ASM and TBC items of a work
  specification take the next free number of the project.
- An ID takes a fifth digit beyond 9999, `POS.10000`, never a zero
  added to an existing ID, and IDs sort numerically (POS.0220). For
  you: no ID changes.
- A change of the operating layer that needs a test goes brief first,
  then the build and its test on the fixture, then the rounds of the
  intent and the design, never across a release; `/new-artefact`
  follows the same order where a new kind of artefact needs a trial
  (POS.1780, POS.1430). For you: the intent describes what is built at
  every release, and a kind that must be tried is built and tried
  before its positions are written.
- Every reviewer's report is named by its date, the time to the minute
  and four hex characters of a content hash, the name completed by
  `scripts/forge-report.py`, which refuses a name that ends in a run
  number, and through which `/critique`, `/challenge` and `/check`
  file (POS.1720, SOL.0810). For you: reports are named
  `YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md`; the names given before
  stay as they are.
- `/setup` registers `merge.ours.driver`, `rebase.backend`,
  `merge.renormalize` and `rerere.enabled` and offers
  `merge.conflictStyle zdiff3`, reading every key first and leaving an
  existing value, and writes your global git configuration, the
  identity, the guard and the registration, only through
  `scripts/forge-config.py`, which goes through `git config --global`
  and points an identity stanza to its file by a relative path; it
  adds the `Author` line to `CLAUDE.local.md` and offers an existing
  instance file the lines it lacks, on your word (SOL.0740, SOL.0150,
  POS.1050). For you: the handle in `Author` is the author of every
  record and is asked once; where your global git file moves with
  HOME, run `/setup` once in each place.
- `forge-status` reports the registration keys missing on the machine
  (SOL.0740). For you: a machine without the registration is said so.
- `/save --quick` leaves out the `light` check and nothing else, the
  message drafted and confirmed as always or given with `-m`
  (POS.1100). For you: a change settled in a round reaches the remote
  at once; `/release` keeps its checks.
- A bundle may grow: `/ingest --bundle <name>` adds one file at a time
  to a bundle born at its first file, each file immutable from its own
  registration and its role asked per file; a bundle that arrived whole
  refuses it, and a bare sweep offers an unregistered file inside a
  bundle for registration there (POS.0180, SOL.0230). For you: issues
  or minutes of one origin are kept as one growing bundle, its index
  saying which kind it is.
- A new document kind, **work**: an output of the project made with
  work of its own, the file holding the content and a specification
  beside it holding the way and the why, versioned with its history
  and approvable, worked through `/work <name> [slug]` (POS.1520,
  POS.1080, POS.0310, SOL.0640). For you: a model, an analysis or a
  worked task has its own home in `work/`.
- A recipe of the genre `screenplay`, the fourth genre, renders a
  screenplay of a terminal conversation, made into a video or the
  events of the player page by `scripts/md2video.py`, with no designed
  step (POS.1530, POS.0590, POS.0770, SOL.0650). For you:
  `/recipe screenplay` composes one; `/render` makes the file and
  `/publish` has no part.
- A recipe may render in several languages, `languages:`, the first
  primary, the rest translated in the same run, one render per
  language, `renders/<recipe>.<lang>.md` (POS.1550, SOL.0400). For
  you: a recipe with one language keeps `renders/<recipe>.md`.
- A project's recipe may send its file into the engine's
  `docs/videos/` by its `output:` path, the one public place, served by
  GitHub Pages and left alone by `/document` (POS.1540, SOL.0660). For
  you: read the file before the engine is saved; that is its clearing
  for the public.
- The command `/history <ID> [slug]` is born with its script,
  `scripts/forge-history.py`: the script gathers what the project
  holds of one item, its wording today, every record whose subject it
  is, the records of other items that mention it, the rows of the
  archive that mention it and every other place that cites it, and
  prints it as one wrapped timeline, taking the short form of an ID;
  Claude adds a few sentences of its own on top, marked as such, and
  nothing is derived from them (POS.1510, SOL.0630). For you: the
  command works on every project as it stands, and `/history <ID>`
  gives you the whole way to an item in one call.
- The forge looks at the remote and offers, it never pulls or merges
  on its own: the `/forge` map ends with the state of every repository
  against its origin, up to date, behind, ahead, diverged or no
  origin, each state with one offer, and the new command `/pull` pulls
  only a clean repository that is behind, and after a pull of the
  engine shows the Action required lines of these notes crossed and
  offers the checks (POS.1490, POS.1710, SOL.0180). For you: read the
  map's last line first, a state behind being a recommendation to pull
  before anything is written; take the upgrade through `/pull` from
  inside a session or through `forge-pull` as before.
- A session ends with `/end`: it says what lives only in the
  conversation and would be lost, an unwritten round, carried
  verdicts, a promise, offers the write, reports every repository with
  unsaved changes and offers `/save`, names stale renders as a fact
  and closes with one sentence saying whether shutting the command
  line loses anything; it writes nothing itself (POS.1500, SOL.0180,
  THR.0430). For you: end a session with `/end` and you know what
  closing the command line loses.
- `forge-status --remote` reports the state against the origin
  through a function shared in `forge_repos.py`, and `forge-pull`
  prints the state before, the state after and the commits between
  (SOL.0510). For you: the scripts say what they found and what they
  did.
- A thread on a third kind of project, `workshop`, which uses the
  forge's functionality without working on the artefacts of the chain,
  its unit of work a thread (THR.0750). For you: nothing changes yet.
- Threads on the course of the teaching videos (THR.0660), on a chain
  handed over whole for a small project where little is at stake
  (THR.0670), on a question put to the manual in free text,
  `/man <free text>` (THR.0680), and on what of a thread survives its
  closing (THR.0640). For you: nothing changes yet.

### Changed
- The verdict line `(a)ccept / (m)odify / (q)uestion / (r)eject /
  (p)ark` closes every step that needs your consent, a write, a run, a
  commit, a change of a setting, not only an item of a walkthrough;
  `(q)uestion` asks on the open item, nothing changes and nothing is
  written, and a message that says yes and asks a question is
  `question` (POS.0850). For you: answer with a single letter, and a
  yes that carries a question is answered and asked again.
- Before a run of several agents Claude says the model and the size of
  the run, and it runs on your word as a step of its own (the
  operating layer, CLAUDE.md, Step by step). For you: a costly run is
  never started unannounced.
- Reading git is open to Claude and the scripts in `scripts/` are the
  only door to a write: the deny rule `Bash(git *)` is replaced by a
  `PreToolUse` hook, `scripts/hook-git.py`, on Bash, PowerShell closed
  whole as before; the hook allows a reading verb, denies a write
  naming the script to use, and asks, over the whole command, for the
  commands that finish the step of a conflict, `git add`, `git rebase
  --continue` or `--abort`, `git merge --continue` or `--abort`, `git
  merge <branch>`, `git checkout --ours` or `--theirs` on a file; git
  inside `$(` is denied and the shell's redirections are stripped
  before a verb is judged (POS.0550, POS.1200, SOL.0520, SOL.0030).
  For you: Claude reads the state of git without a prompt, the
  finishing commands come to you as a permission question, and every
  commit, push or pull still goes through the scripts.
- The forge promises two people git, with its help at a conflict: one
  integrator and contributors, a contributor working and saving on a
  branch, the integrator merging on the server or through the step of
  a conflict; the engine's own project is an open-source repository
  whose issues enter as sources and threads and whose pull requests the
  integrator carries into the chain (POS.1750, POS.1770). For you: to
  contribute, open an issue or a pull request; a protected main is the
  normal case.
- Two windows of one person on one project are not solved by the
  forge: the answer is git's, a branch or a second clone (POS.1700).
  For you: a bare `/save` still commits every repository with changes,
  so keep one window per project or give the slug.
- A release, the documentation and a publish refuse a repository that
  is behind or diverged (POS.1710). For you: pull before a release.
- A header carries nothing that changes with a round: `date` and
  `last_change` leave the artefacts and the work specifications,
  `updated` and `last_change` the recipes, `updated` the indexes,
  `generated` and `previous` the documentation map, all of it derived
  from the history or from the run (POS.1570, SOL.0700, SOL.0200). For
  you: the date of a version is the date of its records; `version` and
  `status` stay.
- What only the ledger knew lives in records: the mining of a brief in
  the intent's history, a source's date and origin in its index entry,
  a finding or a challenge settled as a `closed` record, a work
  product's state in its specification's history, the provenance of a
  published file in a companion beside it, `published/<recipe>.md`
  (POS.1610, SOL.0690, FND.2230). For you: settle findings and mining
  by records; the ledger shows them.
- A record of state only carries the current version and does not
  raise it (POS.1630, SOL.0690). For you: a round that only closes
  findings after a check is no longer a version.
- The ledger script no longer promises to report a version given twice
  after a merge: git finds the case itself, the header's `version:`
  line conflicting whenever both sides raised it (POS.1640, POS.1790,
  SOL.0680). For you: a document raised to the same version on two
  branches shows up as a conflict at the merge, settled by whoever
  merges with the next number and one `changed` record.
- The ledger reads a TBC of the principal also in the BRD's shape,
  `(owner: the principal; blocks estimation: ...)` (SOL.0850, the
  operating layer). For you: the open questions a BRD puts to you
  reach Waiting on principal like the assignment's.
- `forge-status` reports a repository-local identity as a fact, the
  instance template gives a neutral handle as its example, and a write
  that finds no Author handle in `CLAUDE.local.md` stops before it
  appends a record and offers `/setup` (SOL.0550, THR.0720, POS.0950,
  POS.1050, the operating layer). For you: an instance without an
  Author line is stopped at its next write of a history record, not
  guessed for; run `/setup` to add the line.
- The analyst of a BRD works as the principal of a project of his own:
  a subject project has one principal, and the several hands of the
  integrator and contributors meet in the forge's own project
  (POS.1800, CHL.0660). For you: a BRD is worked in its own project by
  whoever writes it.
- The BRD's definition, template, persona and check mended from the
  critique of the first build and from the first trial before the
  layer was released: an NFR ends with its parent or its category, a
  TBC may carry `owner: unassigned` as a valid open state, a UC
  declares its parent in its Carries line and carries a trigger, a
  success outcome and a minimal guarantee, the entities with their
  states and their source system in the Map and the Terms table, the
  phasing by phase with the items carried and a `not phased` row
  where the parent forbids an order, ten categories of quality with
  safety, the stakeholders' involvement with responsible, the roster's
  signing roles walked into Stakeholders, a rule in a source-born BRD
  citing the principal's side only, and the persona narrowed to the
  world outside the parent (FND.2530 to FND.2620, POS.1360, the
  operating layer). For you: the shape of a BRD as the layer first
  reaches you; nothing of yours changes.
- The growth path names the BRD as a layer that exists, and a BRD
  before the solution design is no longer "one day" (POS.0700,
  POS.0450, POS.0100). For you: nothing to do; the rest of the growth
  path, integration intended and a strategy layer possible, is
  unchanged.
- A challenger persona, and a critic lens, may be sent to another
  engine over the link of `forge-engine`, the forge's own persona and
  contract composed and the report checked before it is filed;
  Microsoft AI Foundry is one engine among several, Gemini's family
  first, and a second engine beside the session model is no exception
  to the one model of the forge (POS.0800, POS.0790, POS.0930,
  SOL.0600, TBC.0030). For you: the link exists, the reviewers on it
  are not yet built (THR.0740).
- The thread on a second way of researching is closed: it arrived as
  depths and engines, not kinds (THR.0290, POS.1860, POS.1870). For
  you: `--quick` and `--deep` are the two ways.
- `/critique` and `/challenge` take as target any file of the project
  by its path, a work product with its specification; a reviewer that
  finds nothing to work on says so (POS.0400, POS.0410, POS.0420). For
  you: a plan or a work product can be challenged as an artefact can.
- The command, not the agent, numbers and files the report of every
  reviewer, `/critique` and `/challenge` writing its state as `/check`
  does; the agents write nothing (POS.1120, POS.1140, SOL.0300). For
  you: reviewers of any kind can run at once.
- `/ingest` asks "what is it for?" before the index entry is written,
  one question per source, a bundle one for the whole, and the entry
  carries the role from its birth (POS.1040, POS.0180). For you: the
  Role field is never left empty waiting for your answer.
- `/pull` and `/migrate` are among the guarded commands, since they
  change the disk, and the criterion that separates the guarded
  commands from the rest is stated: a guarded command changes files the
  moment it runs, with no round and no `write` in between (POS.1090).
  For you: they run on your word only, and you can tell of any command
  whether it does.
- The step after a pull of the engine is `/pull`, which shows the
  Action required lines crossed and offers the checks (POS.0940). For
  you: after `forge-pull`, run `/pull` instead of running `/check
  light` and `/check project` on each project by hand.
- The first release of the brief `collaboration` was built on `main`
  in one stretch, the way back the tag `pre-r1` (DEC.0230, THR.0620).
  For you: the tag `pre-r1` on the engine marks the state before the
  new shape.
- The fixture, the test bed of the forge's own tests, is one project
  made by hand, of its own and not tracked by the engine, and nothing
  skips it (POS.1590, POS.1750, SOL.0830, SOL.0670). For you: the
  forge's tests never touch a clone of your projects; a bare `/save`
  does not skip the fixture.
- A user runs the forge on Linux: the git scripts, the ledger and
  `docs-state` are verified there (POS.0830). For you: the
  conversions and the hooks are not yet verified beyond Windows.
- The documentation's rules are amended from the audit of 2026-10-11:
  the kind of a page says what content belongs on it and one rule has
  one home page; a generic example in the shape an owner defines, and
  a diagram from the owners, are mirrors, not inventions; a reason the
  inputs do not give stays off the page and is listed by the run; an
  input may be a named part of a file, hashed as that part; one voice
  on the pages, the full rule the documentation contract's (POS.1450).
  For you: About no longer restates the how-tos and the references, a
  page carries no reason its inputs do not give, and a change of one
  section or one item regenerates the pages made from it and no
  others.
- The generator is redrawn to those rules: inputs as files or named
  parts hashed as the part, the index from a line per entry and the
  reader paths of the map, one outline per kind of page and the
  version a page was made for, the contract owning the voice and the
  sentence and what never reaches a page (SOL.0460). For you:
  `/document` works as before; the pages it makes follow the amended
  rules.
- From the comparison of the second run of the redrawn generator with
  the audit's measurements M.01 to M.18: every page is reached from
  another page, the outline of a how-to names the heading "A worked
  example", and the contract's sentence makes an enumeration whose
  members carry a gloss a list and a rule, its reason, its exception
  and its purpose separate sentences (SOL.0460, THR.0630, the
  operating layer). For you: no page hangs from the index alone, and
  the pages have shorter sentences.
- The rule of Versioning & status cites `/history` instead of
  describing the search: this is the one way Claude reads an item's
  history before proposing a change to it (POS.1510, POS.0310). For
  you: the history is still never loaded whole; a proposal to change
  an item rests on the script's gathering, the same every time.

### Removed
- The second, third and fourth release of the brief `collaboration`
  are cancelled: the forge's driver for the record files, `/merge`, the
  worktree `projects/<slug>@<branch>/`, the version as a landing with
  its `+` records, `landed` and `v<base>+N`, the blocks of IDs in
  `ids.md` and the allocation over the branches, the conversion to one
  sentence per line, and the fixture script (POS.1580, POS.1660,
  POS.1670, POS.1730, POS.1760, SOL.0710, SOL.0750, SOL.0760, SOL.0770,
  SOL.0790, SOL.0820, DEC.0280). For you: none of these comes; the
  shape of the first release stands.
- The driver's key `merge.forge-records.driver`, never registered, is
  gone from `/setup`, `forge-config`, `forge-status` and `forge_repos`
  (SOL.0740). For you: the registration of `/setup` is `ours`, the
  backend, renormalize and rerere, with the offer of zdiff3.

### Fixed
- The positions keep only the date of their present shape, the way to
  them, the dates, counts and trials, moved into their records; the
  operating layer cut so that each rule has one owner, among them what
  holds for every isolated subagent in CLAUDE.md, Isolated reviewers,
  the guard on main only in CLAUDE.md, Persistence, and the research
  skill citing the headers of its scripts and its templates (POS.0120,
  FND.2760, FND.2850 to FND.2950, FND.2980, FND.2990). For you: to know
  a rule, read its owner; to know why a position stands, run
  `/history <ID>`.
- The solution design brought to the ledger made at read time and to
  the driver let go: the dependencies found as citations, the Work
  table made by the ledger script, no ledger row split out by hand, no
  page for the driver, the threads merging as text (SOL.0200 to
  SOL.0230, SOL.0640, SOL.0720, SOL.0460, FND.2750 to FND.2830). For
  you: the solution design describes the engine as it is.
- `/save` goes on with the step of a conflict when `forge-save` leaves
  a rebase standing, and reports when it refuses a rebase or merge
  already in progress (FND.2490). For you: a conflict at a save goes
  straight into the step of a conflict, both sides laid out for your
  decision.
- The scripts ask git once whether a project's directory is the top of
  a repository, never look for a `.git`, and run no git on anything
  else; a project whose top lies elsewhere, such as one linked into
  `projects/` from a subdirectory of another repository, is a project
  outside git whose files are written and whose surrounding repository
  is asked nothing; the `/forge` map asks `forge-status` the same, and
  the `project` check no longer checks it (POS.0550, SOL.0510,
  SOL.0680, FND.2500, GitHub issue #3). For you: such a project is no
  longer refused, a worktree or a linked directory is recognised as a
  repository like any other, and a project outside git comes in by
  hand, its git yours.
- `scripts/forge-ledger.py` refuses a project of the old shape whether
  or not it is under git, prints and says to run `/migrate`, where the
  `/forge` map and `/ledger` used to overwrite the hand-kept ledger of
  such a project outside git (SOL.0680, POS.1740). For you: an
  unmigrated project's ledger is never overwritten; migrate it first.
- `scripts/forge-ledger.py` finds the closing commit of a thread by the
  header line `status: closed` added or removed, no longer by a count
  of words that made the creating commit the closing one (FND.2350).
  For you: the ledger dates a closed thread by the commit that closed
  it.
- The hint of `forge-clone` names `forge-config.py --identity` in place
  of absolute paths (POS.1050). For you: set the identity for a new
  host through the script, as `/setup` does.
- `/spinoff` writes the mining of the brief as a record in the
  intent's history in place of a Mined column (POS.1610). For you: a
  spin-off leaves its state where the ledger reads it.
- CLAUDE.md, `/setup`, `forge-config`, `forge-status` and the solution
  design speak of the one merge driver, `ours` (SOL.0150, FND.2500).
  For you: wording only; nothing merges differently.
- The comments of `templates/gitattributes` and of the engine's
  `.gitattributes` say "Way 2, derived", as POS.1560 numbers the ways
  (FND.2420). For you: a comment only; nothing merges differently.
- CLAUDE.md names `scripts/forge-check.py` with its module
  `forge_check.py` in the Repository layout (FND.2410). For you:
  `forge-check.py light <slug>` is the light check as a program, run on
  trial beside the `light` agent (THR.0530).
- CLAUDE.md's Repository layout names `forge-config` and the two hooks
  and the deny rule of the other shell in `settings.json`, and the
  README says that the scripts are the door to a write of git, not to
  git as a whole (FND.2270, FND.2300, FND.2290). For you: the README
  and CLAUDE.md describe the engine as it is.
- The rejected directions of the collaboration and the position on the
  ledger give their reasons on what stands, the record files as text
  and IDs settled by detection, and the fifth digit of an ID is kept on
  its own reason (REJ.0270 to REJ.0320, POS.1600, POS.0220, FND.2450,
  FND.2460). For you: nothing changes in how the forge works.
- The comment of the history companions brought to
  `templates/history.md` as it stands, the records untouched
  (FND.2520). For you: wording only; a new companion carries the
  template's comment.
- The checks of 2026-10-19 found rules said in two places, mended so
  that each has one owner: `templates/ledger.md` says what each column
  holds and where it is read from, with the Waiting rule and the
  Reports list; `templates/project.md` what a project without the file
  is; `templates/history.md` the shapes of the state records; the
  intent's definition the rules of a thread; the documentation
  contract the kinds of a page (FND.2090 to FND.2220, FND.0980). For
  you: to know one of these rules, read its owner.
- The engine's own project is migrated: its ledger made at read time,
  the hand-kept one archived as `ledger.archive.md`, the fields `date`,
  `last_change` and `updated` out of every document and index
  (FND.2060, FND.2070, SOL.0700). For you: the engine's project shows
  what a migrated project looks like.
- The position on recipes still spoke of an updated date after the
  field left the recipe templates (POS.0710). For you: a recipe carries
  `version` and no date; its date is computed from its history.
- Positions that still spoke of ledger rows say where the state now
  comes from: a source's origin date is a field of its index entry,
  how far a brief is mined is the mining record, a work product
  touched by hand is a record, a finding's state is a `closed` record
  in the history that settled it (POS.0180, POS.0920, POS.1520,
  POS.1140, POS.0400, POS.0440). For you: these are what the ledger is
  made from.
- A position cites its brief by path; the version it was mined at is
  the mining record's (POS.0110, POS.0920). For you: cite a brief
  without a version.
- The `html-player` format is the timed events wrapped as a script
  call, `renders/<recipe>.<lang>.html-player.js`, so that the player
  page plays a file from disk as well as from Pages; the spelling
  `.json` never existed on disk (POS.1530, SOL.0650). For you: look
  for the `.js` file beside the render.
- The player page, `docs/videos/index.html`, is written anew by
  `md2video` from `templates/html-player.html` whenever a file is
  written into the folder; the skeleton is what is edited, and the page
  has no document kind of its own (POS.1540, SOL.0660, TBC.0040). For
  you: never edit the page by hand.
- A position claimed a check that keeps a solution design true against
  what realises it, which the roster does not have (POS.1420). For you:
  no check verifies a solution design against the files.
- The table of document kinds has six groups since the kind work, and
  the position says so, its research row one text with CLAUDE.md's
  (POS.1080, FND.2680). For you: nothing to do.
- The first run of the redrawn generator, 86 pages, three new, the
  check clean after four regenerations, found three defects, mended:
  the reader of the map takes a block by its bold label, the
  definitions' shape; the state script honours the planner's
  `remove`, which it overwrote; the planner's entry agrees with itself
  (SOL.0460). For you: a page the planner removes stays removed, and
  `/document` runs clean.
- A session can no longer be said to end "without loss": the
  sentence contradicted `/end` and prime directive 9; `/end` says
  what the conversation holds that the files do not, and `/ledger`
  re-orients from the ledger (POS.0330, POS.1500). For you: end a
  session with `/end` to know what closing it would lose.
- `/save` rebases your commits onto the remote; the sentence that left
  merge, rebase and conflicts to git by hand predated it (POS.1110,
  POS.1490). For you: on a diverged repository `/save` rebases your
  commits, or you merge by hand; merge requests stay git's.
- A citation of a library document carries no version; the sentence
  that called the version a visible, unguarded pin was written before
  that decision (POS.0970, POS.1020). For you: cite a library document
  by path alone.

### Rejected
- A split of roles between the engines, one searching and the other
  reasoning (REJ.0440). For you: both engines do the full work on
  every card, so that the answers can be laid side by side.
- Recursive deep-diving to a fixed depth (REJ.0450). For you: depth
  comes from the cards and from a second round only for gaps the notes
  name, never a third.
- A fact verified by a count of agreeing sources (REJ.0460). For you:
  a source is opened, dated and placed by kind, and a citation is
  verified by resolving it.
- Saturation as a percentage (REJ.0470). For you: the stop rule is a
  kind rule, a differently-worded query bringing nothing new, written
  into the search record.
- Skills on the other engine's side (REJ.0480). For you: the forge's
  definition travels in the packet verbatim, the one owner of the
  agent's rules.
- A library or an MCP server as the link to another engine
  (REJ.0490). For you: the link is the engine's own CLI, and the forge
  carries no key.
- REF as a prefix of the BRD for a related document (REJ.0390). For
  you: a document is cited by its path, an item carries no link, and
  related documents are a list without IDs.
- The number range 0900 for the non-functional requirements
  (REJ.0400). For you: NFR is a prefix, and groups take the next
  hundred by the ID scheme.
- FR as a prefix beside BR and NFR (REJ.0410). For you: a BR carries
  the functional substance at the business level; a functional
  specification below the BRD is the next stage's.
- A BRD made from a file put in as an artefact of the chain
  (REJ.0420). For you: such a BRD is a work product in `work/`; the
  way into the chain is an intent handed over from the same file.
- A critic lens of the BRD's own (REJ.0430). For you: `clarity` and
  `essence` read a BRD as they read an assignment; the mechanics are
  the check's, the substance the persona's.
- The challenge that the growth path displaces the functions owning
  business analysis, revisited at the birth of the BRD; the decision
  stands (DEC.0060). For you: the BRD deepens specification, it does
  not reach into execution.
- The version as a boundary in the history for branches (REJ.0330,
  REJ.0300, DEC.0280). For you: a version given twice is settled by
  whoever merges, and nothing is written into a header on a branch.
- The forge's driver for the record files, and `merge=union` with it
  (REJ.0340, REJ.0280). For you: the record files are text; union
  duplicates and does not order.
- `/merge` as a command of the forge (REJ.0350). For you: the merge
  stays git's, with the step of a conflict as the help.
- The worktree of a branch and `<slug>@<branch>` as a slug (REJ.0360).
  For you: two windows on one project use a branch or a second clone.
- The blocks of IDs per author and the allocation over the local
  branches, and before them IDs from a hash of the branch name, hash
  IDs, lazy IDs at the landing, a hundred reserved per branch and the
  reservation of blocks by a push onto `origin/main` (REJ.0370,
  REJ.0270, REJ.0320). For you: a clash of IDs is found by detection
  and settled by renumbering.
- The conversion of the prose to one sentence per line (REJ.0380). For
  you: the hard wrap at about 72 columns stays.
- The entries of the resource indexes as immutable blocks (REJ.0290).
  For you: a typo corrected in an entry is never a conflict.
- A file per record for the histories and the decisions, an event log,
  and the splitting of directories in advance (REJ.0310). For you: a
  record stays one line in one file.
- Building the first release of the brief `collaboration` on a branch
  of the engine in a second working tree (DEC.0230). For you: the
  branch was complexity for a risk the principal controls.

## 5.0 - 2026-10-10 - approved

This major closes how a thought is found and how the forge is read,
and is the point to pull to, tagged `v5`. Between 4.0 and 5.0 every
artefact got a definition of its elicitation in the state files of
`/forge`, the working methods stand named with their reasons, the
chain grew below the intent to the solution design with the cut
between what is wanted and what realises it, the history of a
document became a log these notes derive from, and the forge explains
itself from its own definitions: the documentation by `/document`,
the scripts in Python, `CONTRIBUTING.md` for feedback. The test of a
major ran on 2026-10-09 and was settled at 4.65: the check
`single-source-of-truth`, both critic lenses and the challenge `cto`;
the major approves the intent as the record of what the principal
holds at this date, the solution design staying a draft at 0.8 and
the open threads open. The sections of 4.1 to 4.65 are folded here;
the detail per version stays in `projects/forge/10-intent.history.md`
and its archive.

### Action required
- Version 5 approved: the forge found and read (POS.0300, THR.0570).
  For you: `v5` is the point to pull to once released; nothing changes
  for a project on 4.x.
- The nine PowerShell scripts are replaced by Python scripts of the
  same names, with the shared modules `forge_repos.py` and
  `forge_tools.py`, and `.claude/settings.json` starts the hook with
  `python` (POS.0830, SOL.0620, THR.0150 closed). For you: PowerShell 7
  is no longer needed; Python 3.8 or newer must be on PATH as `python`
  (on Linux or macOS alias `python3` to it or install
  `python-is-python3`). Where you typed `./scripts/<name>.ps1 -Tag x`,
  type `python scripts/<name>.py --tag x`; `-Engine`, `-Recipe`,
  `-Reference`, `-Template`, `-OutDir`/`-Out` are `--engine`,
  `--recipe`, `--reference`, `--template`, `-o`.
- The engine's `.claude/settings.json` carries a `UserPromptSubmit`
  hook, anchored at the project root so that it does not depend on the
  working directory (POS.1170). For you: after `forge-pull`, restart
  the session once so the hook loads; it adds its lines of context at
  every prompt.
- The history of a versioned document is a log of changes, one line
  per change (CLAUDE.md, Versioning & status; `templates/history.md`;
  POS.0310, SOL.0200). For you: in each project, for every versioned
  document, have Claude move `<file>.history.md` as it stands to
  `<file>.history.archive.md`, untouched, and begin a new
  `<file>.history.md` from `templates/history.md` with its header and
  comment only; the log begins with the document's next version. One
  project at a time, on your word.
- The open threads of a project live in one file beside the intent,
  `threads.md`, and every thread names the artefact it concerns, the
  intent included (POS.0120; CLAUDE.md, Document chain). For you: in
  each thought project, have Claude create `threads.md` from
  `templates/threads.md`, move the section Open threads of
  `10-intent.md` into it word for word and in its order, mark each
  thread with the artefact it concerns, remove the section from the
  intent, verify that the two files together give the old text
  exactly, then bump the intent's version with a history row and set
  the new version in the ledger; a project that already has
  `10-intent.threads.md` renames it to `threads.md` and marks its
  threads at its next write. One project at a time, on your word.
- The commit identity is git's, per host through `includeIf` in your
  `~/.gitconfig` (POS.0950). For you: after `forge-pull`, delete your
  `identities.local.md`; where your repositories carry a local
  `user.name`/`user.email` set by the forge, unset them so your
  includes govern, or keep them, since git lets the local one win;
  `/setup` writes the stanzas and the guard on a new machine.
- The status `in_review` is cancelled; the statuses are `draft`,
  `approved` and `superseded` (POS.0300, REJ.0230). For you: a document
  whose front-matter says `status: in_review` is set to `draft`.
- The locking of a brief is withdrawn: a brief is versioned like every
  artefact, approved at 1.0 and changed after that, mined when the
  principal says so, and no longer among the immutable documents
  (POS.0110, POS.0920, POS.0320). For you: an approved brief stays as
  it is and may be changed from now on; a position mined from a brief
  cites the brief's version at its next write.
- The verdict words of a walkthrough are one set: `accept`, `modify`,
  `reject`, `park`, `obsolete` (POS.0850,
  `.claude/skills/walkthrough/SKILL.md`). For you: in `/check`,
  `accept` now means "do the fix" and `reject` means "leave it as it
  is", the reverse of before; `fix`, `overrule`, `defer` and `leave
  open` are gone.
- A recipe says its format in a `## Format` section; the section
  `## Build instructions` is retired and no longer copied into the
  render (POS.0590, `templates/recipe.md`). For you: at the next
  iteration of a recipe that is to become a file, rename the section
  and give it the three lines of the skeleton; until then `/publish`
  reads the old section and asks for the format.
- A check that finds something leaves a report in `reviews/` and rows
  in the ledger's Findings table (POS.1140). For you: nothing to do in
  a thought project beyond refreshing the ledger's comments from
  `templates/ledger.md` when the `light` check reports them; a library
  receives its Findings table and `reviews/` from `/check` at its first
  finding.
- The migration path names both checks a release runs on a project
  (POS.0940). For you: after `forge-pull`, run `/check light` as well
  as `/check project` on each project.
- The points of Document chain in CLAUDE.md are cited by name and no
  longer by number, and the ledger's `terminal:` left the engine
  (POS.0160, POS.1400). For you: a recipe or a document of a project
  that cites `Document chain 5` or `Document chain 7` cites `Document
  chain, External inputs` or `Document chain, Renders` at its next
  write; the `terminal:` line of a project's ledger header may be
  deleted.
- The skeletons of the reviewers are renamed to one pattern,
  `<type>-definition.md`: `templates/critic-definition.md`,
  `templates/challenger-definition.md` and
  `templates/check-definition.md`, beside the new
  `templates/artefact-definition.md` (POS.1430). For you: a persona, a
  lens or a check of your own is unaffected; a document of yours that
  cites `templates/critic.md`, `templates/challenger.md` or
  `templates/check.md` cites the new name at its next write.
- The solution design has its definition,
  `.claude/skills/forge/states/solution-design.md`, its template,
  `templates/solution-design.md`, and a challenger persona of its own,
  `architect` (POS.1310, POS.0420). For you: run `/challenge architect
  solution-design` once a solution design stands; the readme recipe is
  iterated for the table of artefacts before the next release.
- The command `/document [slug]` generates the documentation of a
  project into `docs/`, pages of one topic each and their index, from
  the map `docs-map.md` beside the ledger (POS.1450, SOL.0460). For
  you: nothing for an existing project; a project's documentation is
  made by `/document <slug>` when wanted.
- `templates/recipe-readme.md` owns what a project's README carries:
  what the project is, what you get, how to start, where it stands,
  documentation; the tables of renders, waiting matters and the layout
  leave for the ledger and the documentation (POS.1450). For you: the
  README of a project follows the new shape at its next `/recipe
  readme`; until then its recipe renders the old one.

### Added
- Every artefact has a definition of its elicitation in seven blocks,
  Target, Inputs, Aim, Partner, Map, Instruments, Course, living in the
  state files of `/forge` and paired with the artefact's template; the
  definitions are used at once and mended where they live (POS.1310,
  POS.1330 to POS.1350, POS.1380, SOL.0120). For you: `/forge brief`,
  `/forge intent`, `/forge assignment` and `/forge solution-design` run
  by their definitions, and what holds for an artefact is read in its
  state file under `.claude/skills/forge/states/`.
- The solution design is an artefact of the chain,
  `40-solution-design.md`, derived from the lowest layer the project
  has above it and made of SOL items with what is open as TBC; an
  intent says what the principal wants and why and does not solve, the
  test of a sentence being whether it would still hold if the thing
  were realised in a wholly different way (POS.1390, POS.1400,
  POS.1420). For you: a project takes the layers it needs, and many
  end at the intent; how a thing is built belongs to the solution
  design, whoever said it.
- How an artefact is composed is the principal's choice, artefact by
  artefact: found together by elicitation, or handed over to Claude,
  who returns a proposal with what he assumed and what he chose
  (POS.1410, CLAUDE.md, Working methods). For you: you can hand an
  artefact over in a word and judge the proposal he returns; nothing
  is derived from it before you have judged it.
- `/new-artefact <name>` adds a new kind of artefact to the forge and
  leads to everything a kind needs: its position in the forge intent,
  its definition and template from `templates/artefact-definition.md`,
  its prefixes, its reviewers and its place in the solution design
  (POS.1430, POS.1090, `.claude/skills/new-artefact/SKILL.md`). For
  you: you alone start it, it decides nothing, and for now it adds to
  the engine, for every user of it.
- The documentation of a project is a set of pages of one topic each,
  for the user, the extender and the evaluator, in five sections
  filled only where the project has material, generated and never
  composed by hand; two kinds of document carry it, `map` (state) and
  `page` (rendering); `/document` runs a planner that writes the map
  and a writer per page, with `scripts/docs-state.py`,
  `scripts/docs-check.py`, `scripts/docs-index.py` and
  `scripts/docs_map.py` behind it (POS.1450, POS.1080, SOL.0460,
  THR.0340 closed). For you: the engine's documentation is in `docs/`,
  its index first; a page mirrors its owner or is derived from the
  project's documents, and is never a source of truth.
- Three working methods stand in the forge for every instance: Step by
  step as its own position, with the birth of a new versioned document
  as such a step and the rule that a remark, a question or a
  counter-thought in answer to "shall I change it?" is not a yes
  (POS.1460); Plain speech, a message opening with the outcome, a
  thread or a position named by what it is with its ID in brackets as
  an address, no invented word for a mechanism (POS.1470); Kind, not
  count, a rule saying what kind of content belongs and never a count
  or a length (POS.1480). For you: Claude's messages open with the
  point and name things in words; a rule he proposes names a kind, not
  a number.
- One write per round among the working methods (POS.1210, CLAUDE.md).
  For you: say it in a word when you want everything agreed so far
  carried to one write at the round's end.
- In pieces (POS.1160). For you: send a long thought in several
  messages and close with "done"; Claude reacts to the whole, not to
  the parts.
- Every proposition closes with the line
  `(a)ccept / (m)odify / (r)eject / (p)ark`, and a single letter
  answers it (POS.0850). For you: type `a`, `m`, `r` or `p` as your
  whole message; every other word of the forge is typed in full.
- `write` orders the bulk write of everything carried in the round
  (POS.1210). For you: say `write` when you want the round written;
  Claude shows you the whole round first and writes on your yes.
- The sign `??` asks for Claude's honest opinion (POS.0860, CLAUDE.md,
  Working methods). For you: end a message with `??` standing alone
  and you get three points at most, marked as Claude's own, with
  nothing written.
- A `walkthrough` skill holds the shape of the walkthrough and the
  elicitation interview (POS.0850). For you: CLAUDE.md is shorter and
  the method is read when one runs; nothing to do.
- `/publish <recipe>` makes the designed `.pptx` or `.docx` from the
  render through a model, into `published/` (POS.0590,
  `.claude/skills/publish/SKILL.md`). For you: you alone start it; it
  converts the Markdown you have read and renders nothing.
- The ledger's Published table says what each published file was made
  from and whether it is `current` or `stale` (`templates/ledger.md`).
  For you: `/forge` shows a published file that is older than its
  render.
- `scripts/md2docx.py`: a Markdown render to Word, through pandoc or
  through a model, styles from a reference `.docx`, `.dotx` or `.dotm`
  named by path, A4 when no reference is given (POS.0590, SOL.0440).
  For you: you install pandoc once and hand recipients a Word file;
  your `.docx` outputs print on A4 without a template, and you can
  point the conversion at a company template as it is; Mermaid
  diagrams arrive as code for now.
- `/man [command or method]`, alias `/manual`: the forge's manual, read
  from CLAUDE.md, the skills and the agents (POS.1190). For you: `/man`
  lists the commands and the working methods, `/man check` shows every
  check and what it looks for.
- `/ingest` takes pasted text, always asks what a source is for, and
  stops before storing personal matter (POS.1040). For you: paste a
  source into the conversation and `/ingest` stores it; expect one
  question per source.
- The check `history` reads a document with its history and proposes
  what moves between them (POS.1140). For you: run it when a document
  is to be cleaned; it moves nothing itself.
- The intent may carry facts as `FCT` items beside positions, on the
  principal's word or with provenance to a source (POS.0230). For you:
  write down what is so without dressing it as a position, and without
  being asked for proof.
- A project declares the language of its documents in its ledger
  header, `language: en` in the template, English when the line is
  absent (POS.0060). For you: a project may now be written in Czech or
  any other language; add the line to a new project's ledger, existing
  ledgers need nothing.
- `templates/decisions.md`, the skeleton of `decisions.md` and of a DEC
  record (POS.1070). For you: a new project gets its decisions file in
  the forge's shape; an existing one keeps what it has.
- `scripts/forge-status.py` opens with the global git configuration
  file git reads. For you: one look tells you where your identity
  stanzas live.
- The per-prompt hook repeats three rules of conduct to Claude: use
  the forge's scripts, explain and ask before running a command of its
  own, change nothing that was not agreed and approved (THR.0400,
  `scripts/hook-walkthrough.py`). For you: Claude is reminded of these
  at every prompt; nothing is enforced yet, so an automatic permission
  mode still lets commands through.
- The forge is open to those who use it, feedback and ideas wanted
  most and a finished change welcome on the forge's own rule, and
  `CONTRIBUTING.md` in the repository root, a render of the new recipe
  `projects/forge/recipes/contributing.md`, says how (POS.1440,
  SOL.0450). For you: you can give feedback, bring an idea or send a
  change you have tried yourself, as `CONTRIBUTING.md` says.
- Three threads stay open at the major: what the documentation leaves
  undecided, the language of a project's pages among it (THR.0590), a
  test of the forge's behaviour, not before 5.0 (THR.0600), and the
  horizon statement the intent lacks (THR.0610). For you: nothing
  changes yet.

### Changed
- A major of the forge intent approves the intent as the record of
  what the principal holds at that date: the package it names is
  finished and goes out, what is open stays open in its thread, and
  the test of a major attests the documents, not the behaviour
  (POS.0300). For you: a major claims nothing about readiness for a
  deployment; what is open is in `threads.md`.
- One model for the whole forge, with two exceptions: the headless
  conversions behind `/publish`, and a mirrored page of the
  documentation on a faster model, chosen by the page's entry in the
  map, a derived page and the planner staying on the session model
  (POS.0930, POS.0530). For you: the strongest model you run the forge
  on is a decision and never an accident of an aged pin.
- A subagent sees the session's whole context, memory included, and
  may take it for the disk: every agent that writes an outward-facing
  file reads CLAUDE.md from disk like every other input, and what it
  wrote is scanned mechanically for instance facts (POS.0950,
  THR.0580 closed). For you: no name, address or host of yours reaches
  a page, a render or a report.
- The staging area of the intent is named for the layer below, not for
  an assignment, and a position without an ID does not exist
  (POS.1340, `templates/intent.md`). For you: the section "Candidate
  structure for the layer below" of an intent holds what the next
  layer will need, whichever layer that is; every position carries an
  ID from the start.
- The project's language covers the artefacts of the chain only;
  ledger, decisions, history, reviews, challenges, indexes, research
  and recipes stay English in every project; the briefs are kept in
  whatever language they are written in, and the demand for British
  English left the Requirement style (POS.0060, POS.0250). For you:
  write a project in your language and keep its bookkeeping in
  English; `/check project` flags a ledger or a decision written in the
  project's language; an assignment of a project in another language
  is written in full, correct sentences of that language.
- A brief holds what the principal chose from the finding, not
  everything the finding yielded, carries no mark of authorship, and
  its usual shape is light: topics with the research beside them,
  composed in a round or two (POS.0110, REJ.0220). For you: `/forge
  brief` leads you to a short brief and leaves the chiselling to the
  intent; a brief carries a citation or a remark only where it matters
  to the thought.
- In the brief's definition Claude forms the record: on the principal's
  word to write he takes what the talk arrived at and writes it down
  so that it is understood, and the brief is the principal's by his
  approval, whoever first said a thought; the Map of a brief names the
  thought and not whose words it is in, and the boundaries are its
  fifth area (POS.1330, THR.0440, THR.0450 closed). For you: a brief
  found together need not be word for word what you said, and before
  the write Claude also asks what you do not want and what is out of
  scope.
- An assignment is complete also when its recipients know the end and
  the reason well enough to act rightly where the plan no longer fits,
  and the questions up front are bounded by their kind, not by their
  number (POS.1350). For you: completeness no longer pulls an
  assignment towards specifying too much; a question on substance
  sends the work back to the intent, however few the questions are.
- A Map names also what is consciously verified, the last area of the
  assignment's Map is named self-containment, and at the walk Claude
  says of each area how it stands, aloud and unrecorded; the questions
  of worth and feasibility are Claude's way of challenging an idea in
  the intent, nothing recorded per idea (POS.1320, POS.1340,
  POS.1350). For you: you hear how each area stands when a Map is
  walked, and no matrix of good and feasible is kept for every idea.
- A change of substance goes into the intent and propagates from there
  down the whole chain the project has, and may come from below, when
  solving shows that what is wanted must change; POS.0140 is the one
  owner of the rule and the method Intent-first names it (POS.0140,
  POS.0900). For you: the intent still changes first, also where the
  change was found while solving.
- How the things wanted are realised moved out of the forge intent
  into the solution design of the forge's project: the positions keep
  what is wanted and why, and the files, scripts and settings that
  realise them are named in its SOL items; what realises an item is
  named in the solution design where the project has one, and no
  longer in the item (POS.0120, THR.0520). For you: to find the file
  that realises a position of the forge, read
  `projects/forge/40-solution-design.md`.
- How `/setup` writes the git identity, where a clone lands and how its
  name is fixed, and what `/ingest` does with a bundle's index moved
  from the intent to the solution design (POS.1050, POS.1060,
  POS.0180, SOL.0150, SOL.0160, SOL.0230). For you: nothing to do; the
  commands run as before.
- From the artefacts of the chain the thing must be buildable without
  the finished product; the solution design stays the architecture,
  and a technical specification is a layer a project takes where the
  one who builds needs the detail (POS.1400). For you: the technical
  specification is not introduced as a layer now.
- An open question of a solution design says whether it blocks
  realisation, and the design is read by whoever realises it, a person
  or an agent (POS.1420). For you: you can tell from its TBC items
  whether a solution design is complete enough to build from.
- An accepted challenge is mended wherever it needs to be, and goes
  above its layer only as a thread, where what is wanted cannot be
  realised or only at a price not worth paying (POS.0440). For you:
  accepting a challenge no longer obliges you to change the intent.
- A thread may arise from any document, a challenge, a finding or an
  item of a layer among them, not from a source alone, and carries its
  origin (POS.0230). For you: a thread that comes from a document
  names that document by path.
- The lens `clarity` judges the scope of every artefact by the Aim of
  its own definition and proposes the move, and its advisory checklist
  is gone (`.claude/skills/critic-contract/SKILL.md`). For you: a
  report of `/critique clarity` no longer closes with a checklist.
- The names of the artefacts left the engine: which artefacts the forge
  has is the listing of `.claude/skills/forge/states/`, CLAUDE.md
  carries the artefact as one kind and speaks of the layers below the
  intent; the README's table of artefacts is rendered from the
  definitions (POS.1080). For you: to see which artefacts the forge
  has, look at the definitions; a layer your project does not have is
  not reported.
- The rules of particular artefacts left CLAUDE.md for the definitions
  in the state files of `/forge`, and a paragraph in Document chain
  says what a definition is; every rule of the operating layer is
  written once and cited elsewhere, the Commands table of CLAUDE.md is
  cut to the purpose of each command, no member of a roster is named
  outside its file, and the critic lenses say their fit in their
  descriptions (POS.1310, POS.1380, POS.1070). For you: read what holds
  for a brief, an intent or an assignment in its state file; CLAUDE.md
  keeps the rule in short and tells you which file owns a mechanism.
- Six positions of the forge intent carry the reason the documentation
  writers found missing, and the intent is cleaned whole: the way to
  an item lives in its records of the log, the table written before
  the log in `projects/forge/10-intent.history.archive.md` (POS.0200,
  POS.0250, POS.0550, POS.1040, POS.1140, POS.1310, THR.0470). For you:
  the intent reads as the current state; the way to an item is in its
  history.
- Release notes are derived from the records of the history log of
  every input history, what you must do carried word for word from the
  record's `Action` (POS.0730). For you: nothing to do; a version
  before the log still comes from its archived Notes.
- A change of the operating layer that touches no item of the intent
  has a subject of its own in the log of the forge's project (POS.0310,
  `templates/history.md`). For you: nothing to do; the subject serves
  the forge's own project.
- The ledger cites and never copies: Waiting on principal cites threads
  and records, and an unfinished conversation is saved into its thread
  (POS.0160). For you: read the ledger for state and follow the ID for
  substance; your own ledgers may be swept the same way at their next
  save.
- `/render` makes the plain file beside the Markdown through pandoc,
  where the recipe names a format, and `scripts/md2pptx.py` and
  `scripts/md2docx.py` each have two engines, `--engine pandoc |
  claude` (POS.0590, SOL.0430, SOL.0440). For you: a Word file or a
  deck for reading is fresh after every render; without pandoc the
  Markdown is made and the file is not; a call without the switch does
  what it did before.
- Finding states in the ledger: `overruled` is now `rejected`, and
  `parked` is new (POS.0440, `templates/ledger.md`). For you: nothing
  to do; the `light` check offers the conversion of your ledger as an
  immediate fix, and an unconverted ledger is read correctly.
- Claude cannot run `git` directly in the engine: `.claude/settings.json`
  denies it in both shells, the scripts stay the only door, and
  commits made through the forge carry no `Co-Authored-By` or
  `Claude-Session` trailer (POS.1200, SOL.0520). For you: the deny
  rules apply from the next session and your own git from the shell
  is untouched; the commit message is the one you confirmed and
  nothing more.
- `/setup` no longer interviews for git identities; it asks the
  conversation language before the role, offers the `includeIf`
  stanzas and the guard, and learns the path of your global git
  configuration from `scripts/forge-status.py`; the clone script sets
  no identity and `/import-project` and `/new-project` propose none
  (POS.1050, POS.0550, POS.1060). For you: one interview less on a new
  machine; a clone reports the identity git resolves, and none
  resolved is caught by `forge-save`.
- The tag `v<major>` is proposed at the release of any repository whose
  intent stands at an integer version, not of the engine alone
  (`.claude/skills/release/SKILL.md`). For you: your own project is
  offered its tag at 1.0, on your word.
- The README says the scripts are the only door to git for Claude and
  for every command of the forge (CLAUDE.md, Persistence). For you:
  nothing forbids you your own git from the shell; the rule binds the
  forge, not you.
- The `project` check no longer verifies a render's provenance against
  the ledger's Renders table, the `light` check does; the `project`
  check no longer reports a stale README or release notes; and a
  one-line reminder that names its owner is not a restatement
  (POS.0570, POS.1070, `.claude/agents/check-project.md`,
  `.claude/agents/check-light.md`). For you: a mismatch is reported
  once, at `/save` as well as at `/release`; `/forge` still shows
  staleness, and `/release` regenerates both regardless; the
  `single-source-of-truth` check still raises repeated steps, rules
  and shapes.
- `/ledger` reports as the bare `/forge` map does, and the `/forge` map
  names the waiting matters in words and the rest as a count,
  recommending in words with the ID as an address (POS.1470). For you:
  the same report from either door, readable without the IDs in your
  head.
- The release skill reports the age of the documentation and offers
  `/document`; the document skill hands a writer its task by path; the
  description of `/setup` names the forge's default model and not its
  name; the examples in the help of five scripts say what the example
  is (SOL.0530). For you: at a release you are told whether the
  documentation is stale; a script's help reads as an example and not
  as a fact of someone's instance.
- The engine's public address has one owner, the pinned facts of the
  readme recipe; the solution design cites it (SOL.0500). For you: the
  address a clone and a project's README point to is read from one
  place.

### Removed
- Five positions of the forge intent that were wholly solution, moved
  to the solution design: the layout of the repository to SOL.0500, the
  protection to SOL.0520, the two conversion scripts to SOL.0430 and
  SOL.0440, the file shape of a command to SOL.0100 (POS.0500, POS.0520,
  POS.0740, POS.1150, POS.1130). For you: nothing to do; what is wanted
  of each stands in the positions that remain.
- `/walkthrough` no longer appears among the commands: the walkthrough
  is a method, not a command (`.claude/skills/walkthrough/SKILL.md`).
  For you: one entry less in the slash menu, nothing to change in how
  you work.

### Fixed
- Wording of the forge intent brought to the chain of today after the
  two critic lenses of 2026-10-09: the solution design and the first
  library exist, the product is the artefact and not the assignment
  alone, intent-first and the birth step are said once each, the lock
  is withdrawn where sentences still named it, and the staging area
  names the recipients of the engine (FND.1220 to FND.1350, POS.0100,
  POS.0600, POS.0620, POS.0700, POS.0970, POS.0860, POS.1380). For you:
  nothing to do; the intent no longer contradicts its own positions.
- A project without a repository is a legitimate shape; the sentence
  that said every project is one is gone (POS.0550, POS.0940). For you:
  you may keep sensitive work local without a finding.
- The single-source-of-truth check of 2026-10-09 settled, sixteen
  findings fixed: the documentation agents share the contract skill
  `docs-contract` and the map has the skeleton `templates/docs-map.md`;
  the ledger skeleton owns the `kind:` header rule and the Renders row;
  `/spinoff` records a spin-off intent-first; the Format section's rule
  stands in `/render` alone; `forge_tools.py` owns what the conversions
  need; dispatchers, reviewer files, reminders, state files and script
  headers cite their owner instead of restating it (FND.1060 to
  FND.1170, FND.0980 to FND.1010, FND.0620, FND.0630). For you: nothing
  to do; a rule is found at its owner.
- The head of the forge's solution design says of its items what holds
  of them, and SOL.0010 names the working methods it realises
  (FND.1310, FND.1340). For you: nothing to do.
- The skills `ingest` and `render` cite CLAUDE.md, Document chain, by
  the item's name and no longer by a number that ceased to exist
  (FND.0970). For you: nothing to do.
- The Essence of the forge intent says the chain ends where the project
  needs it to, in place of the sentence that version 1 ends at the
  assignment (POS.1400). For you: nothing to do.
- The positional arguments of nine skills are counted from zero, as
  Claude Code counts them: `forge`, `recipe`, `render`, `publish`,
  `ledger`, `new-project`, `import-project`, `spinoff` and `man`. For
  you: a command receives its arguments in the right places; `/forge
  brief <name>` no longer takes the name for the state.
- CLAUDE.md opens with the chain starting at the idea put together,
  cites POS.1320 for the walk of a Map and says a recipe carries
  `updated` in place of `date`; the skeletons of the readme and
  release-notes recipes name a language in place of UK English
  (FND.0740 to FND.0820). For you: the README and the release notes of
  your project are no longer told to be UK English.
- `/ingest` settles a changed source in a thought project in the three
  ways the intent has, a new source beside it, the original restored or
  the change knowingly accepted; in a library the sweep moves the
  ledger date and corrects the index entry (POS.0180,
  `.claude/skills/ingest/SKILL.md`). For you: a bare `/ingest` offers
  you all three ways for a changed source.
- The FCT row of CLAUDE.md says apart that a source's fact cites its
  file and that verification is never demanded (POS.0230). For you: a
  fact taken from a source names its file, and no fact has to be
  proved.
- The help and the identity message of the save script no longer set
  the commit identity at a project's creation (POS.0950). For you: the
  script says what the forge does; the identity is git's and the forge
  sets none.
- The checks `light` and `single-source-of-truth` run again, the
  agents `check-engine` and `critic-essence` have their descriptions
  quoted, and every reviewer skeleton says when to quote
  (`.claude/agents/`, `templates/`). For you: `/save` can run its
  check; when you write an agent file, quote a description that
  carries a colon and a space.
- `/new-project` takes a slug and nothing else, as it always did; the
  hint of a working title is gone
  (`.claude/skills/new-project/SKILL.md`). For you: the command's help
  matches what it does.
- The intent's kind names facts beside positions, threads and
  rejections (POS.1080). For you: the kinds table in CLAUDE.md lists
  all four prefixes of the intent.

### Rejected
- A claim of readiness for a company rollout by the major 5.0
  (DEC.0190, CHL.0210). For you: a major closes a package of features
  and sends it out; whom the engine is published for says nothing of a
  rollout date.
- A marking of positions into walls and defaults with a degraded form
  (DEC.0200, CHL.0230). For you: the rules of the forge bind Claude,
  not you; your recorded exception stands in `decisions.md`.
- A recipe per page, the documentation as renders of `/render`
  (REJ.0240); a site or a wiki for the documentation now (REJ.0250); a
  hand-kept file of the philosophy in the project root (REJ.0260). For
  you: the pages are Markdown in the repository, readable without a
  build, and the why is read from the brief and the intent.
- An intent consolidated by Claude held `in_review` until every
  position has been walked through (REJ.0230). For you: a walkthrough
  of an intent runs when you ask for one, and no lower layer waits for
  it.
- A fate recorded for every part of a brief at mining (REJ.0210); marks
  of authorship in a brief (REJ.0220). For you: a brief carries no
  *(Claude)* mark and no per-part bookkeeping.
- A "notes" kind or an intent beside a draft brief (REJ.0180), a
  "parked" kind (REJ.0190), an edit mechanism for large artefacts
  (REJ.0200). For you: nothing changes.
- Stating the caveat on quoting an agent's description once in
  CLAUDE.md; it stays in the three reviewer skeletons (DEC.0180,
  FND.0720). For you: the skeleton a new lens, persona or check starts
  from still tells you when to quote the description.
- Leaving the detection of changed sources to the `project` check alone
  (DEC.0170, FND.0710). For you: a bare `/ingest` goes on reporting
  sources changed since registration and asks what to do with each.

## 4.0 - 2026-09-06 - approved

This major closes the engine's operating layer and is the point to
pull to, tagged `v4`. Between 3.0 and 4.0 the forge gained the two git
doors - `/save` with the `light` check, `/release` from `main` with its
checks, the README and the release notes - the history companions with
a Notes block per row and release notes compiled from them, the
critic's lenses and the checks as rosters of isolated reviewers sharing
one contract skill per kind, the commands as skills, `/setup` and
`/import-project`, and the instance facts split between
`CLAUDE.local.md` and `identities.local.md`. The test of a major ran
before the tag: every check, the `clarity` lens three times and one
CTO challenge, the `essence` lens declined by the principal's word. The
Action required lines below say what to move after pulling: the
Version History tables into companions, a Notes block into every row,
the git identities into `identities.local.md`. The sections of
3.1 to 3.49 are folded here; the detail per version stays in
`projects/forge/10-intent.history.md`.

### Action required
- Every versioned document keeps its Version History in an append-only
  companion `<file>.history.md`, never in its body; `/check` reports a
  table in the body (POS.0310). For you: move the tables of your
  projects into companions, one project at a time; `/check` guides you.
- Version History rows of the intent, the assignment and later layers
  close with a Notes block (POS.0310, `templates/history.md`). For you:
  when you write a version, add the block; rows without one are compiled
  from their prose until you migrate them.
- The release-notes genre skeleton and `/recipe release-notes` take the
  new shape (`templates/recipe-release-notes.md`). For you: run `/recipe
  release-notes` on each thought project; until then its release notes
  keep the old shape.
- The git identities move out of `CLAUDE.local.md` into
  `identities.local.md` beside it (POS.0950). For you: create
  `identities.local.md` from `templates/identities.local.md` with your
  hosts' name and e-mail, delete the Git identities line from
  `CLAUDE.local.md` - or ask Claude to do it; until then `/new-project`
  and `/import-project` find no roster.

### Added
- `/release`: from `main` only, its checks with walkthrough, README and
  release notes, the release commit and the tag (POS.1100,
  `.claude/skills/release/SKILL.md`). For you: one command publishes a
  checked, rendered state.
- `forge-save -Tag <name>`; `v<major>` at every release of an approved
  major (POS.1100). For you: you can tag any commit with `/save -Tag` or
  `/release -Tag`, and a major is always tagged.
- `forge-branch <name>` creates or switches to a branch, `forge-branch
  main` switches back (POS.1110, `scripts/forge-branch.ps1`). For you:
  you can work on a branch without typing git; merging stays yours.
- `/release` offers `critique essence` once; no reviewer runs on its own
  (POS.0400). For you: you get one offer of the drift check before
  publishing and are never surprised by a reviewer.
- `/setup`: creates `CLAUDE.local.md` by interview and
  `.claude/settings.local.json` with the model set to Fable, never
  overwriting (POS.1050). For you: after cloning you run one command
  instead of the manual install steps.
- `/import-project <git-url>` through `scripts/forge-clone.ps1`, into
  `projects/<repository name>` (POS.1060, POS.0550). For you: you bring
  an existing project in with one command.
- The critic has lenses: `clarity` reads each artefact on its own,
  `essence` reads the chain for drift; bare `/critique` lists the roster
  (POS.0400, POS.0410). For you: you can run `/critique essence` to see
  where an assignment drifted from its intent, which the old critic
  never guarded.
- `templates/critic.md`; agents `critic-clarity` and `critic-essence`.
  For you: you add a lens the way you add a persona: copy the skeleton,
  write its Lens section.
- `/critique <lens> [artefact]` and `/challenge <persona> [artefact]`
  take an optional target (POS.0400, POS.0410, POS.0420). For you: you
  can aim a reviewer at one artefact or leave the target off for the
  whole chain.
- Every project gets a README and, a thought project, release notes as
  renders of its own recipes; genre skeletons `readme` and
  `release-notes`, scaffolded by `/new-project` (POS.1000). For you:
  your projects get a README and release notes without writing them.
- An optional `logo.png` in the project root (POS.1010). For you: your
  repository can carry an avatar.
- A project's documents have a kind: five groups, thirteen kinds, one
  table in CLAUDE.md (POS.1080). For you: you can look up what any file
  is, who writes it and whether it is versioned.
- `templates/history.md`; `last_change` in the front-matter of every
  versioned document, written by the write step (POS.0310). For you: you
  create a companion from the skeleton and never write `last_change` by
  hand.
- Prime directive 10: one mechanism lives in one place; a restated
  procedure is a `/check single-source-of-truth` finding (POS.1070). For
  you: what you read in one place is what runs everywhere.
- Step by step as a named working method; an accept recommendation
  carries the concrete text; one research, one question (POS.1030,
  CLAUDE.md). For you: you can invoke Step by step in a word, and an
  accept shows you the text before it is written.
- A Dependencies table in the ledger for documents of other
  repositories; `/check` verifies the paths, `/forge` reports the
  libraries (POS.1020, `templates/ledger.md`). For you: a project's
  reliance on a library document is visible and checked.
- `templates/brief.md` owns the brief's header; `/forge brief`,
  `/new-project` and CLAUDE.md cite it. For you: one place to look up
  what a brief's header must carry.
- `templates/index-bundle.md`; the library reduction of the ledger in
  `templates/ledger.md`. For you: a skeleton exists for a bundle index
  and a library ledger.
- Research `2026-09-05-good-release-notes.md`, how the two standards and
  nine established projects write release notes. For you: you can read
  why this file looks the way it does.
- Research `2026-09-03-version-history-placement.md`. For you: you can
  read why the Version History leaves the document.

### Changed
- Version 4 approved: the engine's operating layer closed as a set
  (POS.0300). For you: `v4` is the point to pull to; the Action required
  lines of this section say what to do after.
- Checks run like the reviewers: `/check <check> [slug]` from a roster
  of one agent per check, four to start - `project`, `light`, `engine`,
  `single-source-of-truth` (POS.1140). For you: `/check` bare shows the
  roster; a new check is one file from `templates/check.md`.
- `/save` runs the `light` check first; `/release` runs `light` and
  `project`, for the engine `engine` too (POS.1140, POS.1100). For you:
  a save catches broken bookkeeping in seconds; the expensive
  restatement sweep runs only when you call `/check
  single-source-of-truth`.
- The release notes are rendered by every `/release`, not by every save
  (release-notes recipe 0.6). For you: your release notes move only when
  you release.
- `/release` without a slug asks which repository (POS.1100). For you: a
  bare `/release` never sweeps all your repositories.
- Renders are regenerated only by `/release` or an explicit `/render`
  (POS.0810). For you: Claude never re-renders behind your back.
- The commands are skills: every command lives as
  `.claude/skills/<name>/SKILL.md`, the state and genre files as
  supporting files beside their dispatcher, `.claude/commands/` gone
  (POS.1130). For you: the slash commands work as before; a local copy
  of the engine takes the move through `forge-pull`; the state and genre
  files no longer appear in the `/` menu.
- The shared behaviour of the critic and the challenger lives in two
  contract skills preloaded into the reviewer files, which carry their
  Lens section only (POS.1120). For you: a new lens or persona is one
  short file from `templates/critic.md` or `templates/challenger.md`; a
  change to the shared behaviour is one edit of the contract.
- The reviewers' contract skills are named `<kind>-contract`:
  `critic-contract`, `challenger-contract`, `check-contract` (POS.1120).
  For you: a new lens, persona or check names its kind's contract by
  that name; the roster shows what they are.
- Every reviewer contract forbids instance facts in a report (POS.0950).
  For you: no name, address or host of yours appears in a review,
  challenge or check.
- The `cto` persona is a CTO in its own right, no longer defined as the
  principal's peer (FND.0250). For you: the persona reads the same
  whoever the principal is.
- The challenger's default target is the whole chain (POS.0420). For
  you: a bare `/challenge cto` reads everything, not the intent alone.
- `/check` reports findings only; informal observations are forbidden.
  For you: a check gives you a list of verdicts to give, nothing else.
- `/check` reports a project without a repository as a fact; a
  local-only project is a legitimate shape (POS.0940, POS.0960). For
  you: you may keep sensitive work local without a finding.
- The staleness of any render other than the README and the release
  notes is never a `/check` finding; the `/forge` map shows it
  (POS.0570, POS.0810). For you: you decide when to re-render a pitch or
  a deck; the check stays quiet.
- Requirement style is the critic's to judge, bookkeeping the `light`
  check's (POS.1140). For you: a style breach comes from `/critique
  clarity`, a broken companion from `/check light`, never both.
- The commit identity is set locally per repository at creation or
  import, proposed from `identities.local.md` by the origin's host
  (POS.0950). For you: you confirm the identity once per repository and
  never inherit a wrong one.
- `/setup` offers `user.useConfigOnly = true` as the one global guard
  (POS.1050); `/import-project` passes `-Name` and `-Email` by default
  (POS.1060). For you: a repository without an identity fails aloud
  instead of committing as someone else.
- `forge-status` reports the current branch (POS.0550). For you: you see
  at a glance which branch each repository is on.
- The repository is `forge-of-thought`, `forge` the project slug
  (POS.0500, POS.0600). For you: you clone `forge-of-thought` and
  address the engine's own project as `forge`.
- `RELEASE-NOTES.md` is one section per release in six fixed groups,
  compiled from the Notes lines; no Unreleased section; an approved
  major opens with highlights (POS.0730, release-notes recipe 0.7). For
  you: you see per release what you must do, what you gained, what
  changed, what is gone, what was fixed and what was rejected, instead
  of a story.
- At an approved major the minors since the previous major fold into its
  section, superseded lines dropped, and their sections leave the
  release notes (POS.0730, release-notes recipe 0.10). For you: after a
  major you read one merged section for the whole span, and go to
  `10-intent.history.md` for the detail per version.
- A Notes line carries both sides - what changed, then what it means for
  the reader (POS.0310, `templates/history.md`). For you: every release
  note tells you the change and its consequence in one breath, never one
  without the other.
- A major's heading in the release notes says "approved" only; a tag is
  named in the highlights where one exists (release-notes recipe 0.8).
  For you: no release note claims a tag that is not in the repository.
- The release-notes recipe and its skeleton name the history companion
  as the fine-grained log (recipe 0.4). For you: the release notes point
  you to the right file for the reasons.
- The release-notes recipe requires the intent's current vocabulary
  (recipe 0.5). For you: release notes no longer pick up words since
  renamed from old rows.
- The genre skeleton names a major's tag in the highlights where a row
  records it (POS.0730). For you: your project's release notes will show
  the tag `/release` set at an approved major.
- `/render` lets the subagent read the previous render when the recipe
  declares it among its inputs. For you: a render such as the release
  notes can carry its earlier sections forward.
- Recipes keep a Version History again, in their companion (POS.0710).
  For you: you can trace how a recipe changed.
- A source has one form: at `/ingest` every binary gets one question,
  convert to Markdown or keep as a functional binary; no `.extract.md`
  sibling; the ledger's Extract column becomes Form (POS.1040,
  POS.0180). For you: you answer one question per binary and get either
  a Markdown source or the binary, never both.
- One shape for every resource index: a bundle index carries the same
  per-file entries as the directory index (POS.0840,
  `templates/index-bundle.md`). For you: every index you open reads the
  same way.
- `templates/index-bundle.md` is the full skeleton `/ingest` creates a
  bundle index from, one entry per file, no table (POS.0840). For you: a
  bundle index you ingest looks like the directory index.
- "Material index" is now "resource index"; "artefact" means a document
  of the chain only, "document" any file (POS.1080). For you: one word
  for one thing when you read CLAUDE.md.
- Authorship is the boundary between chain and render (POS.0710). For
  you: what you compose is a chain artefact; what is generated from it
  is a render.
- Every project README closes with the fixed sentence that maintaining
  needs Forge of Thought (POS.1000). For you: readers of your project
  README learn where the tooling is.
- The engine's own README is exempt from the fixed closing sentence
  (POS.1000). For you: nothing to do.
- The README's Quickstart: a common head, then a new project and an
  existing one; the chain diagram a star with future layers dashed
  (readme recipe 0.27). For you: a newcomer sees the first act of work
  and what does not exist yet.
- The README's "Saving and syncing" describes the two doors (readme
  recipe 0.37). For you: the README tells you when to `/save` and when
  to `/release`.
- The walkthrough runs one item per message, the verdict acknowledged
  before the next; an interview one question at a time (POS.0850,
  CLAUDE.md Working methods). For you: you never face a questionnaire.
- `disable-model-invocation: true` on the seven writing commands and the
  six state and genre files; the state files name their arguments in
  words (POS.1090, FND.0190, FND.0210). For you: Claude can no longer
  run a writing command on its own; only you can, by typing it.
- The reviewer agents and both skeletons list `Edit` among their tools
  (FND.0200). For you: a reviewer can amend its report file instead of
  failing on a write.
- Twelve commands cite the mechanism they use instead of restating it
  (POS.1070). For you: no command drifts from the mechanism it names.
- The conversation-language clause left thirteen commands; CLAUDE.md's
  prime directive 6 is its one owner (FND.0280). For you: nothing to do.
- CLAUDE.md states rules and cites their owners: the skills, agents,
  contracts, templates and script headers own what they do (POS.1070).
  For you: read a mechanism where it runs; CLAUDE.md tells you which
  file that is.
- CLAUDE.md cites the release-notes recipe and `templates/history.md` as
  the owners of the release-notes shape and the Notes block instead of
  restating them (POS.1070). For you: one place to read each rule, the
  skeleton or the recipe.
- POS.1100 alone says what `/save` and `/release` do; POS.0840 alone
  says what a resource index is (FND.0300, FND.0340). For you: one place
  to read each rule.
- What a position carries (POS.0120), what a major of the forge intent
  means (POS.0300), where the chain grows (POS.0700), how any instance
  migrates (POS.0940). For you: after `forge-pull`, `/check project` and
  the Action required lines tell you what to do, and Claude migrates on
  your word.
- What a position carries, made precise: one date, no measurements
  (POS.0120). For you: a position tells you the rule and the day it took
  shape; the numbers and the story are in this companion.
- Nineteen positions of the intent cut to stance, reason and citations
  by the rule of POS.0120, their story left to this companion. For you:
  the intent reads as the current state; the story of a decision is in
  the history row the position names.

### Removed
- `/check-forge`. For you: check the engine with `/check engine`, the
  forge project with `/check project forge`.
- The single `critic` agent and `templates/critique.md`. For you:
  `/critique` without a lens no longer runs anything; it shows you the
  roster.
- The per-host `includeIf` identity model and the `~/.gitconfig-<host>`
  files of 3.6 and 3.7 (POS.0950). For you: nothing is written into your
  `~/.gitconfig` beyond the guard.
- "Frozen" from the assignment's description; the scripts' count from
  POS.0550. For you: nothing to do.

### Fixed
- Thirteen commands and a template had the conversation language
  hard-coded as Czech (POS.0060, POS.0950). For you: the commands speak
  the language you set in `CLAUDE.local.md`.
- `/check` names its own path to the subagent; `/render` carries the
  front-matter block in the subagent prompt; `$ARGUMENTS` in `/research`
  and `/save` (FND.0220 to 0240). For you: the commands pass your arguments
  correctly.
- The `/save` row of the commands table said "no check" (FND of the
  single-source-of-truth check). For you: nothing to do.
- Five positions and two threads said "save" where the procedure is
  `/release`; CLAUDE.md reduced to the two-doors sentence, `release.md`
  owning the procedure (POS.0310, POS.0930, POS.1070, THR.0210,
  THR.0270). For you: what you read about saving and releasing is
  consistent everywhere.
- `release.md` and POS.1000 said what POS.0730 no longer says (a tag on
  the heading; notes distilled). For you: nothing to do.
- POS.1100 says what `/save` and `/release` run since 3.44; four smaller
  alignments of the intent (FND.0350 to 0390). For you: nothing to do.
- Four alignments of the intent after the sweep (FND.0400 to 0430). For
  you: nothing to do.
- Counts, the retired "skeleton" meaning and two typographic slips in
  the intent (FND.0310 to 0330). For you: nothing to do.
- Nine clarity findings of the intent and the ledger (FND.0100 to 0180).
  For you: the intent you read is more consistent.
- The brief's header lists `last_change` (POS.0110, CLAUDE.md); POS.1070
  names the scripts without a count. For you: the brief header you
  scaffold is complete.
- `/check` step 8 and `/save` step 2 aligned with POS.0570. For you: a
  stale render other than the README and the release notes is no longer
  reported to you as a finding.
- THR.0220 states DEC.0090 beside the fact it ruled on; the write-once
  sentence dropped from two genre files; a stale ledger item removed.
  For you: nothing for you beyond consistency.

### Rejected
- A migration tool for third-party instances (DEC.0100). For you: the
  check and the release notes are the tool.
- Stale-only regeneration at every save (REJ.0160); a fixed working
  branch with a forge-side merge (REJ.0170). For you: the forge will not
  grow into a wrapper of git.
- FND.0090 overruled: the scripts' branch capability does not contradict
  the position (DEC.0090). For you: nothing changes in the scripts.

## 3.0 - 2026-08-30 - approved

This major made the engine public. Between 2.0 and 3.0 the forge gained
deck generation through `scripts/md2pptx.ps1`, guided recipe composition
with `/recipe`, the resource indexes, the named working methods with the
walkthrough at their centre, briefs that are composed and then locked
with more than one per project, one model for the whole forge with
`/render` in an isolated subagent, the read-only `forge-status.ps1` and
scripts that run beyond Windows. The brief `public-engine` was mined
into the split: the engine is a public repository `forge-of-thought` of
its own under CC BY 4.0 with a fresh history tagged `v3.0`, every
project a repository of its own under a gitignored `projects/`, no
instance facts in the engine, and library projects for shared material.
For the user of the engine this is the first version that can be cloned,
upgraded through `forge-pull` and kept apart from private work.

### Action required
- The engine is a public repository of its own with a fresh history;
  projects are repositories of their own under `projects/`, gitignored
  (POS.0940, POS.0950,
  `research/2026-08-29-split-migration-runbook.md`). For you: clone the
  engine, keep each project as its own repository under `projects/`, set
  the commit identity in each.

### Added
- The public face: repository `forge-of-thought`, licence CC BY 4.0, the
  author credited (POS.0990, LICENSE). For you: you may use and share
  the engine under attribution.
- The engine/projects split: nested repositories in a gitignored
  `projects/*`, scripts recognising a project by its `.git`, upgrade by
  `forge-pull`, a git tag per approved major (POS.0940). For you: you
  upgrade the engine with `forge-pull` and your projects never collide
  with it.
- No instance facts in the engine: `CLAUDE.local.md`,
  `settings.local.json`, the git identity from your configuration
  (POS.0950). For you: your name, language and identities stay on your
  machine.
- Project kind `thought | library` (POS.0960); the library project with
  its knowingly unguarded cross-repository citation (POS.0970). For you:
  you can keep shared material in `lib-<name>` and cite it by path.
- Brief `00-brief-public-engine.md` locked at 1.0 after the first CTO
  challenge of a brief (CHL.0070 to 0130). For you: you can read how the
  public engine was decided.
- Research notes on framework distribution, Claude Code packaging and
  the engine/projects git separation (`research/2026-08-29-*.md`). For
  you: you can read what the field does and what Claude Code allows.
- Briefs redefined: draft while written, locked at 1.0; `/forge brief
  [name]`; more than one brief per project; the ledger's Briefs table
  with a mining state (POS.0110, POS.0920, `templates/ledger.md`). For
  you: you can compose a brief in the forge and add later briefs to a
  running project.
- Working methods named in CLAUDE.md: Walkthrough, Propose never decide,
  Elicitation interview, Draft early, Reflect back, Intent-first,
  Recommend do not push (POS.0850 to 0910). For you: you can invoke any of
  them in a word.
- Resource indexes: every `sources/` and `research/` carries a freely
  rewritten `00-INDEX.md`, written by `/ingest` and `/research`,
  verified by `/check` (POS.0840, `templates/index.md`). For you: you
  know what a project's sources and research are for without re-reading
  them.
- Five positions from the first CTO challenge: the forge ends where its
  owner is satisfied (POS.0780); isolation is not independence
  (POS.0790); challengers on another model family to come (POS.0800);
  regenerated renders pass under the principal's eyes, recipes pin
  wording (POS.0810); artefacts do not expire with the conventions
  (POS.0820). For you: reviewer agreement is never sold to you as
  validation, and your old artefacts stay valid.
- `scripts/forge-status.ps1`, read-only; `forge-save.ps1` prints the
  committed file summary (POS.0550). For you: you can see unsaved
  changes without touching git, and a save shows what it committed.
- `/recipe <genre>`: guided composition of a render recipe; first genre
  `presentation` (POS.0770, `templates/recipe-presentation.md`). For
  you: you compose a recipe by interview instead of from a blank
  skeleton.
- A render may serve as an input of another render (POS.0710). For you:
  a slide of yours can cite an architecture picture.
- `scripts/md2pptx.ps1` turns a Markdown deck render into a `.pptx`
  through headless Claude Code (POS.0740). For you: you can hand over a
  PowerPoint file without leaving the forge.

### Changed
- The forge project's locked brief and both CTO challenges rewritten
  once for the public boundary (POS.0980). For you: nothing
  company-specific reaches you.
- CLAUDE.md, `.gitignore`, scripts, templates and commands rebuilt for
  the split (readme recipe 0.25). For you: the engine you clone works
  stand-alone.
- A bare `/ingest` reports changed sources with a question (POS.0180);
  the model lives in `settings.local.json` (POS.0930); a deck template
  is named by path (POS.0740). For you: changed sources are noticed, the
  model is yours to set, templates come from a library.
- A brief's free form means no required structure; a structured summary
  is stored as shown (POS.0110, `/forge brief`). For you: you may write
  a brief with headings, tables and use cases, and what you paste stays
  as pasted.
- One model for the whole forge; the agents `model: inherit` (POS.0930).
  For you: everything runs on the session model you chose.
- `/render` generates in an isolated subagent (POS.0930). For you: a
  render is faster and cheaper on any model.
- `/forge brief` runs under the principal's moderation; Claude clarifies
  and correlates with reality through `/research` and `/ingest`, never
  adds content (POS.0110). For you: in a brief conversation you steer
  and nothing enters without your word.
- CLAUDE.md, `templates/ledger.md`, the `/forge` map, `/forge intent`,
  `/new-project` and `/check` aligned to the brief's states. For you:
  every command knows a draft brief from a locked one.
- The portability rule in CLAUDE.md Persistence; the Windows-flavoured
  examples in `doc2md.ps1` and `md2pptx.ps1` neutralised (POS.0830). For
  you: the scripts' help reads the same on Linux and macOS.
- `/critique` and `/challenge` end by offering a walkthrough; the README
  gains a Working methods section (readme recipe 0.17). For you: a
  review ends with the first item in front of you.
- The ledger reduced to registration: Purpose leaves the Sources table,
  a Research table is added (POS.0160, POS.0180). For you: what a
  resource is for lives in one place, the index.
- The forge runs beyond Windows: `scripts/` is cross-platform PowerShell
  7 with nothing Windows-only (POS.0830). For you: you can run the forge
  on Linux and macOS.
- `/save` reports the material delta of regenerated renders (POS.0810).
  For you: you rule on what a re-render changed before it is committed.
- Release notes continuously current: an Unreleased section on top,
  regenerated at every `/save` of the core (POS.0730, release-notes
  recipe 0.2). For you: the release notes no longer end at the last
  major.
- The README restructured for scannability (readme recipe 0.12 to 0.15).
  For you: you find the challenge, the capabilities and the reference in
  that order.
- `/save` determines its scope through `forge-status`; the scripts-only
  door covers reading state (POS.0550). For you: no command calls git
  directly, reading included.
- An assignment assigns, it does not solve: the enumerated ban of
  delivery apparatus dropped (POS.0210, CLAUDE.md directive 8, `/forge
  assignment`). For you: you may put a stakeholder matrix or an impact
  analysis into an assignment where it sets direction.
- The README overhauled after an external critique (readme recipe 0.10).
  For you: the README tells you how to obtain the forge and shows a real
  requirement.
- The forge dictates only the output language; the conversation language
  is per-instance (POS.0060). For you: your conversation language never
  appears in a render.
- `md2pptx.ps1` gains `-Model` (POS.0740). For you: you choose the model
  for a deck conversion.

### Removed
- `local/` (POS.0750, REJ.0140). For you: user-local files move to a
  library project.
- `/resolve`, without alias (POS.0850). For you: you give verdicts
  inside a walkthrough.

### Fixed
- Reviewers no longer pin a model; POS.0400 says "isolated" (POS.0530,
  POS.0930). For you: a reviewer runs on your session model.
- A brief is immutable from its lock, other immutables from creation,
  carried through CLAUDE.md, the commands, the templates and the
  reviewers (POS.0320, POS.0060). For you: every file says the same
  about immutability.
- The heading "Two isolated reviewers"; the ledger header no longer
  calls the ledger the only rewritten file (FND.0060, FND.0080). For
  you: nothing to do.
- README re-rendered at the current version; the decisions header
  updated; DEC.0050 appended (FND.0010 to 0040). For you: the README title
  matches the version you have.

### Rejected
- Submodules, subtree, a template repository, copying the engine,
  plugin-only distribution (REJ.0150). For you: the split stays nested
  repositories and nothing else.
- Path-filtered history for the public engine; a fresh history instead,
  the company copy read-only (DEC.0080). For you: the public repository
  starts at 3.0.
- Per-command pinning to a faster model; a per-recipe `model:` deferred
  (POS.0930). For you: no command silently runs on a weaker model.
- The growth path as a contradiction (CHL.0030, DEC.0060); the meta-work
  as a budgeted work stream (CHL.0060, DEC.0070). For you: nothing
  changes.

## 2.0 - 2026-08-15 - approved

The second baseline reworked how the chain is operated. Between 1.0 and
2.0 `/clarify` and `/draft` gave way to `/forge` with one definition
file per state, renders became a first-class concept with recipes
iterated and outputs generated, the README among them, the challenger
grew into a persona panel with severity and anti-fabrication discipline
that can be aimed at any chain artefact, `/ingest` was reduced to
registration with bundles and `scripts/doc2md.ps1` as the only
conversion path, git persistence arrived with `/save` and the pre-save
check, and the assignment turned from short and airy to complete and
precise. Release notes were introduced with this approval. For the user
of the engine this is the version that works the chain by naming the
artefact wanted and generates its outputs instead of editing them by
hand.

### Added
- `RELEASE-NOTES.md`, rendered from `recipes/release-notes.md`
  (POS.0730). For you: you can read what each version of the system
  brought.
- `scripts/doc2md.ps1` (markitdown) as the only document-to-Markdown
  path, with `-Suffix` (POS.0180, `/ingest`). For you: you convert
  documents with one script, and `/ingest` uses it.
- Challenger personas: `/challenge <persona>`, one agent per persona,
  bare `/challenge` lists the roster; first persona `cto` (POS.0400,
  POS.0420). For you: you choose who challenges you.
- `/check-forge` gains "Recipes and renders" and `/check` the
  per-project equivalent (POS.0540). For you: your recipes and renders
  are checked for shape, inputs and staleness.
- `recipes/readme.md` v0.1; the README rendered for the first time
  (POS.0720). For you: the README is generated, and you change it
  through its recipe.
- `/forge`: bare a state map, `/forge <state>` works on that artefact,
  one definition file per state (POS.0580). For you: you work the chain
  by naming the artefact you want.
- Renders: `recipes/<recipe>.md` iterated, `/render <recipe>`
  generates `renders/<recipe>.md` with provenance;
  `templates/recipe.md`; the ledger's Renders table (POS.0710). For you:
  you iterate the recipe and regenerate the output.
- Every source bundle carries a `00-INDEX.md`, created by `/ingest` when
  missing (POS.0180). For you: a bundle you ingest is catalogued for
  you.
- Source bundles: `sources/<slug>/` as one source with one ledger entry
  (POS.0180). For you: you can ingest a set of related files as one
  source.
- `/save`: the scope-routed check, findings settled, then the script
  (POS.0570). For you: you save through one command with the check built
  in.
- POS.0070: Claude criticises, challenges, inspires and lays out
  options; the principal composes (CLAUDE.md Roles). For you: nothing
  becomes content because Claude proposed it.
- The pre-save conformance check (POS.0570); shared
  `.claude/settings.json` with the model pin and the permission policy.
  For you: a save through Claude is checked first, and the settings come
  with the clone.
- Git persistence: `forge-save.ps1` and `forge-pull.ps1`, linear history
  on `main` (POS.0550); `logo.png` as the project avatar (POS.0560). For
  you: you save and sync with two scripts.

### Changed
- An assignment carries the complete in-scope substance, length whatever
  fidelity requires; "short and airy" dropped (POS.0130, CLAUDE.md
  directive 8). For you: your assignment is as long as the subject needs
  and omits nothing silently.
- `/save` re-renders the README unconditionally on a save touching the
  core (POS.0570). For you: the README is current after every core save.
- `/challenge <persona> [artefact]` may target any chain artefact,
  default `intent` (POS.0420, POS.0450, DEC.0020). For you: you can
  challenge an assignment as well as an intent.
- Challenges carry a severity (dealbreaker | major | minor) and a wider
  epistemic scale; anti-fabrication discipline (POS.0420). For you: you
  see how serious each challenge is and how sure the challenger is.
- Challenge files carry the persona in their name. For you: you see at a
  glance which persona wrote a challenge.
- The README's "How it is used" splits into the general flow and a
  worked example (readme recipe 0.2). For you: you see a real project's
  flow.
- A recipe's template fixes structure and placement, never wording
  (POS.0710). For you: each render re-derives the words from the current
  inputs.
- Recipes exempt from the versioning apparatus (POS.0710; reversed at
  3.21). For you: your recipes carried only a version and a date.
- CLAUDE.md's Ledger section enumerates all ledger tables. For you: you
  can look up every table in one place.
- README.md is a render of the forge project (POS.0720); everything the
  forge produces is Markdown (POS.0590). For you: you convert formats
  outside the forge.
- `/ingest` stores, registers and catalogues only; the ledger's State
  column replaced by free-text Purpose (POS.0180). For you: you decide
  how and when each source is used.
- `/new-project` creates `00-brief.md` with the header pre-filled
  (POS.0110). For you: you paste your text into a ready file.
- `/save` drafts the commit message unless `-m` is given. For you: you
  confirm a proposed message instead of writing one.
- OS-level sandboxing dropped for the permission system (POS.0520). For
  you: the shell works on Windows; you approve through prompts and
  allowlists.
- The forge's self-description: "a workshop where thought is tempered
  and shaped" (POS.0620). For you: the README no longer presents the
  forge as a machine for assignments.

### Removed
- `/clarify` and `/draft`, without aliases. For you: use `/forge intent`
  and `/forge assignment`.
- The fixed assignment size limit (POS.0130, CLAUDE.md directive 8). For
  you: your assignment may be as long as the subject needs.

### Rejected
- Staleness detection for the README (POS.0570). For you: nothing to
  configure.
- Proposing rewrites, interactivity, unbounded breadth for the
  challenger (POS.0420). For you: a challenger stays sharp and few.

## 1.0 - 2026-08-02 - approved

The first baseline declared the engine as designed: a chain ending at
the assignment, two independent reviewers, conformance commands and the
write-once-per-round cadence. On the way from 0.1 the forge was reframed
as a general engine usable by anyone with the growth path beyond the
assignment as its primary ambition, gained `sources/` with `/ingest`,
the `/check-forge` and `/check` commands and the `/ledger` report, and
settled that `/challenge` runs before the first draft. For the user of
the engine this is a working engine with a fixed vocabulary and a
process that writes once per round, on confirmation.

### Added
- `/check-forge` and `/check [slug]`, advisory and read-only (POS.0540).
  For you: you can check conformance without anything being changed.
- `sources/` per project and `/ingest`; the ledger's Sources table
  (POS.0180). For you: you can register external inputs in a project.
- The core (CLAUDE.md), the templates and the command set; the group BRD
  conventions and the Forge of Thought naming. For you: you get a
  working engine.

### Changed
- Write once per iteration round for any working conversation, promoted
  to a prime directive (POS.0190). For you: the intent is written at the
  round's end on your confirmation, or whenever you order it.
- "Chaotic" dropped from the tagline and the essence (POS.0600); the
  README's planned extensions match the intent. For you: the forge
  presumes nothing about your thoughts.
- `/status` renamed `/ledger` (DEC.0030); the expansion intent recorded
  as POS.0700. For you: you call `/ledger` for the state report.
- `/challenge` runs before the first draft, further runs at the solver's
  discretion (POS.0450, DEC.0020). For you: you challenge once before
  drafting and again when you choose.
- No dates in source filenames; origin dates best-effort in the ledger;
  a bare `/ingest` sweeps `sources/`; `/status` reports unregistered
  sources. For you: you drop a file into `sources/` under a plain name
  and it gets registered.
- The forge is a general engine usable by anyone; the growth path toward
  BRD and beyond as the primary ambition, version 1 ending at the
  assignment (00-brief.md). For you: the forge is for your thinking
  whoever you are.

### Removed
- The premature `/elaborate` mechanics (THR.0020, THR.0030). For you:
  nothing to do.

### Fixed
- README title typo; a heading level; a REJ.0125 citation. For you:
  nothing to do.

### Rejected
- Back-filling DEC records (DEC.0040). For you: decisions are recorded
  from now on, not retroactively.
