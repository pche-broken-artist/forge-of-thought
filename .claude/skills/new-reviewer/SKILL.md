---
description: Add a new reviewer to the forge — a lens of the critic, a persona of the challenger or a check, with its decision in the forge intent and its agent file from the skeleton
argument-hint: "<critic|challenger|check> <name>"
---

The definition of how a new reviewer is found, in the seven blocks of
POS.1310 of the forge intent; what it is to achieve and why is
POS.2080. Shared mechanism is cited and never repeated here: the form
of the conversation and one write per round (CLAUDE.md, Working
methods and prime directive 9), the kinds of reviewer, their
contracts and who decides a new one (CLAUDE.md, Isolated reviewers).

**Target.** One reviewer `$1` of the kind `$0`, the kind being
`critic` (a lens), `challenger` (a persona) or `check` (a check):
the agent file `.claude/agents/$0-$1.md`, from the skeleton
`templates/$0-definition.md`, its front-matter and its Lens section
and nothing else; and the decision that stands behind it in the
forge's own project, `projects/forge`, in the intent.

**Inputs.** CLAUDE.md, Isolated reviewers; the contract of the kind,
`.claude/skills/$0-contract/SKILL.md`, and its command (`/critique`,
`/challenge` or `/check`); the skeleton; every reviewer's file on
disk, of all three kinds (`.claude/agents/critic-*.md`,
`challenger-*.md`, `check-*.md`), for what each goes after and what
it leaves to another by name; the definition and the template of
what the reviewer is to read, where it serves one artefact; the
forge intent with its threads, the position that holds the members
of the kind above all; what a save and a release run and offer
(`.claude/skills/save/SKILL.md`, `.claude/skills/release/SKILL.md`);
research and sources as the principal directs.

**Aim.** The forge has a reviewer its command can run: wanted and
reasoned in the forge intent, told apart from every other of its
kind by what it finds, its file the skeleton filled with nothing of
the contract said again, its neighbours brought to agree with it.
It is complete when every area of the Map has been found or
knowingly left. Whether the Lens holds is told by its first run on
real work, which is its command's and not this command's.

**Partner.** A reviewer is born by the principal's decision and only
where what it finds genuinely differs (CLAUDE.md, Isolated
reviewers): Claude reads the reviewers on disk first and raises an
overlap with any of them as a question. He proposes and decides
nothing; the file is born on the principal's word (CLAUDE.md,
Working methods, Step by step), and how the Lens is composed is the
principal's choice (CLAUDE.md, Working methods, Handing over). He
copies no Lens: a new one is written from what was found, the files
on disk being models of the shape and never of the content.

**Map.** What is found, whatever the order; an area may stay empty
when it was considered and found not to apply.
- why it is wanted: what went unseen without it and on which work;
- what it reads and what it takes as given: one artefact, the
  chain, a project or the engine, and how a target narrows it;
- what it finds that no reviewer finds, of its kind or of another;
- what it leaves alone: what is a fact and no finding, and what it
  hands to the layer above or to the principal;
- the rules it rests on: where each is owned, cited there and never
  said again in the Lens;
- its neighbours, across the three kinds: what a reviewer on disk
  leaves to it or keeps from it, and which Lens sections name
  another's concern and must name this one;
- its Lens, part by part as the skeleton of the kind names them,
  and what of its contract it makes stricter: a method of its own,
  what a finding of its must carry, a section of its report;
- its name, its description, the one line the roster shows with
  when it fits, and its tools, those of the skeleton, another only
  with its reason;
- where it is offered: a save, a release, the definition of the
  artefact it serves, or the principal's word alone;
- where its decision stands: the position of the forge intent that
  holds the members of its kind, or that of the artefact it serves,
  and where the solution design names it.

**Instruments.** `/forge intent forge`: the decision is written
through the intent's own definition, before the file is born
(CLAUDE.md, Working methods, Intent-first). `/forge solution-design
forge`: where the design names the reviewer, in the item of its
kind or of the artefact it serves. `/research <topic>`: proposed
where the reviewer stands for a practice outside the forge, a role
or a discipline, run on the principal's word. `/check engine`:
offered once the file stands, never run on Claude's own judgement.
`/check single-source-of-truth`: the check that reads a reviewer's
file for what its contract owns; long by design, named here and
left to the principal's word.

**Course.** Stop at a kind other than the three and name them: a
new kind of reviewer is not this command's. Stop where
`.claude/agents/$0-$1.md` exists: a reviewer that exists is changed
in its own file, not added. The ways in: a few sentences of what
the principal wants, and the reviewer is handed over; none, and the
Map is walked by interview. The order of what is born: the decision
in the intent; the agent file, the skeleton's comments deleted;
then, each on the principal's word, what the Map found around it,
the Lens of a neighbour, the composition of a save or a release,
the Instruments of a definition. End by naming what was born and
what stays open, offer `/check engine`, and propose the first run
through the command of the kind. The rosters need nothing: the
command of the kind, `/man` and the README read the agent files
from disk.
