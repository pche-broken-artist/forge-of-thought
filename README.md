---
project: forge
render: readme
generated: 2026-12-29
recipe: recipes/readme.md v0.92
inputs:
  - CLAUDE.md
  - projects/forge/10-intent.md v7.42
  - .claude/skills/forge/states/
  - docs/README.md v7.41
  - RELEASE-NOTES.md
  - docs/articles/forge-evolution.png
  - docs/articles/forge-infographic.png
  - docs/articles/forge-chain.png
---

# Forge of Thought 7.42

*A workshop where thought is tempered and shaped.* · [Documentation](docs/README.md) · [Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/) · [Release notes](RELEASE-NOTES.md)

**New here? Watch first.** Ten videos and eight short clips of real
sessions, in two languages, show the forge at work before a word of
this README is read:
[Videos](https://pche-broken-artist.github.io/forge-of-thought/videos/).

Forge of Thought is an **AI cognitive extension** of a thinking human,
the **principal**: whoever's thinking is being forged, and the final
authority on all of its content. It takes a raw, half-formed idea (a
process redesign, a platform initiative, an organisational change, a
D&D campaign) and tempers it into a precise, self-contained handover
for whoever delivers it: a team, a colleague, your future self. The
thinking comes out whole, attacked before reality attacks it, and
kept, and every decision in it is your own. **It proposes; you
decide.** It does so in three forms.

- **It thinks with you.** It interviews and probes, criticises,
  challenges and inspires; it extracts what you have not yet
  articulated and lays out options with their trade-offs.
- **It keeps the work consistent.** Nothing wanders off in forgotten
  chats: the thinking lives in versioned, templated artefacts, with
  decisions, state and history keeping themselves in order and
  consistency guarded across every output.
- **It carries the tedious work.** Audience-facing outputs (a pitch, a
  deck, this README, the whole documentation) are **renders**:
  generated from the artefacts, regenerated whenever the thinking
  moves, never written by hand twice.

Technically, Forge of Thought is a git repository: slash commands and
isolated agents (challenger personas, critic lenses and checks) for
Claude Code, templates, and the conventions binding them. It is a
place where thoughts are forged, and nothing is implemented in it: it
specifies. Today its chain of documents reaches from the idea put
together down to a solution design and an architecture document; a
chain ends where its project needs it to.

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
- The same thinking retold to every audience (a pitch, a deck, a
  mail), each version rewritten by hand and drifting from the others.
- Feedback and decisions with no place to land, so the same ground is
  fought over twice.
- Assumptions nobody attacked before reality did.

## 2. Watch it work

Every video is a real session of the forge, cut to a few minutes and
played in the browser as a simulated terminal with captions, in two
languages, nothing staged.

- **How a brief is born.** A brief is found by questions, takes a
  critique from outside and research, and is approved and mined.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation),
  [read](docs/use/write-a-brief.md)
- **One item, one verdict.** A list is settled one item per message,
  each closed by the verdict line, with one write at the end of the
  round.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#02-walkthrough),
  [read](docs/use/walk-through-a-list.md)
- **From the brief to the intent.** The brief is mined into positions,
  rejections and threads, cited at its version.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#03-brief-to-intent),
  [read](docs/use/forge-the-intent.md)
- **A critic and walking its findings.** An isolated reviewer reads
  the quality of the documents, and its findings are mended or
  rejected with a reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#04-critique),
  [read](docs/use/critique-the-documents.md)
- **A check at a save.** A save runs the check, the conformance
  findings are settled before the commit, and a release runs more.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#05-check-at-save),
  [read](docs/use/save-your-work.md)
- **A challenger: peer review of the substance.** A persona attacks
  the thinking; what is accepted goes into the intent, what is
  rejected keeps its reason.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger),
  [read](docs/use/challenge-the-thinking.md)
- **History and threads.** Why an item changed is one command away,
  and the open threads are the project's memory.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#07-history-threads),
  [read](docs/use/read-the-history-of-an-item.md)
- **Solution design: a new layer of the chain.** The chain grows by a
  definition and a template, shown on the first solution design.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact),
  [read](docs/extend/add-an-artefact.md)
- **The BRD, a new artefact.** A new artefact is followed from its
  definition to its first document.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#12-brd),
  [read](docs/use/write-a-brd.md)
