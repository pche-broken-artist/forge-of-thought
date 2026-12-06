---
project: <slug>
purpose: sad-impact
audience: the architects who judge the impact of the change and the architect or the board who approves the SAD
version: 0.1
---

# Recipe — sad-impact

<!-- Shape: templates/recipe-sad-impact.md -->

<!-- Sad-impact-genre recipe, iterated via /recipe sad-impact. The
rules: CLAUDE.md, Document chain, Renders; the SAD's own:
.claude/skills/forge/states/sad.md. -->

## Inputs
- 50-sad.md

## Instructions
- Every building block and every interface of the input appears,
  with its category and its effect; none is added, none is left out.
- An interface stands with its own category, whatever the
  categories of the elements at its ends.
- An element without a category, and an interface whose provider or
  user is not among the elements, is shown and marked
  `<mark the recipe names>`, never left out.
- <The grouping: by category, by domain, or both, in which order;
  used elements listed or counted.>
- <What an element shows, from its fields.>
- <The head: the baseline and the target carried, or left out.>
- Nothing of an element is reworded beyond what the shape needs; no
  front-matter of the input, no history, no template comment.

## Template

# <Project> — impact of the change

<Baseline and target, as the SAD says them, where the recipe keeps
the head.>

## <Group>

- <ID> <name> — <domain> — <category>: <effect>

## <Group>

- <ID> <name> — <provider> → <users> — <category>: <effect>
