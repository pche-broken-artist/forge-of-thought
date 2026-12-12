---
project: forge
render: readme
generated: 2026-12-12
recipe: recipes/readme.md v0.91
inputs:
  - CLAUDE.md
  - projects/forge/10-intent.md v7.41
  - .claude/skills/forge/states/
  - docs/README.md v7.41
  - RELEASE-NOTES.md
  - docs/articles/forge-evolution.png
  - docs/articles/forge-infographic.png
  - docs/articles/forge-chain.png
---

# Forge of Thought 7.41

*A workshop where thought is tempered and shaped.* · [Documentation](docs/README.md) · [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/) · [Release notes](RELEASE-NOTES.md)

**New here? Watch first.** Ten videos and eight short clips of real
sessions, in two languages, show the forge at work before a word of
this README is read:
[Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/).

Forge of Thought is an **AI cognitive extension** of a thinking human,
the **principal**: whoever's thinking is being forged. It takes a raw,
half-formed idea (a process redesign, a platform initiative, an
organisational change, a D&D campaign) and tempers it into a precise,
self-contained handover for whoever delivers it: a team, a colleague,
your future self. The thinking comes out whole, attacked before
reality attacks it, and kept, and every decision in it stays yours.
**It proposes; you decide.** It does so in three forms:

- **It thinks with you.** It interviews and probes, criticises,
  challenges and inspires; it extracts what the principal has not yet
  articulated and lays out options with their trade-offs.
- **It keeps the work consistent.** Nothing wanders off in forgotten
  chats: the thinking lives in versioned, templated artefacts, with
  decisions, state and history keeping themselves in order and
  consistency guarded across every output.
- **It carries the tedious work.** Audience-facing outputs, a pitch,
  a deck, this README, the whole documentation, are **renders**:
  generated from the artefacts, regenerated whenever the thinking
  moves, never written by hand twice.

Technically the forge is a git repository: slash commands and isolated
agents (challenger personas, critic lenses and checks) for Claude
Code, templates, and the conventions binding them. It is a place where
thoughts are forged, as far as each one needs; today its chain reaches
from the brief down to the SAD.

Short on time? One picture shows the whole forge; open it for its full
size.

[![Forge of Thought on one page](docs/articles/forge-infographic.png)](docs/articles/forge-infographic.png)

Two one-page notes say it in words:
[for a CTO](https://github.com/pche-broken-artist/forge/blob/main/renders/cto-pitch.md)
and
[for a CEO](https://github.com/pche-broken-artist/forge/blob/main/renders/ceo-pitch.md).
Each has a Word version beside it.

## 1. Better with AI, or replaced by it?

Forge of Thought is for those who chose to be better. The failure
modes it exists to remove:

- Thinking scattered across chat sessions that die, taking their
  context with them.
- Handovers whose completeness depends on the mood of the day they
  were written.
- The same thinking retold to every audience, a pitch, a deck, a
  mail, each version rewritten by hand and drifting from the others.
- Feedback and decisions with no place to land, so the same ground is
  fought over twice.
- Assumptions nobody attacked before reality did.

## 2. Watch it work

Every video is a real session of the forge, cut to a few minutes and
played in the browser as a simulated terminal with captions, in two
languages, nothing staged.

- **How a brief is born.** A brief is found by questions, critiqued
  from outside, researched, approved and mined.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation)
  · [read](docs/use/write-a-brief.md)
- **One item, one verdict.** A list is settled one item per message
  with the verdict line, and written once at the end of the round.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#02-walkthrough)
  · [read](docs/use/walk-through-a-list.md)
- **From the brief to the intent.** The brief is mined into positions,
  rejections and threads, cited at its version.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#03-brief-to-intent)
  · [read](docs/use/forge-the-intent.md)
- **A critic and walking its findings.** An isolated reviewer of
  document quality reports, and its findings are mended or rejected
  with a reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#04-critique)
  · [read](docs/use/critique-the-documents.md)
- **A check at a save.** A save runs the check and its conformance
  findings are settled before the commit, a release running more.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#05-check-at-save)
  · [read](docs/use/save-your-work.md)
- **A challenger: peer review of the substance.** A persona attacks the
  thinking; what is accepted goes into the intent, and what is rejected
  keeps its reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger)
  · [read](docs/use/challenge-the-thinking.md)