- **Research: a plan, two LLMs and a synthesis.** The plan is
  confirmed before the search, the same cards run on two model
  families, and a synthesis follows.
  [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#13-deep-research),
  [read](docs/use/research-a-topic.md)

The whole course is at
[the course page](https://pche-broken-artist.github.io/forge-of-thought/videos/),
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
from memory, the pages named at the end. Where the forge has nothing
for it, the answer says so.
([Look up a command, or ask how to do something](docs/use/look-up-a-command.md))

**Ask for the wider explanation: `--deep`.** With `--deep` before the
question the answer takes a second part: how the thing works in
general, the principles of language models and agents behind what the
forge does, taken from the article
[Behind the Forge](docs/articles/behind-the-forge.md), a figure with
the reservation and the reference the article gives it. It takes
longer, so it is a switch and not the default. It is the way to check
what you heard about the forge in a talk.

## 4. What you get

- A versioned document chain growing from a **brief** (your idea put
  together, yours by your approval) through the **intent** (the briefs
  chiselled into what you hold) to the layers your project needs, an
  assignment to hand over and a solution design among them
  ([the document chain](docs/about/the-document-chain.md)).
- An elicitation interview that forges the intent
  ([elicitation](docs/about/elicitation.md)).
- Blind adversarial reviewers: critics of the documents, challengers
  of the thinking, checks of the conventions, every verdict recorded
  ([the isolated reviewers](docs/about/isolated-reviewers.md)).
- Audience-specific renders generated from **recipes** (a recipe is
  the inputs, the audience, the instructions and the output template
  in one versioned file), including an actual PowerPoint file through
  your own template
  ([renders and recipes](docs/about/renders-and-recipes.md)).
- External sources registered immutably and used only as the principal
  directs ([sources and research](docs/about/sources-and-research.md)).
- Research from a plan the principal confirms first, quick or deep, on
  a second model family where he names one
  ([how a research is made](docs/about/the-research.md)).
- Work products (a model, an analysis, a mail that needs work of its
  own), each made from a specification that says the way and the why
  ([the work product](docs/about/the-work-product.md)).
- A memory that outlives the chat: the history of every item one
  command away, an unfinished matter waiting in a thread, every
  verdict in the decisions
  ([versioning and history](docs/about/versioning-and-history.md)).
- Everything in files and git: nothing depends on a chat's memory
  ([persistence in git](docs/about/persistence-in-git.md)).

## 5. What is new in 7.0

**The forge's own project is a repository of its own.** The project in
which the forge is designed stands beside the engine, so you clone the
engine alone and nothing you run reads that project. Only whoever
develops the engine brings it in.
([Projects and the engine](docs/about/projects-and-the-engine.md))

**The scripts are under test.** The engine's scripts are tested with
pytest on a synthetic fixture, and the tests run in CI on Linux and
Windows at every push. A change that breaks a script is caught before
it reaches you, and no content of a real project enters the public
engine. ([The tests](docs/about/the-tests.md))

**User stories are a layer of the chain.** Between a BRD and a
solution design a project may carry user stories: behaviour seen from
the outside, which the stakeholders approve as a whole, the delivery
builds from and the testers test from. The layer was built by a user
of the forge in a clone of their own and taken in from a pull request.
([The user stories](docs/about/the-user-stories.md))

**The requirement verb is a rule of kind.** An item of an assignment
or a BRD is an obligation in the indicative, never a conditional, a
permission or a wish. You write it with your own language's verb of
obligation, and only an English artefact says shall.
([Requirement style and Story style](docs/reference/requirement-style.md))

**What waits on GitHub is read into the map.** The map of a project
tells you that a pull request or a discussion waits on your
repository, so a visitor's word is seen on the morning it arrives.
([What the forge reads on GitHub, and what it posts](docs/about/what-the-forge-reads-on-github.md))

**A security policy and a code of conduct.** Two fixed files at the
root say how a security problem is reported, privately and never in a
public issue, and what conduct is expected of those who take part.
([The security policy and the code of conduct](docs/about/the-security-policy-and-the-code-of-conduct.md))

**`/test`.** One command runs the engine's tests from the engine root.
You run it after a change to a script and see what the change broke; a
user of the engine installs nothing for it.
([Run the tests](docs/use/run-the-tests.md))

**Since 7.0**

- The SAD is an artefact of the chain: with `/forge sad` you work what
  one solution is built from and what that does to the architecture as
  it stands ([The SAD](docs/about/the-sad.md)).
- The challenger persona `architecture-board` challenges a SAD as the
  approving board would, and approves nothing
  ([Challenger personas](docs/reference/challenger-personas.md)).
- The check `sad` verifies the mechanics of a SAD
  ([Checks](docs/reference/checks.md)).
- `/new-reviewer` adds a lens of the critic, a persona of the
  challenger or a check, so you can make the reviewer you need without
  knowing by heart what one is made of
  ([Add a reviewer](docs/extend/add-a-reviewer.md)).
- `/github` takes up what a visitor wrote on GitHub: it reads an
  issue, a discussion or a pull request and, each on your word,
  registers it as a source, opens a thread from it and posts a reply
  ([Take up what a visitor wrote on GitHub](docs/use/take-up-what-a-visitor-wrote.md)).
- The check `boundary` reads an intent with its solution design and
  tells you what belongs in the other document
  ([Checks](docs/reference/checks.md)).

The full account, release by release, is in
[RELEASE-NOTES.md](RELEASE-NOTES.md).

## 6. Quickstart

**Where to run it.** Run the forge in a virtual machine or a
container that carries your own rules for the network and the data,
one instance for private matters and another for work. Running it
from the desktop application outside such a machine is not
recommended. Why, and what else to set:
[the security policy](SECURITY.md).

First, once per machine:

```
# git, Python and Claude Code must be installed first:
# what and how is docs/start/install.md
git clone <this repository>     # you are looking at it
cd forge-of-thought
claude                          # always from the engine root
/setup                          # first run only; what it asks is docs/start/setup.md
```

The forge is developed on Windows; its tests run in CI on Linux and
Windows at every push, and the conversions and the hooks are written
to run unchanged on Linux and macOS.

**Starting a new project**

```
/new-project my-idea
/forge intent
# in your own terminal, at the engine root: Claude writes nothing
# into git itself, the init and a remote are your one-off act
git -C projects/my-idea init -b main
/save                           # a save that commits nothing names its cause
                                # (no repository, or no git identity for the host);
                                # docs/start/first-result.md says what to do
```

**Bringing an existing project**

```
/import-project <project url>   # clones into projects/
/forge <project-slug>           # the slug is the repository's name; select the
                                # project before any work: the forge cannot guess it
```

Each project lives inside `projects/<slug>/` as a git repository of
its own, which the engine does not track: that is why you name it
first. `projects/forge` is the forge's own project, the exemplar every
render and page of the documentation derives from, a public repository
of its own at github.com/pche-broken-artist/forge, cloned beside the
engine by whoever develops it; a user never needs it. The first
sitting, from nothing to a saved intent, is
[docs/start/first-result.md](docs/start/first-result.md).

## 7. The document chain in one picture

![The document chain](docs/articles/forge-chain.png)

- **Brief.** The principal's idea put together, found with Claude or
  handed over, approved when done.
  [The brief](docs/about/the-brief.md)
- **Intent.** The briefs chiselled into what the principal holds.
  [The intent](docs/about/the-intent.md)
- **Assignment.** The intent's in-scope substance carried to the
  recipients in a joint pass.
  [The assignment](docs/about/the-assignment.md)
- **BRD.** The business requirements: the assignment or the intent
  broken into rules, behaviour and qualities the stakeholders can
  review and the delivery can estimate.
  [The BRD](docs/about/the-brd.md)
- **User stories.** The requirements broken into stories of behaviour
  that the stakeholders approve as a whole, the delivery builds from
  and the testers test from.
  [The user stories](docs/about/the-user-stories.md)
- **Solution design.** How the things wanted are realised, part by
  part, with the choices they rest on.
  [The solution design](docs/about/the-solution-design.md)
- **SAD.** What one solution is built from, its building blocks and
  interfaces classified by their role in the change, and what that
  does to the architecture as it stands.
  [The SAD](docs/about/the-sad.md)

Below the intent a project takes the layers it needs, none a condition
of another, and many projects end at the intent.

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

- **The user**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#01-brief-elicitation) how a brief is born, then begin at [What Forge of Thought is](docs/start/what-it-is.md).
- **The extender**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#08-new-artefact) a new artefact, then begin at [What the forge is made of](docs/extend/what-it-is-made-of.md).
- **The evaluator**: [watch](https://pche-broken-artist.github.io/forge-of-thought/videos/#06-challenger) a challenger, then begin at [What the forge is and is not](docs/about/what-it-is-and-is-not.md).

The documentation was generated on 2026-12-12 for Forge of Thought at
version 7.41; its index says so too.

- [Start](docs/README.md#start): what the forge is, what it needs on
  your machine, the first run and the first result.
- [Use](docs/README.md#use): how each thing is done, one page per
  task, from starting a project to saving, releasing and upgrading.
- [About](docs/README.md#about): why the forge is the way it is, one
  page per concept, from the chain and its artefacts to the reviewers,
  git and the tests.
- [Extend](docs/README.md#extend): what the forge is made of and how
  an artefact, a reviewer, a recipe genre, a command, a script or an
  engine is added.
- [Reference](docs/README.md#reference): the exact tables and shapes:
  commands, artefacts, reviewers, IDs, versioning, the ledger, the
  scripts, the templates and a glossary.
- [Articles](docs/README.md#articles): why the forge works the way it
  does, from how a language model and an agent work to what the forge
  adds.

Each video is a screenplay rendered from the session records of the
principal's rollout project and made into a player file by
`scripts/md2video.py`. The files live in `docs/videos/`, served as the
course page, and how one is made is the page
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

This file is a render of `projects/forge`: never edited by hand,
regenerated by `/render readme` whenever the process changes, and by
every `/release` of the engine. Fixes go into the recipe or the
inputs. The documentation in `docs/` is generated the same way, from
the engine, and its index says when and for which version. The YAML
front-matter at the top is the render's provenance and is kept by
design. Changes of the system are recorded in `projects/forge/`.

_Last updated: 2026-12-29_
