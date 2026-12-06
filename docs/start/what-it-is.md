---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: c341f971362ab585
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
saw the conversation. This page says what it is in a few plain
paragraphs. It is for anyone meeting it for the first time, whether you
want to use it or to judge it, before you install anything.

## What it is

Forge of Thought is a place for forging thoughts. Any idea can travel
through it: a process redesign, a platform initiative, an
organisational topic, anything. The idea travels a chain of versioned
documents, from the idea put together onward, under isolated
adversarial review.

The person who uses it is the principal. The principal is whoever's
thinking is being forged. The principal supplies the ideas, the answers
and the decisions, and has the final word on all content. Anyone can be
the principal.

The forge runs in Claude Code, Anthropic's agent for the command line.
The slash commands, the skills, the agents and the hooks of Claude Code
are the forge's mechanisms. Claude is the agent the forge runs in. It
acts as the principal's cognitive extension. It owns structure, order
and process discipline. Every decision about content stays the
principal's.

The reviewers are isolated AI reviewers. They are deliberately blind to
the working conversation, and they put pressure on the work from
different angles.

## How it works

One person works a thought through the forge like this:

1. The principal starts from a rough brief: the idea put together.
   Every term of this kind is in the [Glossary](../reference/glossary.md).
2. An interview of questions works the brief into an intent.
3. The project takes the further layers it needs below the intent.
   Many projects end at the intent, because the chain ends where the
   project needs it to.
4. Blind reviewers attack the thinking.
5. Outputs for every audience are generated from the documents.

```mermaid
flowchart LR
    B["rough brief"] --> I["intent, by interview"] --> L["the layers the project needs"]
    R(["blind reviewers"]) -.-> I
    R -.-> L
    I --> O(["outputs for every audience"])
    L --> O
```

Technically, Forge of Thought is a git repository of slash commands,
isolated agents, templates, scripts and conventions, bound to no domain.

To see the forge at work before reading on, open the course page of the
teaching videos: https://pche-broken-artist.github.io/forge-of-thought/videos/.
Each video is a real session of the forge, cut to a few minutes. It is
made from screenplay renders and played on a page in the browser.

## Why

The name says thought, because thoughts are the raw material. Nothing
is presumed about what kind of thought they are. The forged documents
are the product.

A run ends where the principal is satisfied. The outcome is a document
the principal stands behind, and nothing further. The same machinery
that forges a platform initiative would forge a campaign for a
role-playing game. This holds because the mechanics of the chain are
bound to no domain.

The reason the forge runs in Claude Code is not recorded.

## See also

- [Install what the forge needs](install.md): what must be on the
  machine and how it gets there.
- [What the forge is and is not](../about/what-it-is-and-is-not.md):
  the longer explanation of what the forge is, is not, and why.
- [The screenplay and its player](../about/the-screenplay-and-its-player.md):
  what the teaching videos are made of and where they are played.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
