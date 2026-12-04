---
project: forge
render: readme
generated: 2026-12-04
recipe: recipes/readme.md v0.82
inputs:
  - CLAUDE.md
  - projects/forge/10-intent.md v7.30
  - .claude/skills/forge/states/
  - docs/README.md v7.30
  - RELEASE-NOTES.md
  - projects/forge/renders/forge-evolution.png
---

# Forge of Thought 7.30

*A workshop where thought is tempered and shaped.* · [Documentation](docs/README.md) · [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/) · [Release notes](RELEASE-NOTES.md)

**New here? Watch first.** Ten videos and eight short clips of real
sessions, in two languages, show the forge at work before a word of
this README is read:
[Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/).

Forge of Thought is an **AI cognitive extension** of a thinking human,
the **principal**: the person whose thinking is being forged, who
supplies the ideas, answers and decisions and has the final word on
all content. It takes a raw, half-formed idea - a process redesign, a
platform initiative, an organisational change, a D&D campaign - and
tempers it into a precise, self-contained handover for whoever
delivers it: a team, a colleague, your future self. It rests on one
principle - **the machine carries every part of the work that is not
deciding** - in three forms.

- **It thinks with you.** It interviews and probes, criticises,
  challenges and inspires; it extracts what you have not yet
  articulated and lays out options with their trade-offs. It
  proposes; you decide.
- **It keeps the work consistent.** Nothing wanders off in forgotten
  chats: the thinking lives in versioned, templated artefacts, with
  decisions, state and history keeping themselves in order and
  consistency guarded across every output.
- **It carries the tedious work.** Audience-facing outputs - a pitch,
  a deck, this README, the whole documentation - are **renders**:
  generated from the artefacts, regenerated whenever the thinking
  moves, never written by hand twice.

Technically, the forge is a git repository: slash commands and
isolated agents - challenger personas and critic lenses - for Claude
Code, templates, and the conventions binding them; a place where
thoughts are forged. Today its chain runs from a brief through the
intent to an assignment, a BRD, user stories and a solution design.

Short on time? Two one-page notes say it briefly:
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
- The same thinking retold to every audience - a pitch, a deck, a
  mail - each version rewritten by hand and drifting from the others.
- Feedback and decisions with no place to land, so the same ground is
  fought over twice.
- Assumptions nobody attacked before reality did.

## 2. Watch it work

Every video is a real session of the forge, cut to a few minutes and
played in the browser as a simulated terminal with captions, in two
languages, nothing staged.

- **How a brief is born.** A brief found by questions, a critique from
  outside, research, the approval and the mining.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation),
  [read](docs/use/write-a-brief.md))
- **One item, one verdict.** A list settled one item per message, with
  the verdict line and one write at the end of the round.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#02-walkthrough),
  [read](docs/use/walk-through-a-list.md))
- **From the brief to the intent.** The brief mined into positions,
  rejections and threads, cited at its version.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#03-brief-to-intent),
  [read](docs/use/forge-the-intent.md))
- **A critic and walking its findings.** An isolated reviewer of
  document quality, its findings mended or rejected with a reason.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#04-critique),
  [read](docs/use/critique-the-documents.md))
- **A check at a save.** A save runs the check, conformance findings
  are settled before the commit, and a release runs more.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#05-check-at-save),
  [read](docs/use/save-your-work.md))
- **A challenger: peer review of the substance.** A persona attacks
  the thinking; what is accepted goes into the intent, what is
  rejected keeps its reason.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger),
  [read](docs/use/challenge-the-thinking.md))
- **History and threads.** Why an item changed, one command away, and
  the open threads as the project's memory.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#07-history-threads),
  [read](docs/use/read-the-history-of-an-item.md))
- **Solution design: a new layer of the chain.** The chain grows by a
  definition and a template, here the first solution design.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact),
  [read](docs/extend/add-an-artefact.md))
- **The BRD, a new artefact.** A new artefact from its definition to
  its first document.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#12-brd),
  [read](docs/use/write-a-brd.md))