- **History and threads.** Why an item changed is one command away, and
  the open threads are the project's memory.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#07-history-threads)
  · [read](docs/use/read-the-history-of-an-item.md)
- **Solution design: a new layer of the chain.** The chain grows by a
  definition and a template, up to the first solution design.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact)
  · [read](docs/extend/add-an-artefact.md)
- **The BRD, a new artefact.** A new artefact goes from its definition
  to its first document.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#12-brd)
  · [read](docs/use/write-a-brd.md)
- **Research: a plan, two LLMs and a synthesis.** The plan is confirmed
  before the search, the same cards run on two model families, and a
  synthesis joins them.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#13-deep-research)
  · [read](docs/use/research-a-topic.md)

The whole course is at the
[course page](https://pche-broken-artist.github.io/forge-of-thought/videos/),
where each video has its scenes as chapters and the language is a
switch, and where eight short clips stand in the order of a talk.

## 3. Ask the forge

Once the forge runs (the Quickstart below), the quickest way to learn
how it works is to ask it. `/man` is its manual and has no text of its
own: every answer is read at that moment from the forge's own
definitions and documentation.

```
/man                    # every command and working method, one line each
/man save               # the page of one command
/man walkthrough        # the page of one working method
/man how do I bring a document from outside into a project?
/man --deep why do the reviewers never see the conversation?
```

**Ask in your own words.** A question in plain language, in the
language you talk to Claude in, on how a thing is rightly done in the
forge, gets the way the forge has for it: what to type and what
matters on that way, read from the documentation in that run and never
from memory, with the pages named at the end. Where the forge has
nothing for it, the answer says so.
([Look up a command, or ask how to do something](docs/use/look-up-a-command.md))

**Ask for the wider explanation: `--deep`.** With `--deep` before the
question the answer takes a second part: how the thing works in
general, the principles of language models and agents behind what the
forge does, taken from the article
[Behind the Forge](docs/articles/behind-the-forge.md), each figure
with the reservation and the reference the article gives it. It takes
longer, so it is a switch and not the default; it is the way to check
what you heard about the forge in a talk.

## 4. What you get

- A versioned document chain growing from a **brief**, your idea put
  together and yours by your approval, through the **intent**, the
  briefs chiselled into what the principal holds, to the layers your
  project needs, an assignment to hand over and a solution design
  among them. ([The document chain](docs/about/the-document-chain.md))
- An elicitation interview that forges the intent.
  ([Elicitation](docs/about/elicitation.md))
- Blind adversarial reviewers, critics of the documents, challengers
  of the thinking and checks of the conventions, every verdict
  recorded. ([The isolated reviewers](docs/about/isolated-reviewers.md))
- Audience-specific renders generated from **recipes**, versioned
  files of inputs, audience, instructions and output template,
  including an actual PowerPoint file through your own template.
  ([Renders and recipes](docs/about/renders-and-recipes.md))
- External sources registered immutably and used only as the
  principal directs.
  ([Sources and research](docs/about/sources-and-research.md))
- Research from a plan the principal confirms first, quick or deep, on
  a second model family where he names one.
  ([How a research is made](docs/about/the-research.md))
- Work products, a model, an analysis, a mail that needs work of its
  own, each made from a specification that says the way and the why.
  ([The work product](docs/about/the-work-product.md))
- A memory that outlives the chat: the history of every item one
  command away, an unfinished matter waiting in a thread, every
  verdict in the decisions.
  ([Versioning and history](docs/about/versioning-and-history.md))
- Everything in files and git: nothing depends on a chat's memory.
  ([Persistence in git](docs/about/persistence-in-git.md))

## 5. What is new in 7.0

**The forge's own project stands apart.** The project in which the
forge is designed by its own process is a repository of its own beside
the engine, so you clone the engine alone and nothing you run reads
that project. Version 7 is the point to pull to.
([Projects and the engine](docs/about/projects-and-the-engine.md))

**The scripts are under test.** The engine's scripts are tested on a
synthetic fixture, a made-up project of the current shape, never a
copy of a real one. A change to a script or a template is proved
before it is taken, and no content of a real project enters the public
engine. ([The tests](docs/about/the-tests.md))

**User stories are a layer of the chain.** Between a BRD and a
solution design a project may carry user stories: behaviour seen from
the outside that the stakeholders approve as a whole, the delivery
builds from and the testers write their test cases from. The layer was
built by a user of the forge in a clone of their own and taken into
the engine by merge request.
([The user stories](docs/about/the-user-stories.md))

**The requirement verb is a rule of kind.** An item of an assignment
or a BRD is an obligation in the indicative in the artefact's own
language, never a conditional, a permission or a wish. Every
requirement therefore reads as binding, in whatever language the
project is written.
([Requirement style and Story style](docs/reference/requirement-style.md))

**What waits on GitHub is in the map.** The map of a project tells you
that a pull request, an issue or a discussion waits on your
repository, on the morning it arrives. The map itself only reads.
([What the forge reads on GitHub, and what it posts](docs/about/what-the-forge-reads-on-github.md))

**A code of conduct and a security policy.** The engine carries the
Contributor Covenant and a security policy as two fixed files of its
root. A security problem is reported privately through the
repository, never in a public issue.
([The security policy and the code of conduct](docs/about/the-security-policy-and-the-code-of-conduct.md))

**`/test` runs the engine's tests.** It is the one door to the tests,
to be run after a change to a script. As a user you install nothing
new; a contributor adds pytest, and a pull request on a script carries
its test. ([Run the tests](docs/use/run-the-tests.md))

**Since 7.0**

- The check `boundary` tells you, after a round on an intent that has
  a solution design, what belongs in the other document.
  ([Checks](docs/reference/checks.md))
- `/github` takes up what a visitor wrote on GitHub, registers it,
  opens a thread from it and posts a reply, each on your word.
  ([Take up what a visitor wrote on GitHub](docs/use/take-up-what-a-visitor-wrote.md))
- `/new-reviewer` adds a critic lens, a challenger persona or a check
  without your knowing by heart what one is made of.
  ([Add a reviewer](docs/extend/add-a-reviewer.md))
- The SAD is an artefact of the chain: what one solution is built
  from, its building blocks and interfaces classified, and what that
  does to the architecture as it stands, worked with `/forge sad`.
  ([The SAD](docs/about/the-sad.md))
- The challenger persona `architecture-board` challenges a SAD as the
  approving board would, and approves nothing.
  ([Challenger personas](docs/reference/challenger-personas.md))
- The check `sad` verifies the mechanics of a SAD.
  ([Checks](docs/reference/checks.md))

The full account of every release is in
[RELEASE-NOTES.md](RELEASE-NOTES.md).

## 6. Quickstart

**First, once per machine**

```
# git, Python and Claude Code installed first: docs/start/install.md
git clone <this repository>    # you are looking at it
claude                         # always from the engine root
/setup                         # first run only: docs/start/setup.md
```

The forge is developed on Windows, its tests run in CI on Linux and
Windows at every push, and its conversions and hooks are written to
run unchanged on Linux and macOS.

**Starting a new project**

```
/new-project my-idea
/forge intent
git -C projects/my-idea init -b main   # in your own terminal, at the engine root:
                                       # Claude writes nothing into git itself;
                                       # the init and a remote are your one-off act
/save                                  # a save that commits nothing names its cause
                                       # (no repository, or no git identity for the
                                       # host): docs/start/first-result.md
```

**Bringing an existing project**

```
/import-project <project url>   # clones into projects/
/forge <project-slug>           # the slug is the repository's name; select the
                                # project before any work: the forge cannot guess it
```

Each project lives inside `projects/<slug>/` as a git repository of its
own, which the engine does not track: that is why you name it first.
`projects/forge` is the forge's own project, the exemplar every render
and page of the documentation derives from, a public repository of its
own at github.com/pche-broken-artist/forge, cloned beside the engine by
whoever develops it; a user never needs it. The first sitting from
nothing to a saved intent is
[Get a first result](docs/start/first-result.md).

## 7. The document chain in one picture

![The document chain](docs/articles/forge-chain.png)

- **Brief**: the principal's idea put together, found with Claude or
  handed over, approved when done.
  ([The brief](docs/about/the-brief.md))
- **Intent** (`10-intent.md`): the briefs chiselled into what the
  principal holds. ([The intent](docs/about/the-intent.md))
- **Assignment** (`20-assignment.md`): the intent's in-scope substance
  carried to the recipients in a joint pass.
  ([The assignment](docs/about/the-assignment.md))
- **BRD** (`30-brd.md`): the business requirements, the assignment or
  the intent broken into rules, behaviour and qualities the
  stakeholders can review and the delivery can estimate.
  ([The BRD](docs/about/the-brd.md))
- **User stories** (`35-user-stories.md`): the requirements broken into
  stories of behaviour that the stakeholders approve as a whole, the
  delivery builds from and the testers test from.
  ([The user stories](docs/about/the-user-stories.md))
- **Solution design** (`40-solution-design.md`): how the things wanted
  are realised, part by part, with the choices they rest on.
  ([The solution design](docs/about/the-solution-design.md))
- **SAD** (`50-sad.md`): what one solution is built from, its building
  blocks and interfaces classified by their role in the change, and
  what that does to the architecture as it stands.
  ([The SAD](docs/about/the-sad.md))

Below the intent a project takes the layers it needs, none a condition
of another, and many end at the intent.

> A render is never edited by hand: what is iterated is its recipe.

## 8. Planned architecture

![From a monolith to a family of forges](docs/articles/forge-evolution.png)

Forge of Thought grows in four steps.

1. **Up to 7.0, one monolith.** The general base, the operating layer
   of Forge of Thought and the project that designs it lived in one
   repository.
2. **At 7.0, the definition separated.** The forge's own project, in
   which the forge is designed by its own process, is a repository of
   its own.
3. **Next, the AI engine separated.** The general base, Anvil, with the
   histories, the ledger, research and the mechanics of critique,
   challenge and check, becomes a plugin of Claude Code apart from the
   operating layer of Forge of Thought.
4. **Then further forges.** One forge for everything makes no sense:
   each field needs its own elicitation, lenses and checks. Further
   forges grow on the same base, Forge of Proof for tests and Forge of
   Form for UX/UI and the web prototype, each with its own framework
   and its own definition, an ecosystem rather than one forge.

Anvil, Forge of Proof and Forge of Form are working names.

## 9. Documentation

The documentation of the forge is in [`docs/`](docs/README.md), pages
of one topic each, generated from the engine like this README.

- **The user**: watch
  [How a brief is born](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation),
  then begin with [What Forge of Thought is](docs/start/what-it-is.md).
- **The extender**: watch
  [Solution design: a new layer of the chain](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact),
  then begin with
  [What the forge is made of](docs/extend/what-it-is-made-of.md).
- **The evaluator**: watch
  [A challenger: peer review of the substance](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger),
  then begin with
  [What the forge is and is not](docs/about/what-it-is-and-is-not.md).

The documentation was generated on 2026-12-12 for Forge of Thought at
version 7.41, as its index says too.

- [Where to start](docs/README.md#where-to-start): the first pages for
  each of the three readers.
- [Start](docs/README.md#start): what the forge is, what to install,
  the first setup and a first result.
- [Use](docs/README.md#use): one page per task, from starting a
  project to releasing, researching and rendering.
- [About](docs/README.md#about): why the forge works as it does,
  concept by concept.
- [Extend](docs/README.md#extend): how the forge is changed and grown,
  by a new artefact, reviewer, genre, command, script or engine.
- [Reference](docs/README.md#reference): the exact tables, formats and
  listings to look things up in.
- [Articles](docs/README.md#articles): longer pieces that read beside
  the documentation, on why the forge works the way it does.

Each video is a screenplay rendered from the session records of the
principal's rollout project and made into a player file by
`scripts/md2video.py`. The files live in `docs/videos/`, served as the
course page, and the documentation on making one is the page
[Make a teaching video from a recipe](docs/use/make-a-video-from-a-recipe.md).

## 10. Author and licence

Forge of Thought © Petr Chlumsky (PCHe) - petr.chlumsky@gmail.com.
Licensed under [CC BY 4.0](LICENSE): use and adapt it freely; credit
the author and link to this repository. The code of conduct,
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), is the Contributor Covenant
3.0 under CC BY-SA 4.0.

Feedback, ideas and changes are welcome: see
[CONTRIBUTING.md](CONTRIBUTING.md).

## 11. About this README

This file is a render of `projects/forge`: it is never edited by hand
and is regenerated by `/render readme` whenever the process changes,
and by every `/release` of the engine. Fixes go into the recipe or its
inputs, and changes of the system are recorded in `projects/forge/`.
The documentation in `docs/` is generated the same way, from the
engine, and its index says when and for which version. The YAML
front-matter at the top of this file records its provenance and is
kept by design.

_Last updated: 2026-12-12_
