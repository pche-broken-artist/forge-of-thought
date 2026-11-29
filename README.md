---
project: forge
render: readme
generated: 2026-11-29
recipe: recipes/readme.md v0.82
inputs:
  - CLAUDE.md
  - projects/forge/10-intent.md v7.26
  - .claude/skills/forge/states/
  - docs/README.md v7.26
  - RELEASE-NOTES.md
  - projects/forge/renders/forge-evolution.png
---

# Forge of Thought 7.26

*A workshop where thought is tempered and shaped.* · [Documentation](docs/README.md) · [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/) · [Release notes](RELEASE-NOTES.md)

**New here? Watch first.** Ten videos and eight short clips of real
sessions, in two languages, show the forge at work before a word of this
README is read:
[Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/).

Forge of Thought is an **AI cognitive extension** of a thinking human,
the **principal**: whoever's thinking is being forged. It takes a raw,
half-formed idea - a process redesign, a platform initiative, an
organisational change, a D&D campaign - and tempers it into a precise,
self-contained handover for whoever delivers it: a team, a colleague,
your future self. It rests on one principle, **the machine carries every
part of the work that is not deciding**, in three forms:

- **It thinks with you.** It interviews and probes, criticises,
  challenges and inspires; it draws out what you have not yet
  articulated and lays out options with their trade-offs. It proposes;
  you decide.
- **It keeps the work consistent.** Nothing wanders off in forgotten
  chats: the thinking lives in versioned, templated artefacts, with
  decisions, state and history keeping themselves in order and
  consistency guarded across every output.
- **It carries the tedious work.** Audience-facing outputs - a pitch, a
  deck, this README, the whole documentation - are **renders**:
  generated from the artefacts, regenerated whenever the thinking moves,
  never written by hand twice.

Technically the forge is a git repository: slash commands and isolated
agents - challenger personas and critic lenses - for Claude Code,
templates, and the conventions binding them. It is a place where
thoughts are forged, and its chain of documents today reaches from a
brief to a solution design.

Short on time? Two one-page notes say it briefly:
[for a CTO](https://github.com/pche-broken-artist/forge/blob/main/renders/cto-pitch.md)
and
[for a CEO](https://github.com/pche-broken-artist/forge/blob/main/renders/ceo-pitch.md).
Each has a Word version beside it.

## 1. Better with AI, or replaced by it?

Forge of Thought is for those who chose to be better. The failure modes
it exists to remove:

- thinking scattered across chat sessions that die, taking their context
  with them;
- handovers whose completeness depends on the mood of the day they were
  written;
- the same thinking retold to every audience - a pitch, a deck, a mail -
  each version rewritten by hand and drifting from the others;
- feedback and decisions with no place to land, so the same ground is
  fought over twice;
- assumptions nobody attacked before reality did.

## 2. Watch it work

Every video is a real session of the forge, cut to a few minutes and
played in the browser as a simulated terminal with captions, in two
languages, nothing staged.

- **How a brief is born.** A brief found by questions, with a critique
  from outside, research, the approval and the mining.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation) ·
  [read](docs/use/write-a-brief.md)
- **One item, one verdict.** A list settled one item per message, each
  closed by the verdict line, with one write at the end of the round.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#02-walkthrough) ·
  [read](docs/use/walk-through-a-list.md)
- **From the brief to the intent.** The brief mined into positions,
  rejections and threads, and cited at its version.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#03-brief-to-intent) ·
  [read](docs/use/forge-the-intent.md)
- **A critic and walking its findings.** An isolated reviewer of
  document quality, its findings mended or rejected with a reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#04-critique) ·
  [read](docs/use/critique-the-documents.md)
- **A check at a save.** A save runs the check and conformance findings
  are settled before the commit; a release runs more.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#05-check-at-save) ·
  [read](docs/use/save-your-work.md)
- **A challenger: peer review of the substance.** A persona attacks the
  thinking; what is accepted goes into the intent, what is rejected
  keeps its reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger) ·
  [read](docs/use/challenge-the-thinking.md)
- **History and threads.** Why an item changed is one command away, and
  the open threads are the project's memory.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#07-history-threads) ·
  [read](docs/use/read-the-history-of-an-item.md)
- **Solution design: a new layer of the chain.** The chain grows by a
  definition and a template, up to the first solution design.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact) ·
  [read](docs/extend/add-an-artefact.md)
- **The BRD, a new artefact.** A new artefact followed from its
  definition to its first document.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#12-brd) ·
  [read](docs/use/write-a-brd.md)
