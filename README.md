---
project: forge
render: readme
generated: 2026-12-06
recipe: recipes/readme.md v0.85
inputs:
  - CLAUDE.md
  - projects/forge/10-intent.md v7.34
  - .claude/skills/forge/states/
  - docs/README.md v7.34
  - RELEASE-NOTES.md
  - projects/forge/renders/forge-evolution.png
---

# Forge of Thought 7.34

*A workshop where thought is tempered and shaped.* · [Documentation](docs/README.md) · [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/) · [Release notes](RELEASE-NOTES.md)

**New here? Watch first.** Ten videos and eight short clips of real
sessions, in two languages, show the forge at work before a word of
this README is read: [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/).

Forge of Thought is an **AI cognitive extension** of a thinking human,
the **principal**: whoever's thinking is being forged, and the final
authority on all of its content. It takes a raw, half-formed idea - a
process redesign, a platform initiative, an organisational change, a
D&D campaign - and tempers it into a precise, self-contained handover
for whoever delivers it: a team, a colleague, your future self. It is
a place where thoughts are forged, and it rests on one principle,
**the machine carries every part of the work that is not deciding**,
in three forms.

- **It thinks with you.** It interviews and probes, criticises,
  challenges and inspires; it draws out what you have not yet
  articulated and lays out the options with their trade-offs. It
  proposes; you decide.
- **It keeps the work consistent.** Nothing wanders off in forgotten
  chats: the thinking lives in versioned, templated artefacts, the
  decisions, the state and the history keep themselves in order, and
  consistency is guarded across every output.
- **It carries the tedious work.** Audience-facing outputs - a pitch,
  a deck, this README, the whole documentation - are **renders**:
  generated from the artefacts, regenerated whenever the thinking
  moves, never written by hand twice.

Technically, the forge is a git repository: slash commands and
isolated agents - challenger personas and critic lenses - for Claude
Code, templates, and the conventions that bind them. Today its chain
reaches from a brief through the intent to an assignment, a BRD, user
stories and a solution design.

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
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation)
  · [read](docs/use/write-a-brief.md)
- **One item, one verdict.** A list settled one item per message, the
  verdict line, one write at the end of the round.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#02-walkthrough)
  · [read](docs/use/walk-through-a-list.md)
- **From the brief to the intent.** The brief mined into positions,
  rejections and threads, cited at its version.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#03-brief-to-intent)
  · [read](docs/use/forge-the-intent.md)
- **A critic and walking its findings.** An isolated reviewer of
  document quality, its findings mended or rejected with a reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#04-critique)
  · [read](docs/use/critique-the-documents.md)
- **A check at a save.** A save runs the check, conformance findings
  settled before the commit, a release with more.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#05-check-at-save)
  · [read](docs/use/save-your-work.md)
- **A challenger: peer review of the substance.** A persona attacks
  the thinking; what is accepted goes into the intent, what is
  rejected keeps its reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger)
  · [read](docs/use/challenge-the-thinking.md)
- **History and threads.** Why an item changed, one command away; the
  open threads as the project's memory.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#07-history-threads)
  · [read](docs/use/read-the-history-of-an-item.md)
- **Solution design: a new layer of the chain.** The chain grows by a
  definition and a template, the first solution design.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact)
  · [read](docs/extend/add-an-artefact.md)
- **The BRD, a new artefact.** A new artefact from its definition to
  its first document.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#12-brd)
  · [read](docs/use/write-a-brd.md)
- **Research: a plan, two LLMs and a synthesis.** The plan confirmed
  before the search, the same cards on two model families, the
  synthesis.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#13-deep-research)
  · [read](docs/use/research-a-topic.md)

