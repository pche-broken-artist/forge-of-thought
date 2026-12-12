---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 2b37ff89230c673a
inputs:
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
  - .claude/reference/commands.md
---

# Look up a command, or ask how to do something

`/man` is the forge's manual: it prints what a command or a working
method is, and it answers a need you say in your own words. It is for
you, the principal (the person whose thinking is forged), whenever you
do not remember a command or do not know which one fits. The manual
runs nothing, writes nothing and decides nothing. It reads, at the
moment of the call, the files that own the information, so what it
prints is never older than those files.

## When to use it

- You want the list of commands and of working methods.
- You want to know what one command does, what arguments it takes and
  what it looks for before you run it.
- You want the paragraph of a working method, such as the walkthrough.
- You know what you need but not which command does it, and you say it
  in a sentence.

## The command

```
/man [command | method | [--deep] question]
```

`/manual` is an alias and does the same. The word `help` is Claude
Code's own command, so the forge's manual has the Unix name.

Typed as it stands, for the overview:

```
/man
```

## What happens

The argument decides which of four things you get. Each prints in the
conversation language; only the notation stays English (command names,
file paths, front-matter keys).

1. **Bare `/man`.** Claude lists the commands, each with its arguments
   and its purpose cut to one line, and the working methods, each with
   the first sentence of its paragraph. It closes with one line that
   names the three uses and `--deep`.

   You should now see the list of commands, the list of methods and the
   closing line.

2. **`/man <command>`.** Claude prints the command's purpose, its
   arguments and the purpose in full as the table of commands gives
   it. Where the command dispatches over a roster (the checks, the
   critic's lenses, the challenger's personas, the genres of a recipe),
   it prints the roster with what each entry looks for, so that you
   know it before you run it. It closes with the path of the skill
   file, for the reader who wants the whole procedure. A skill is the
   file that holds what a command does.

   You should now see the purpose, the arguments, the roster where the
   command has one, and a last line naming the skill file. A name that
   matches no command gets a plain statement that none exists, and the
   list of commands.

3. **`/man <method>`.** Claude prints the paragraph of the working
   method in full and, where a skill holds the method's shape, the
   path of that skill. The name matches without regard to case, and
   hyphens and spaces count alike. A name that is neither a method nor
   a question gets a statement that it is unknown, and the list of
   methods. Put `--deep` before a command or a method and it changes
   nothing; the page says so in one line.

   You should now see the method's paragraph and, where there is one,
   the skill's path.

4. **`/man [--deep] <question>`.** Anything that is neither a command
   nor a method is taken as a need in your own words.
   - Claude reads the index of the documentation, where every page
     carries the one question it answers, and chooses the pages whose
     question meets your need. Where your words can be read two ways
     that lead to different pages, it asks once, in one sentence, and
     waits for you.
   - Claude reads the chosen pages, and the skill they name where the
     detail matters. It answers from what it read in this run, not from
     memory.
   - The answer is in plain sentences. First comes the way the forge
     has, with what you type. Then comes what matters on that way.
     Where several ways fit, one is recommended, with its reason, once.
     Where the way leaves the forge, such as a repository to initialise
     or a program to install, Claude says so plainly, because the forge
     does not do that for you.
   - The pages read are named by path at the end.
   - Without `--deep`, the answer closes with one line offering
     `--deep`.
   - With `--deep` before the question, the answer has a second part
     under a line of its own: how the thing works in general. Claude
     reads it from the article on how the forge works behind the
     scenes, which lies in the engine's folder of articles, and from
     nowhere else. It reads the headings first and then only the part
     that answers. Every claim keeps the reservation the article gives
     it. A part that only stands near your subject is not taken. The
     article is named by path with the pages, and the part read by its
     heading.
   - Where the forge has nothing for your need, Claude says so. It
     names an open thread of the forge's own project if one carries the
     need. What it would do without a mechanism of the forge, it marks
     as its own.

   You should now see the answer, the paths of the pages read and the
   closing line.

The question form depends on the documentation having been generated,
because the index it reads is made by that run: see
[Generate the documentation](generate-the-documentation.md).

## What you have afterwards

A printed page or answer in the conversation, and nothing else. No file
is written, no command described is run, and nothing is decided. What
you do with the answer is your step.

## If something goes wrong

- A command name that does not exist: the manual says so and lists the
  commands.
- A method name that does not exist and is not a question: the manual
  says so and lists the methods.
- The forge has nothing for the need: the answer says so, as above.
- The way the answer shows leaves the forge: the answer says what you
  do outside it. The forge does not do it.

The table the overview is read from is also given as a page:
[Commands](../reference/commands.md).

## A worked example

A command page. You type:

```
/man critique
```

Claude prints the command's purpose and its arguments, then the roster
of lenses the critic dispatches over, each with what it looks for, and
closes with the path of the skill file.

A question. You type:

```
/man how do I keep a copy of my work on another machine?
```

Claude reads the index, chooses the pages whose question meets the
need and reads them. It answers with the way the forge has and the
command to type. It notes what matters on that way. If a step lies
outside the forge, such as creating the repository on a host, it says
the forge does not do it. It names the pages read by path and closes
with the line offering `--deep`. The same question with `--deep` before
it adds the second part from the article.

## See also

- [Commands](../reference/commands.md): the same table of commands, as
  a page.
- [Generate the documentation](generate-the-documentation.md): the run
  that makes the index the manual reads to answer a question.
- [The public folders of the engine](../about/the-public-folders.md):
  the folder of articles, the article `--deep` reads among them.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
