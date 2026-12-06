---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 0f16fe1f8f8003cf
inputs:
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
  - .claude/reference/commands.md
---

# Look up a command, or ask how to do something

`/man` is the forge's manual: it prints what a command or a working method is for, and it answers a need you say in your own words. This page is for the principal (the person whose thinking is being forged) who wants to know what a command does before running it, or does not know which command fits.

## When to use it

- You want the list of commands and working methods.
- You want to know what one command is for and what it takes.
- You want to know what one working method is.
- You have a need and no command in mind, for example "how do I keep my work safe".

## The command

```
/man [command | method | [--deep] question]
```

`/manual` is an alias and does the same. The word `help` is not used, because it is Claude Code's own command (Claude Code is the program the forge runs in).

`/man` is read at the moment of the call from the files that own the commands, the methods and the documentation. It runs nothing, writes nothing and decides nothing. What it shows is a way; whether to take it is yours.

## What happens

1. **Bare `/man`.** Claude lists the commands, each with its arguments and its purpose in one line, `/man` and `/manual` among them. Then it lists the working methods, each with the first sentence of its description. It closes with one line naming the three uses and `--deep`.

   You should now see the two lists and the closing line.

2. **`/man <command>`.** Claude prints the command's purpose, its arguments and its row of the commands table in full. Where the command works over a roster (checks, lenses, personas, genres), it also prints each entry with what that entry looks for, so you know before running it. It closes with the path of the command's skill file, for the case that you want the whole procedure.

   You should now see the purpose, the arguments, the roster if there is one, and a last line naming the skill file. A name that is no command gets one line saying so and the list of commands.

3. **`/man <method>`.** Claude prints the method's paragraph in full and, where a skill holds the method's shape, the path of that skill. Case and hyphens against spaces do not matter. A name that is neither a method nor a question gets one line saying so and the list of methods.

   You should now see the paragraph and, where there is one, the skill path.

4. **`/man <question>`.** Anything that is neither a command nor a method is taken as a need. Claude reads the documentation's index, where every page carries the one question it answers, and chooses the pages that meet your need. Where your words can be read two ways that lead to different pages, it asks once, in one sentence, and waits. Then it reads the chosen pages, and the skill they name where the detail matters, and answers in plain sentences:
   - the way the forge has first, with what you type;
   - then what matters on that way;
   - where several ways fit, one recommended, with its reason;
   - plainly, where the way leaves the forge (a repository to initialise, a program to install), because the forge does not do that for you.

   The pages it read are named by path at the end.

   You should now see an answer that starts with the forge's way and ends with the paths of the pages read.

5. **The closing line of a question.** Without `--deep`, the answer closes with one line offering `--deep`. With `--deep` before the question, the answer gets a second part under a line of its own: how the thing works in general. Claude reads it from the article on how the forge works behind the scenes, in the engine's folder of articles ([The public folders of the engine](../about/the-public-folders.md)), and from nowhere else. It reads the headings first and then only the part that answers. Every claim keeps the reservation the article gives it. A part that only stands near the subject is not taken. Where no part is about the subject, the second part is one line saying so. `--deep` before a command or a method changes nothing, and the page says so in one line.

   You should now see a second part, or the one line saying the article has nothing on the subject.

6. **Where the forge has nothing.** Claude says so. It names an open thread of the forge's own project if one carries the need, and it marks as its own what it would do without a mechanism.

## What you have afterwards

Text in the conversation, and nothing else: no file is written and nothing is run. It is printed in the conversation language; the notation stays English (command names, file paths, front-matter keys, the names of the methods).

## If something goes wrong

- The name you typed matches no command and no method: it is taken as a question. If it was meant as a command, check the spelling against the bare list.
- The answer to a question is thin or off: the index it reads is made by the documentation run, so an index that is out of date answers from old pages. See [Generate the documentation](generate-the-documentation.md).
- Claude asks a one-sentence question before answering: your need could be read two ways that lead to different pages. Answer it and the rest follows.

## A worked example

A command page. You type:

```
/man save
```

Claude prints the purpose of `/save`, its arguments, its row of the commands table in full, and a last line with the path `.claude/skills/save/SKILL.md`. Where a command has a roster, the entries come between the row and that last line.

A question. You type:

```
/man how do I keep my work safe between sessions?
```

Claude reads the index, chooses the pages that answer that question, reads them and answers: first the command the forge has for it and what you type, then what matters about it, then, where more than one way fits, the one it recommends and why. It names the pages it read by path. The answer closes with the line offering `/man --deep <question>`. If you had typed `/man --deep how do I keep my work safe between sessions?`, the second part would follow, drawn from the article and nothing else.

## See also

- [Commands](../reference/commands.md): the same table of commands, as a page.
- [Generate the documentation](generate-the-documentation.md): the run that makes the index the manual reads to answer a question.
- [The public folders of the engine](../about/the-public-folders.md): the folder of articles, the article `--deep` reads among them.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
