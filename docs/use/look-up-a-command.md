---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: d51bac2c0b4b9f55
inputs:
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
  - .claude/reference/commands.md
---

# Look up a command, or ask how to do something

`/man` is the forge's manual: it prints the page of a command or of a
working method, and it answers a need that you say in your own words.
This page is for the principal (the person whose thinking is forged)
who wants to know what a command does before running it, or who knows
what is wanted and not which command serves it. The alias `/manual`
does the same with the same arguments.

## When to use it

- You want the list of what the forge can do.
- You know a command and want its purpose, its arguments and what it
  dispatches over before you run it.
- You want to read how a working method runs.
- You have a need and do not know the way, for instance "how do I
  bring an existing repository in?".

The word `help` is Claude Code's own command, so the forge's manual
has the Unix name `man`. The forge has no second help command.

## The command

```
/man [command | method | [--deep] question]
```

Typed bare, `/man` lists everything. With a command name such as
`/man critique`, it prints that command's page. With a method name
such as `/man walkthrough`, it prints that method's page. With
anything else it takes your words as a need.

`/man` runs nothing, writes nothing and decides nothing. Everything it
prints is read at the moment of the call from the files that own it,
so the manual never says more or less than the forge does.

## What happens

1. **Bare.** Claude prints the commands, each with its arguments and
   its purpose cut to one line, then the working methods, each with
   the first sentence of its paragraph. It closes with one line that
   names the three uses and `--deep`.

   You should now see the list of commands and methods, and the
   closing line.

2. **With a command.** Claude prints the command's purpose, its
   arguments, the roster the command dispatches over where it has one,
   and the path of its skill file. A roster is the set of members the
   command chooses from, such as the lenses of a critic. Each member
   is shown with what it looks for, so that you know what a check, a
   lens, a persona or a genre examines before you run it. The last
   line names the skill file, for the reader who wants the whole
   procedure.

   You should now see the command's purpose and arguments, its roster
   if it has one, and the skill file named at the end.

3. **With a method.** Claude prints the method's paragraph in full
   and, where the paragraph names a skill that holds the method's
   shape, that skill's path.

   You should now see the paragraph of the method and, where there is
   one, the path of its skill.

4. **With a question.** Anything that is neither a command nor a
   method is read as a need. Claude does this:
   - It reads the index of the documentation, where every page
     carries the one question it answers, and chooses the pages whose
     question meets your need. The index must exist: the run that
     makes it is described in
     [Generate the documentation](generate-the-documentation.md).
   - Where your need can be read two ways that lead to different
     pages, it asks once, in one sentence, and waits.
   - It reads the chosen pages, and the skill they name where the
     detail matters.
   - It answers in plain sentences. The way the forge has comes
     first, with what you type. Then comes what matters on that way.
     Where several ways fit, it recommends one and gives its reason.
     Where the way leaves the forge (a repository to initialise, a
     program to install), it says so plainly, since the forge does not
     do that for you.
   - It names the pages it read by path at the end.

   You should now see an answer that starts with the way, and a list
   of the pages read at its end.

5. **The close of a question.** Without `--deep`, the answer ends with
   one line that offers `--deep`. With `--deep` before the question,
   the answer gets a second part under a line of its own: how the
   thing works in general. That part is read from the article on how
   the forge works behind the scenes, in the engine's folder of
   articles (see
   [The public folders of the engine](../about/the-public-folders.md)),
   and from nowhere else. Claude reads the article's headings first and
   then only the part that answers. Every claim keeps the reservation
   the article gives it. A part that only stands near the subject is
   not taken.

   You should now see, with `--deep`, a second part that is separate
   from the way.

`--deep` before a command or a method changes nothing, and the page
says so in one line.

Everything prints in the conversation language. The notation stays
English: command names, file paths and front-matter keys.

## What you have afterwards

You have read a page or an answer, and nothing else has changed. No
file was written and no command ran. If you want a way the answer
showed, you type its command yourself.

For the table of the commands as a page of its own, see
[Commands](../reference/commands.md).

## If something goes wrong

- The word is no command: Claude says so and lists the commands.
- The word is no method and not a question: Claude says so and lists
  the methods.
- The forge has nothing for your need: Claude says so. It names an open
  thread of the forge's own project if one carries the need, and marks
  what it would do without a mechanism as its own.
- With `--deep`, no part of the article is about the subject: the
  second part is one line saying so, and nothing is applied to the
  question that the article does not apply itself.

## A worked example

A command page. You type:

```
/man critique
```

Claude prints the critic's purpose and its arguments, then each lens
of the roster with what that lens looks for, and closes with the path
of the skill file that holds the whole procedure.

A question. You type:

```
/man how do I bring in a repository that already exists?
```

Claude reads the index of the documentation, chooses the pages whose
question meets the need, and answers: first the command the forge has
for it, with the line you type; then what matters on that way; then,
if several ways fit, the one it recommends and why. If part of the
way happens outside the forge, it says so. The pages read are named
by path at the end, and the last line offers
`/man --deep how do I bring in a repository that already exists?`.

## See also

- [Commands](../reference/commands.md): the same table of commands, as
  a page.
- [Generate the documentation](generate-the-documentation.md): the run
  that makes the index the manual reads to answer a question.
- [The public folders of the engine](../about/the-public-folders.md):
  the folder of articles, the article `--deep` reads among them.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
