---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 32c17789dd1048a0
inputs:
  - templates/check-definition.md
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - CLAUDE.md#Isolated reviewers
  - .claude/agents/check-engine.md
---

# Add a check

This page is for the extender who wants a new check: an isolated
reviewer that verifies one concern of mechanical conformance with the
forge's conventions. A check is one agent file, and this page gives
what that file holds. The extender is the person who changes the
forge itself; the principal is the person whose thinking the forge
works on.

## Before you start

A check is added with `/new-reviewer check <name>`. The command, and
everything else that stands around the agent file, is described in
[Add a reviewer](add-a-reviewer.md); this page does not repeat it. The
addition is proved, recorded and released as any other change of the
forge, as [Make a change to the forge](how-a-change-is-made.md)
describes.

Add a check only where what it finds genuinely differs from what the
existing ones find, and only on the principal's decision. The checks
that exist are listed in [Checks](../reference/checks.md). The shared
behaviour of every check is described in
[The check](../about/the-check.md). Terms of the forge are one line
each in [Glossary](../reference/glossary.md).

## The files

A check is one file:

- `.claude/agents/check-<name>.md`, made from the skeleton
  `templates/check-definition.md`.

The file has two parts, and nothing else.

Front-matter, with these fields:

- `name`: `check-<name>`.
- `description`: what the check verifies and when it fits. The roster
  that bare `/check` prints is made from these descriptions.
- `tools`: read-only, `Read, Glob, Grep`.
- `model`: `inherit`, so that the check runs on the model of the
  session.
- `skills`: a list with the one entry `check-contract`. A name that
  does not match a skill on disk is skipped silently by Claude Code.

A description that holds a colon followed by a space goes in single
quotes, with an apostrophe inside it doubled. Otherwise the agent does
not register.

A `Lens` section, in three parts:

1. What the check reads: a project, every project or the engine, how
   the target narrows it, and what a library reduces it to.
2. What the check verifies: the rules, each cited with its owner (a
   section of `CLAUDE.md`, a template or a position) and never
   restated. Where a state is a fact and not a finding, the section
   says so.
3. Cost: the scope the check reads, as named files or as the whole,
   stated honestly.

The skeleton's comment is deleted in the finished file.

## Steps

1. Choose one concern. A check owns one concern and none another's:
   composition of checks belongs to the command that calls them, and
   checks never call each other.
2. Run `/new-reviewer check <name>`, or copy the skeleton to
   `.claude/agents/check-<name>.md` and replace `<name>`.
3. Write the description: what the check verifies, then when it fits.
4. Keep the front-matter fields as the skeleton has them. The check
   writes nothing, so it carries no tool that writes.
5. Write the three parts of the `Lens` section. Name the owner of
   every rule and cite it. A check verifies conformance only: it does
   not judge the substance of the thinking (that is a challenger's
   work) and not the quality of a document (that is a critic's work).
6. Leave out of the file whatever the contract already says: the
   report shape, the ranking of findings, the read-only conduct. The
   file is the Lens only.

A check does not file its own report. It returns the report in its
final message, and the `/check` procedure files it and gives each new
finding its ID.

Whether a save or a release runs the new check is not decided in the
check's file. It is said by the definition of the command that calls
it, so change that definition if the check is to run there.

## Prove it

Run the engine check, which verifies among other things that every
skill an agent names in its front-matter exists:

```
/check engine
```

Then run the new check on a target it takes. Which targets it takes,
and what a slug means to it, is said by its Lens section:

```
/check <name> <project-slug>
```

`/check` first remakes the target's ledger (the state file the forge
makes at read time from the documents), then invokes the check as a
subagent (an isolated agent that sees nothing of the conversation)
with the target path and nothing else. You should now see a report
that either says "conforms" or lists findings, each with `file:line`,
the rule and its owner, and one proposed fix.

Bare `/check` should now list the new check, with its description.

## Record and release

The new agent file is a change of the engine. Record it and release it
as any change of the forge; the steps are in
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

A check for a concern called `<name>`, as the file would stand:

```
---
name: check-<name>
description: 'Check "<name>" - verifies that <one concern>. Verifies conformance with the conventions. Not a critic of the documents, not a challenger of the thinking.'
tools: Read, Glob, Grep
model: inherit
skills:
  - check-contract
---

## Lens

<What the check reads: the target, how it narrows, what a library
reduces it to.>

What you verify:

1. <A rule, with its owner cited.>

Cost: <the scope read.>
```

The description is in single quotes because it holds a colon followed
by a space. Typed, the proof is `/check <name> <project-slug>`.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Add a reviewer](add-a-reviewer.md): the command that adds it and
  everything that stands around the file.
- [The check](../about/the-check.md): what the contract owns.
- [Checks](../reference/checks.md): the checks that exist.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
