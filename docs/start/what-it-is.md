---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: dce947701105c74b
inputs:
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Roles
  - projects/forge/10-intent.md#Essence
  - projects/forge/10-intent.md#POS.0780
  - projects/forge/10-intent.md#POS.0600
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
  - projects/forge/recipes/readme.md#Instructions
  - .claude/reference/repository-layout.md
---

# What Forge of Thought is

Forge of Thought is a workshop where a thought is tempered and shaped
into a chain of versioned documents, under review by agents that
never saw the conversation. This page says what it is in plain words,
for someone who meets it for the first time and has installed
nothing yet: a person who wants to use it, or one who wants to judge
it.

## What it is

Forge of Thought is a place for forging thoughts. Any idea can enter
it: a process redesign, a platform initiative, an organisational
topic, anything. The idea travels a chain of versioned documents
(files that keep their versions and a record of what changed), from
the idea put together onward. Isolated reviewers attack it along the
way.

It runs in Claude Code, Anthropic's agent for the command line.
Claude is an AI, and here it works as that agent. The slash commands,
the skills, the agents and the hooks of Claude Code are the forge's
mechanisms: the forge is what they are told.

Two roles share the work:

- **The principal**: the person whose thinking is forged. The
  principal supplies the ideas, the answers and the decisions, and
  has the final word on all content. Anyone can be the principal.
- **Claude**: the principal's cognitive extension. It keeps the
  structure, the order and the discipline of the process, and the
  documents tidy. It proposes and never decides.

## How it works

One person works through it like this:

1. The principal starts from a rough brief: the idea put together.
2. Claude works the brief into an intent (the central document of
   what is wanted) by an interview, drawing out by questions what the
   principal has not yet put into words.
3. Below the intent the project takes the layers it needs, such as
   an assignment to hand over. Many projects end at the intent.
4. Reviewers that run blind to the working conversation attack the
   thinking from different angles.
5. Outputs for every audience are generated from the documents.

A run ends where the principal is satisfied. The outcome is a
document he stands behind, nothing further.

Technically, Forge of Thought is a git repository of slash commands,
isolated agents, templates, scripts and the conventions that bind
them, for Claude Code. It is bound to no domain: the same machinery
that forges a platform assignment would forge a D&D campaign.

The [course page of the teaching videos](https://pche-broken-artist.github.io/forge-of-thought/videos/)
is the place to see the forge at work before reading on. Each video
is a real session of the forge cut to a few minutes, made from a
screenplay render and played on a page in the browser.

## Why

- **Reviewers that never saw the conversation.** They are there to
  put adversarial pressure on the thinking from different angles.
- **The name.** Thoughts are the raw material, of whatever kind, and
  nothing is presumed about them. The forged documents are the
  product. The name says thought, not assignment, because the chain
  is meant to grow layer by layer beyond the assignment.

## See also

- [Install what the forge needs](install.md): what must be on the
  machine and how it gets there.
- [What the forge is and is not](../about/what-it-is-and-is-not.md):
  the longer explanation of what the forge is, is not, and why.
- [The screenplay and its player](../about/the-screenplay-and-its-player.md):
  what the teaching videos are made of and where they are played.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