The whole course is at the
[course page](https://pche-broken-artist.github.io/forge-of-thought/videos/),
where each video has its scenes as chapters and the language is a
switch, and where the eight short clips stand in the order of a talk.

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
forge gets the way the forge has for it: what to type and what matters
on that way, read from the documentation in that run and never from
memory, with the pages named at the end. Where the forge has nothing
for it, the answer says so.
([Look up a command, or ask how to do something](docs/use/look-up-a-command.md))

**Ask for the wider explanation: `--deep`.** With `--deep` before the
question the answer takes a second part: how the thing works in
general, the principles of language models and agents behind what the
forge does, taken from the article
[Behind the Forge](docs/articles/behind-the-forge.md), each figure
with the reservation and the reference the article gives it. It takes
longer, so it is a switch and not the default. It is the way to check
what you heard about the forge in a talk.

## 4. What you get

- A versioned document chain growing from a **brief** - your idea put
  together, yours by your approval - through the **intent**, the
  briefs chiselled into what you hold, to the layers your project
  needs, an assignment to hand over and a solution design among them.
  ([The document chain](docs/about/the-document-chain.md))
- An elicitation interview that forges the intent, one question at a
  time. ([Elicitation](docs/about/elicitation.md))
- Blind adversarial reviewers - critics of the documents, challengers
  of the thinking, checks of the conventions - every verdict recorded.
  ([The isolated reviewers](docs/about/isolated-reviewers.md))
- Audience-specific renders generated from **recipes**, the versioned
  files that hold a render's inputs, audience, instructions and output
  template, including an actual PowerPoint file through your own
  template. ([Renders and recipes](docs/about/renders-and-recipes.md))
- External sources registered immutably and used only as the principal
  directs. ([Sources and research](docs/about/sources-and-research.md))
- Everything in files and git: nothing depends on a chat's memory.
  ([Persistence in git](docs/about/persistence-in-git.md))

## 5. What is new in 7.0

**The forge's own project stands apart.** The project in which the
forge is designed by its own process is a repository of its own beside
the engine, so you clone the engine alone and nothing you run reads
that project. Version 7 is the point to pull to.
([Projects and the engine](docs/about/projects-and-the-engine.md))

**The scripts are tested.** The scripts have tests on a synthetic
fixture, run in CI on Linux and Windows at every push and pull
request, so a change that breaks a script is caught before it is read,
and your own git configuration never bends a test.
([The tests](docs/about/the-tests.md))

**User stories are a layer of the chain.** Between a BRD and a
solution design a project may carry user stories: behaviour seen from
the outside that the stakeholders approve as a whole, the delivery
builds from and the testers test from. They are worked with
`/forge user-stories` and checked by a check of their own.
([The user stories](docs/about/the-user-stories.md))

**The requirement verb is a rule of kind.** An item of an assignment
or a BRD is an obligation in the indicative, never a conditional, a
permission or a wish; an artefact in another language takes that
language's own verb of obligation, and only an English one says
`shall`. ([Requirement style and Story style](docs/reference/requirement-style.md))

**What waits on GitHub is read into the map.** The `/forge` map and
`/pull` say what waits on the remote outside git, the open pull
requests and the unanswered discussions, so you see it on the morning
it arrives. The forge reads it and merges, answers and closes nothing
there.
([What the forge reads on GitHub, and what it posts](docs/about/what-the-forge-reads-on-github.md))

**A security policy and a code of conduct.** Two fixed files at the
engine root, `SECURITY.md` and `CODE_OF_CONDUCT.md`, tell you to report
a security problem privately, never in a public issue, and what is
expected of you before you take part.
([The security policy and the code of conduct](docs/about/the-security-policy-and-the-code-of-conduct.md))

**`/test` runs the engine's tests.** One command runs pytest over the
engine's tests and gives back the sum, a red test as pytest printed
it. Run it after a change to a script; a release of the engine runs it
too and stops at a red test.
([Run the tests](docs/use/run-the-tests.md))

The full account, release by release, is in
[RELEASE-NOTES.md](RELEASE-NOTES.md).

## 6. Quickstart

**First, once per machine**

```
# git, Python and Claude Code must be installed first (docs/start/install.md)
git clone <this repository>   # you are looking at it
claude                        # always from the engine root
/setup                        # first run only; what it asks: docs/start/setup.md
```

The forge is developed on Windows; its tests run in CI on Linux and
Windows at every push, and its conversions and hooks are written to
run unchanged on Linux and macOS.

**Starting a new project**

```
/new-project my-idea
/forge intent
git -C projects/my-idea init -b main   # in your own terminal, at the engine root:
                                       # Claude writes nothing into git itself; the init
                                       # and a remote are your one-off act
/save                                  # a save that commits nothing names its cause
                                       # (no repository, or no git identity for the host);
                                       # docs/start/first-result.md says what to do
```

**Bringing an existing project**

```
/import-project <project url>   # clones into projects/
/forge <project-slug>           # the slug is the repository's name; select the
                                # project before any work - the forge cannot guess it
```

Each project lives inside `projects/<slug>/` as a git repository of
its own, which the engine does not track: that is why you name it
first. `projects/forge` is the forge's own project, the exemplar every
render and page of the documentation derives from, a public repository
of its own at github.com/pche-broken-artist/forge, cloned beside the
engine by whoever develops it; a user never needs it. The first
sitting from nothing to a saved intent is
[docs/start/first-result.md](docs/start/first-result.md).

## 7. The document chain in one picture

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
  review and the delivery can estimate.
  ([The BRD](docs/about/the-brd.md))
- **User stories:** the requirements broken into stories of behaviour
  that the stakeholders approve as a whole, the delivery builds from
  and the testers test from.
  ([The user stories](docs/about/the-user-stories.md))
- **Solution design:** how the things wanted are realised, part by
  part, with the choices they rest on.
  ([The solution design](docs/about/the-solution-design.md))

Below the intent a project takes the layers it needs, none a condition
of another, and many end at the intent.

> A render is never edited by hand: what is iterated is its recipe.

## 8. Planned architecture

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

## 9. Documentation

The documentation of the forge is in [`docs/`](docs/README.md), pages
of one topic each, generated from the engine like this README.

- **The user:** watch
  [how a brief is born](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation),
  then begin with [What Forge of Thought is](docs/start/what-it-is.md).
- **The extender:** watch
  [a new artefact](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact),
  then begin with [What the forge is made of](docs/extend/what-it-is-made-of.md).
- **The evaluator:** watch
  [a challenger](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger),
  then begin with [What the forge is and is not](docs/about/what-it-is-and-is-not.md).

The documentation was generated on 2026-12-06 for version 7.34, as its
index says too.

- [Start](docs/README.md#start): what the forge is, what to install,
  the first setup and a first result in one sitting.
- [Use](docs/README.md#use): how each command is used, from starting a
  project to saving, releasing and pulling.
- [About](docs/README.md#about): why the forge works the way it does,
  concept by concept.
- [Extend](docs/README.md#extend): how the forge is changed and grown,
  by an artefact, a reviewer, a genre, a command, a script or an
  engine.
- [Reference](docs/README.md#reference): the exact tables, formats and
  rules, from the commands to the glossary.
- [Articles](docs/README.md#articles): longer pieces on why the forge
  works the way it does, Behind the Forge among them.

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

This file is a render of the forge's own project, `projects/forge`: it
is never edited by hand and is regenerated by `/render readme`
whenever the process changes, and by every `/release` of the engine.
Fixes go into the recipe or its inputs, and changes to the system are
recorded in `projects/forge/`. The documentation in `docs/` is
generated the same way, from the engine, and its index says when and
for which version. The YAML front-matter provenance at the top of this
file is kept by design.

_Last updated: 2026-12-06_
