---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 4067ac7f334d8106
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
into a chain of versioned documents, under review by agents that never
saw the conversation. This page is for anyone meeting the forge for the
first time, as a future user or as an evaluator, and says in plain
words what it is before anything is installed.

## What it is

The forge runs in Claude Code, Anthropic's agent for the command line.
The slash commands, the skills, the agents and the hooks of Claude Code
are the forge's mechanisms. The forge is what they are told.

Two roles work in it:

- The principal: the person whose thinking is being forged. The
  principal supplies ideas, answers and decisions, and has the final
  word on all content.
- Claude: the agent the forge runs in, acting as the principal's
  cognitive extension. Claude owns structure, order and process
  discipline. Every decision about content stays the principal's:
  Claude proposes and never decides.

Anyone can be the principal. The subject matter is not constrained:
process redesign, platform initiatives, organisational topics,
anything. The people who receive the result may be teams, colleagues
or the principal's own future self.

Technically, the forge is a git repository of slash commands, isolated
agents, templates, scripts and the conventions that bind them, bound to
no domain. Nothing is implemented in it: it specifies.

## How it works

One person works through it like this:

1. The principal starts from a rough brief, that is the idea put
   together.
2. Claude works the brief into an intent by an elicitation interview:
   questions that draw out what the principal has not yet put into
   words.
3. Below the intent the project takes the layers it needs, such as an
   assignment to hand over or a solution design. The chain ends where
   the project needs it to, and many projects end at the intent.
4. Isolated AI reviewers, blind to the working conversation, attack
   the thinking and the documents from different angles.
5. Outputs for every audience are generated from the documents rather
   than written by hand.

```mermaid
flowchart LR
  B[Rough brief] -->|interview| I[Intent]
  I --> L[Layers the project needs]
  R[Blind reviewers] -.->|attack| I
  R -.->|attack| L
  I --> O[Outputs for every audience]
  L --> O
```

A run of the forge ends where its owner is satisfied. The outcome is a
document the principal stands behind, and nothing further.

The forge at work is easiest to see before reading on: the
[course page of the teaching videos](https://pche-broken-artist.github.io/forge-of-thought/videos/)
plays them in the browser. Each video is a real session of the forge
(one sitting of work with Claude) cut to a few minutes, made from
screenplay renders.

## Why

- The name says thought because thoughts are the raw material, of
  whatever kind, and the forged documents are the product. It was
  chosen with the whole chain in mind, from a raw idea down to a
  specification ready for realisation.
- The reviewers are kept blind to the working conversation so that
  they put adversarial pressure on the thinking from different
  angles.
- The mechanics of the chain are bound to no domain: the same
  machinery that forges a platform assignment would forge the story of
  a role-playing campaign and the materials made from it.

## See also

- [Install what the forge needs](install.md): what must be on the
  machine and how it gets there.
- [What the forge is and is not](../about/what-it-is-and-is-not.md):
  the longer explanation of what the forge is, is not, and why.
- [The screenplay and its player](../about/the-screenplay-and-its-player.md):
  what the teaching videos are made of and where they are played.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
