---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 8dfa67f33c3907fd
inputs:
  - .claude/skills/new-reviewer/SKILL.md
  - projects/forge/10-intent.md#POS.1980
---

# Add a reviewer

This page is for the extender who adds a critic lens, a challenger
persona or a check to the forge with `/new-reviewer`. The command
leads to everything a new reviewer needs and decides nothing: the
principal (whoever's thinking is being forged, and the one who decides
here) decides, and Claude proposes.

## Before you start

- Read [Make a change to the forge](how-a-change-is-made.md). It
  describes how a change is proved, recorded and released, and an added
  reviewer goes that way like any other change of the forge.
- Clone the forge's own project beside the engine, as whoever develops
  the forge does. The decision for a new reviewer is written into the
  forge intent, which lives in that project.
- Know the three kinds of reviewer and what they share:
  [The isolated reviewers](../about/isolated-reviewers.md).

## The files

The command works with the following files.

- `.claude/agents/<kind>-<name>.md`: the agent file of the reviewer. It
  is made from the template `templates/<kind>-definition.md` and holds
  its front-matter and its Lens section, nothing else. The templates
  are listed on [Templates](../reference/templates.md).
- The decision in the forge intent: it is written before the agent file
  is born.
- What was found around the reviewer: the Lens of a neighbouring
  reviewer, the composition of a save or a release, the instruments of
  the definition of the artefact it serves. Each is changed only on
  your word.

What a Lens file holds is on the page of its kind:

- [Add a critic lens](add-a-critic-lens.md)
- [Add a challenger persona](add-a-challenger-persona.md)
- [Add a check](add-a-check.md)

## Steps

The command is typed as `/new-reviewer <critic | challenger | check> <name>`.

1. Claude reads every reviewer on disk, of all three kinds. A reviewer
   is added only where what it finds differs from what the others
   find, so Claude raises any overlap as a question to you. You should
   now see the overlaps named, or none.
2. The reviewer is found in one of two ways. With a few sentences of
   what you want, Claude takes it as handed over and works the
   reviewer out alone. Without them, Claude finds it with you by
   interview. The interview goes through these matters:
   - why the reviewer is wanted;
   - what it reads and what it takes as given;
   - what it finds that no other reviewer finds;
   - what it leaves alone;
   - the rules it rests on;
   - its neighbours across the three kinds;
   - its Lens, part by part;
   - its name, description, roster line and tools;
   - where it is offered (a save, a release, the definition of the
     artefact it serves, or your word alone);
   - where its decision stands.

   You should now see a proposal for the reviewer, with what Claude
   assumed and chose.
3. The decision is written into the forge intent, before the file is
   born. You should now see the decision in the intent.
4. The agent file is written from the template, with the template's
   comments deleted. No existing Lens is copied: the Lens is written
   from what was found. You should now see the file
   `.claude/agents/<kind>-<name>.md`.
5. Each of the things found around the reviewer is offered one at a
   time, and is changed only on your word. You should now see what
   was born and what stays open named.

The command stops in two cases:

- The kind is none of the three. A new kind of reviewer is not this
  command's work, and Claude names the three kinds.
- The file `.claude/agents/<kind>-<name>.md` already exists. A reviewer
  that exists is changed in its own file.

The rosters need no change. `/critique`, `/challenge`, `/check`, `/man`
and the README read the agent files.

## Prove it

```
/check engine
```

Claude offers this once the file stands and runs it on your word.

```
/check single-source-of-truth
```

This check reads the reviewer's file for what its contract owns. It
is long, and it runs only on your word.

Then run the reviewer for the first time on real work through the
command of its kind (`/critique`, `/challenge` or `/check`). That run
tells whether the Lens holds.

## Record and release

The addition is recorded and released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You want a new check named `<name>`.

```
/new-reviewer check <name>
```

Claude reads every reviewer on disk and asks whether the new check
overlaps one of them. You answer and, in a few sentences, say what the
check is to find. Claude proposes the reviewer, you accept, and it
writes the decision into the forge intent. It then writes
`.claude/agents/check-<name>.md` from `templates/check-definition.md`,
with the template's comments deleted. It names what was born and what
stays open, offers `/check engine` and proposes the first run through
`/check`.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a critic lens](add-a-critic-lens.md): what a lens file holds.
- [Add a challenger persona](add-a-challenger-persona.md): what a persona file holds.
- [Add a check](add-a-check.md): what a check file holds.
- [The isolated reviewers](../about/isolated-reviewers.md): the three kinds of reviewer and what they share.
- [Templates](../reference/templates.md): the templates a reviewer's file starts from.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