- **Research: a plan, two LLMs and a synthesis.** The plan confirmed
  before the search, the same cards on two model families, and the
  synthesis.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#13-deep-research) ·
  [read](docs/use/research-a-topic.md)

The whole course is at the
[course page](https://pche-broken-artist.github.io/forge-of-thought/videos/),
where each video has its scenes as chapters and the language is a
switch, and where the eight short clips stand in the order of a talk.

## 3. What you get

- A versioned document chain growing from a **brief** - your idea put
  together, yours by your approval - through the **intent** - the
  current state of what you hold and why - to the layers your project
  needs, an assignment to hand over and a solution design among them
  ([the document chain](docs/about/the-document-chain.md)).
- An elicitation interview that forges the intent, one question per
  message ([elicitation](docs/about/elicitation.md)).
- Blind adversarial reviewers - critics of the documents, challengers of
  the thinking, checks of the conventions - with every verdict recorded
  ([the isolated reviewers](docs/about/isolated-reviewers.md)).
- Audience-specific renders, each generated from its **recipe**, the
  versioned file that says how the output is made; an actual PowerPoint
  file through your own template is among them
  ([renders and recipes](docs/about/renders-and-recipes.md)).
- External sources registered immutably and used only as you direct
  ([sources and research](docs/about/sources-and-research.md)).
- Everything in files and git, nothing depending on a chat's memory
  ([persistence in git](docs/about/persistence-in-git.md)).

## 4. What is new in 7.0

**The forge's own project is a repository of its own.** You clone the
engine alone, and nothing you run reads the project the forge is
designed in. Whoever develops the engine clones that project beside it
once ([projects and the engine](docs/about/projects-and-the-engine.md)).

**The scripts are under test.** The tests run on a synthetic fixture
that contains nothing of any real project. A change that breaks a script
is seen at the push, before anyone pulls it
([the tests](docs/about/the-tests.md)).

**User stories are a layer of the chain.** Between a BRD and a solution
design your project may carry user stories: behaviour the stakeholders
approve as a whole, the delivery builds from and the testers test from.
The layer was built by another person in a clone of their own and
accepted from a merge request
([the user stories](docs/about/the-user-stories.md)).

**The requirement verb is a rule of kind.** A requirement is an
obligation in the indicative, written in the artefact's own language,
and only an English one says shall. The document the stakeholders
approve is therefore the one the chain holds, not a translation of it
([requirement style](docs/reference/requirement-style.md)).

**What waits on GitHub is read into the map.** The `/forge` map tells
you what lies on the remote outside git, pull requests and discussions
among it. A contribution seen on the morning it arrives costs nothing;
seen after a week of your own rounds it costs a conflict
([what the forge reads on GitHub](docs/about/what-the-forge-reads-on-github.md)).

**A code of conduct and a security policy.** You can report a security
problem privately and know what is promised to you in return. Both files
are fixed, not generated, and change only on the principal's word
([the security policy and the code of conduct](docs/about/the-security-policy-and-the-code-of-conduct.md)).

**A new command, `/test`.** It runs the engine's tests, the one door to
them, and prints a red test as it failed. As a contributor you prove a
change of a script with it before you send it; as a user you need
nothing new ([run the tests](docs/use/run-the-tests.md)).

The full account is in [RELEASE-NOTES.md](RELEASE-NOTES.md).

## 5. Quickstart

**First, once per machine**

```
# git, Python and Claude Code installed first: docs/start/install.md
# clone this repository (you are looking at it), then, in its root:
claude            # always from the engine root
/setup            # first run only; what it asks: docs/start/setup.md
```

The forge is developed on Windows and its tests run in CI on Linux and
Windows at every push; the conversions and the two hooks are written to
run unchanged on Linux and macOS.

**Starting a new project**

```
/new-project my-idea
/forge intent

# in your own terminal, at the engine root: Claude writes nothing into
# git itself, the init and a remote are your one-off act
git -C projects/my-idea init -b main

/save             # a save that commits nothing names its cause (no
                  # repository, or no git identity for the host);
                  # docs/start/first-result.md says what to do
```

**Bringing an existing project**

```
/import-project <project url>   # clones into projects/
/forge <project-slug>           # the slug is the repository's name; select
                                # the project before any work - the forge
                                # cannot guess it
```

Each project lives inside `projects/<slug>/` as a git repository of its
own, which the engine does not track: that is why you name it first.
`projects/forge` is the forge's own project, the exemplar every render
and page of the documentation derives from, a public repository of its
own at
[github.com/pche-broken-artist/forge](https://github.com/pche-broken-artist/forge),
cloned beside the engine by whoever develops it; a user never needs it.
The first sitting from nothing to a saved intent is
[docs/start/first-result.md](docs/start/first-result.md).

## 6. The document chain in one picture

```mermaid
flowchart LR
    B["00-brief"] --> I["10-intent"] --> A["20-assignment"] --> BRD["30-brd"] --> US["35-user-stories"] --> SD["40-solution-design"]
    WP["any document (/work)"] --> RT(["renders: a translation, a summary, a video …"])
    I --> RI(["renders: a pitch, a deck, a summary, a video, a README …"])
    A --> RA(["renders: a mail, a handover deck, a video …"])
    A -.-> RFP["an RFP"]
    I -.-> ST["strategy"]
    SD -.-> IMP["implementation deck"]

    classDef built fill:#1f6feb,stroke:#1158c7,color:#ffffff
    classDef future fill:#c6dbfa,stroke:#1f6feb,color:#24292f
    classDef render fill:#2da44e,stroke:#1a7f37,color:#ffffff
    class B,I,A,BRD,US,SD,WP built
    class RFP,ST,IMP future
    class RI,RA,RT render
```

**Blue = chain artefacts and a work product (light = not built yet);
green = renders, the dots saying the list is open; dashed arrows =
growth that does not exist yet.**

- **Brief**: the principal's idea put together, found with Claude or
  handed over, approved when done ([the brief](docs/about/the-brief.md)).
- **Intent**: the briefs chiselled into what the principal holds
  ([the intent](docs/about/the-intent.md)).
- **Assignment**: the intent's in-scope substance carried to the
  recipients in a joint pass
  ([the assignment](docs/about/the-assignment.md)).
- **BRD**: the business requirements, the assignment or the intent
  broken into rules, behaviour and qualities the stakeholders can review
  and the delivery can estimate ([the BRD](docs/about/the-brd.md)).
- **User stories**: the requirements broken into stories of behaviour
  that the stakeholders approve as a whole, the delivery builds from and
  the testers test from
  ([the user stories](docs/about/the-user-stories.md)).
- **Solution design**: how the things wanted are realised, part by part,
  with the choices they rest on
  ([the solution design](docs/about/the-solution-design.md)).

Below the intent a project takes the layers it needs, none a condition
of another, and many end at the intent.

> A render is never edited by hand: what is iterated is its recipe.

## 7. Planned architecture

![From a monolith to a family of forges](https://raw.githubusercontent.com/pche-broken-artist/forge/main/renders/forge-evolution.png)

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

## 8. Documentation

The documentation of the forge is in [`docs/`](docs/README.md), pages of
one topic each, generated from the engine like this README.

- **The user**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation) how a brief is born, then begin with [What Forge of Thought is](docs/start/what-it-is.md).
- **The extender**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact) a new artefact, then begin with [What the forge is made of](docs/extend/what-it-is-made-of.md).
- **The evaluator**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger) a challenger, then begin with [What the forge is and is not](docs/about/what-it-is-and-is-not.md).