- **Research: a plan, two LLMs and a synthesis.** The plan confirmed
  before the search, the same cards on two model families, and the
  synthesis.
  ([watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#13-deep-research),
  [read](docs/use/research-a-topic.md))

The whole course is at the
[course page](https://pche-broken-artist.github.io/forge-of-thought/videos/),
where each video has its scenes as chapters and the language is a
switch, and where the eight short clips of the presentation shorts
stand in the order of a talk.

## 3. What you get

- A versioned document chain growing from a **brief** - your idea put
  together, yours by your approval - through the **intent**, the
  briefs chiselled into what you hold, to the layers your project
  needs, an assignment to hand over and a solution design among them.
  ([The document chain](docs/about/the-document-chain.md))
- An elicitation interview that forges the intent.
  ([Elicitation](docs/about/elicitation.md))
- Blind adversarial reviewers - critics of the documents, challengers
  of the thinking, checks of the conventions - every verdict
  recorded. ([The isolated reviewers](docs/about/isolated-reviewers.md))
- Audience-specific renders generated from **recipes**, versioned
  files that say how a render is made, including an actual PowerPoint
  file through your own template.
  ([Renders and recipes](docs/about/renders-and-recipes.md))
- External sources registered immutably and used only as the
  principal directs.
  ([Sources and research](docs/about/sources-and-research.md))
- Everything in files and git: nothing depends on a chat's memory.
  ([Persistence in git](docs/about/persistence-in-git.md))

## 4. What is new in 7.0

**The forge's own project is a repository of its own.** The project in
which the forge designs itself now lives beside the engine rather than
inside it, so a user clones the engine alone and nothing he runs reads
that project; `v7` is the point to pull to. Whoever develops the
engine brings it in once with `/import-project`.
([Projects and the engine](docs/about/projects-and-the-engine.md))

**The scripts are under test.** The scripts have tests run with pytest
on a synthetic fixture, and in CI on Linux and Windows at every push
and pull request. A change to a script or a template is proved before
it is read, and no content of a real project enters the public engine.
([The tests](docs/about/the-tests.md))

**User stories are a layer of the chain.** Between a BRD and a solution
design a project may carry user stories: behaviour seen from the
outside, which the stakeholders approve as a whole, the delivery
builds from and the testers test from. The layer was built by another
person in a clone of their own and taken in from the first merge
request of two people. ([The user stories](docs/about/the-user-stories.md))

**The requirement verb is a rule of kind.** An item of an assignment or
a BRD is an obligation in the indicative, in the artefact's own
language: `shall` in English, that language's own verb of obligation
elsewhere. The document the stakeholders approve is the one the chain
holds, in its own words.
([Requirement style and Story style](docs/reference/requirement-style.md))

**What waits on GitHub is read into the map.** The `/forge` map and
`/pull` say what waits on the remote outside git, the open pull
requests and the unanswered discussions, beside the state of the
branch. You learn on the morning it arrives that something waits on
your repository; the forge reads it only.
([What the forge reads on GitHub, and what it posts](docs/about/what-the-forge-reads-on-github.md))

**The code of conduct and the security policy are fixed files of the
root.** `SECURITY.md` says how a security problem is reported
privately, never in a public issue, and `CODE_OF_CONDUCT.md` is the
Contributor Covenant 3.0. Neither is a render, and a change to either
is the principal's word.
([The security policy and the code of conduct](docs/about/the-security-policy-and-the-code-of-conduct.md))

**`/test` runs the engine's tests.** One command runs pytest over the
tests and gives back the sum, with a red test as pytest printed it. Run
it after a change to a script; a release of the engine stops at a red
test. ([Run the tests](docs/use/run-the-tests.md))

The full account is in [RELEASE-NOTES.md](RELEASE-NOTES.md).

## 5. Quickstart

**First, once per machine**

```
# git, Python and Claude Code must be installed first (docs/start/install.md)
git clone <this repository>     # you are looking at it
claude                          # always from the engine root
/setup                          # first run only; what it asks: docs/start/setup.md
```

The forge is developed on Windows; its tests run in CI on Linux and
Windows at every push, and its scripts and hooks are written to run
unchanged on Linux and macOS.

**Starting a new project**

```
/new-project my-idea
/forge intent
git -C projects/my-idea init -b main   # in your own terminal at the engine root: Claude writes nothing into git itself; the init and a remote are your one-off act
/save                                  # a save that commits nothing names its cause (no repository, or no git identity for the host); docs/start/first-result.md says what to do
```

**Bringing an existing project**

```
/import-project <project url>   # clones into projects/
/forge <project-slug>           # the slug is the repository's name; select the project before any work - the forge cannot guess it
```

Each project lives inside `projects/<slug>/` as a git repository of
its own, which the engine does not track: that is why you name it
first. `projects/forge` is the forge's own project, the exemplar every
render and page of the documentation derives from, a public repository
of its own at github.com/pche-broken-artist/forge, cloned beside the
engine by whoever develops it; a user never needs it, and the first
sitting from nothing to a saved intent is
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

**Blue = chain artefacts and a work product (light = not built yet),
green = renders, the dots saying the list is open; dashed arrows =
growth that does not exist yet.**

- **Brief:** the principal's idea put together, found with Claude or
  handed over, approved when done. ([The brief](docs/about/the-brief.md))
- **Intent:** the briefs chiselled into what the principal holds.
  ([The intent](docs/about/the-intent.md))
- **Assignment:** the intent's in-scope substance carried to the
  recipients in a joint pass.
  ([The assignment](docs/about/the-assignment.md))
- **BRD:** the business requirements, the assignment or the intent
  broken into rules, behaviour and qualities the stakeholders can
  review and the delivery can estimate. ([The BRD](docs/about/the-brd.md))
- **User stories:** the requirements broken into stories of behaviour
  that the stakeholders approve as a whole, the delivery builds from
  and the testers test from.
  ([The user stories](docs/about/the-user-stories.md))
- **Solution design:** how the things wanted are realised, part by
  part, with the choices they rest on.
  ([The solution design](docs/about/the-solution-design.md))

Below the intent a project takes the layers it needs, none a
condition of another, and many end at the intent.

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

The documentation of the forge is in [`docs/`](docs/README.md), pages
of one topic each, generated from the engine like this README.

- **The user:** watch
  [how a brief is born](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation),
  then begin with [What Forge of Thought is](docs/start/what-it-is.md).
- **The extender:** watch
  [a new artefact](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact),
  then begin with
  [What the forge is made of](docs/extend/what-it-is-made-of.md).
- **The evaluator:** watch
  [a challenger](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger),
  then begin with
  [What the forge is and is not](docs/about/what-it-is-and-is-not.md).

The documentation was generated on 2026-12-04 for Forge of Thought at
version 7.30, as its index says too.

- [Start](docs/README.md#start): what the forge is, what to install,
  the first run and a first result.
- [Use](docs/README.md#use): how to do each thing with the forge, one
  command or task per page.
- [About](docs/README.md#about): why the forge works as it does, one
  idea per page.
- [Extend](docs/README.md#extend): how the forge is changed and grown,
  from an artefact to a reviewer, a command or a script.
- [Reference](docs/README.md#reference): the exact shapes, from the
  commands and the ID scheme to the templates and the glossary.

Each video is a screenplay rendered from the session records of the
principal's rollout project and made into a player file by
`scripts/md2video.py`. The files live in `docs/videos/`, served as the
course page, and making one is the page
[Make a teaching video from a recipe](docs/use/make-a-video-from-a-recipe.md).

## 9. Author and licence

Forge of Thought © Petr Chlumsky (PCHe) - petr.chlumsky@gmail.com.
Licensed under [CC BY 4.0](LICENSE): use and adapt it freely; credit
the author and link to this repository. The code of conduct,
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), is the Contributor Covenant
3.0 under CC BY-SA 4.0.

Feedback, ideas and changes are welcome: see
[CONTRIBUTING.md](CONTRIBUTING.md).

## 10. About this README

This file is a render of `projects/forge`: it is never edited by hand
and is regenerated by `/render readme` whenever the process changes,
and by every `/release` of the engine. Fixes go into the recipe or its
inputs. The documentation in `docs/` is generated the same way, from
the engine, and its index says when and for which version. The YAML
front-matter provenance at the top of this file is kept by design;
changes to the system are recorded in `projects/forge/`.

_Last updated: 2026-12-04_
