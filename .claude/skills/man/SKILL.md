---
description: The forge's manual, read from its own definitions — bare = the commands and the working methods, with a command = its purpose, arguments and roster, with a method = its paragraph and skill, with a need in free words = the way the forge has for it, with --deep before it also how the thing works in general
argument-hint: "[command | method | [--deep] question]"
---

The manual of the forge (POS.1190): a reader, never a text of its
own. Everything it prints is read at the moment of the call from the
files that own it — CLAUDE.md, the table of commands, the skills, the
agents, the state and
genre files — and shortened to the line; nothing is stated here that
lives there. Read-only; it runs no command it describes. Alias:
`/manual` (`.claude/skills/manual/SKILL.md`). The word `help` is
Claude Code's own command, hence the Unix name.

**Bare `/man` — the overview.**
1. Read the table of commands, `.claude/reference/commands.md`, and
   print it as a list: the command with its arguments, then its
   purpose cut to one line. `/man` and `/manual` included.
2. Read the Working methods section of CLAUDE.md and print each
   method's name with the first sentence of its paragraph.
3. Close with one line: `/man <command>` for a command's page,
   `/man <method>` for a method's, `/man <question>` for a need said
   in one's own words, and `--deep` before the question for how the
   thing works in general as well.

**`/man <command>` — the page of one command.**
1. Resolve `$0` to `.claude/skills/<command>/SKILL.md`; if none
   exists, say so and list the commands (step 1 of the overview).
2. Print the command's purpose (its `description`), its arguments
   (its `argument-hint`, else the row of the table of commands) and
   that row's purpose in full.
3. Print the roster the command dispatches over, where its skill
   names one: the same scan the bare command makes, read from that
   skill, each entry with the `description` of its own file and,
   where the file carries one, its `## Lens` section — for a genre
   its Elicitation checklist — in full, so that the user knows what
   a check, a lens, a persona or a genre looks for before running
   it. `/man` adds what each entry looks for and runs nothing.
4. Close with one line naming the skill file, for the reader who
   wants the whole procedure.

**`/man <method>` — the page of one working method.** Resolve `$0`
against the bold names of the Working methods section of CLAUDE.md
(case-insensitive, hyphens and spaces alike); print the paragraph in
full and, where it names a skill that holds the method's shape, that
skill's path. Unknown, and not a question: say so and list the methods
(step 2 of the overview).

**`/man [--deep] <question>` — the way the forge has for a need said
in free words.** Anything that resolves to no command and no method
is a question (POS.1190). `--deep` before the question asks for the
second part of step 5; before a command or a method it changes
nothing, and the page says so in one line.
1. Read the documentation's index, `docs/README.md`: every page
   carries the one question it answers. Choose the pages whose
   question meets the need; the Articles section of the index is no
   page, and nothing is chosen from it. Where the need can be read
   two ways that lead to different pages, ask once, in one sentence,
   and wait.
2. Read the pages chosen; where a page names a skill or a definition
   and the detail matters, read it too. Nothing is answered from
   memory: every mechanism the answer names was read in this run.
3. Answer in plain sentences, in the conversation language: the way
   the forge has first, with what one types; then what matters to
   know on that way; where several ways fit, one recommended with
   its reason, once. Where the way leaves the forge — a repository
   to initialise, a program to install — say so plainly, since the
   forge does not do it. The pages read are named by path once, at
   the end.
4. Without `--deep`, close with one line: `/man --deep <question>`
   adds how the thing works in general, from the article Behind the
   Forge.
5. With `--deep`, add the second part under a line of its own, how
   the thing works in general, read from
   `docs/articles/behind-the-forge.md` and from nowhere else. The
   article is long: read its headings first, then the part or parts
   that answer, never the whole. Every figure and every claim taken
   from it keeps the reservation the article gives it, its mark of
   evidence, the model and the date where the article names them,
   and the number of its reference with the line of the article's
   References that number points to. Where no part of the article is
   about the subject of the question, the second part is one line
   saying so: a part that only stands near the subject is not taken,
   and nothing is applied to the question that the article does not
   apply itself. Nothing is added from memory, and nothing the
   article does not say is said in its name. The article is named by path with the pages, and
   the part read by its heading.
6. Where the forge has nothing, say so; name the open thread of the
   forge's own project if one carries the need
   (`projects/forge/threads/`), and mark what Claude would do without
   a mechanism as his own (POS.1370).
7. Run nothing, write nothing, decide nothing: the answer shows a
   way.

Language: the conversation language (CLAUDE.md, prime directive 6 —
translate on write), the whole page, descriptions and Lens sections
included; only the notation stays English — command names, file
paths, IDs, front-matter keys and the bold names of the methods,
each followed by its translation once.