It was generated on 2026-11-29 for Forge of Thought at version 7.26; the
index says it too.

- [Start](docs/README.md#start): what the forge is, what must be on the
  machine, the first setup and the first result.
- [Use](docs/README.md#use): one page per job the forge has a command or
  a procedure for.
- [About](docs/README.md#about): one page per concept and per kind of
  artefact or part, the reasons included.
- [Extend](docs/README.md#extend): what the forge is made of, how a
  change is made, and one page per kind of addition.
- [Reference](docs/README.md#reference): the commands, the rosters, the
  conventions, the layout, the scripts, the templates and a glossary.

Each video is a screenplay rendered from the session records of the
principal's rollout project and made into a player file by
`scripts/md2video.py`. The files live in `docs/videos/`, served as the
course page, and the documentation on making one is the page
[Make a teaching video from a recipe](docs/use/make-a-video-from-a-recipe.md).

## 9. Author and licence

Forge of Thought © Petr Chlumsky (PCHe) - petr.chlumsky@gmail.com.
Licensed under [CC BY 4.0](LICENSE): use and adapt it freely; credit the
author and link to this repository. The code of conduct,
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), is the Contributor Covenant
3.0 under CC BY-SA 4.0.

Feedback, ideas and changes are welcome: see
[CONTRIBUTING.md](CONTRIBUTING.md).

## 10. About this README

This file is a render of `projects/forge`: never edited by hand,
regenerated by `/render readme` whenever the process changes and by
every `/release` of the engine. Fixes go into the recipe or the inputs,
and system changes are recorded in `projects/forge/`. The pages in
`docs/` are made the same way, from the engine, and their index says
when and for which version. The provenance front-matter at the top is
kept by design.

_Last updated: 2026-11-29_
