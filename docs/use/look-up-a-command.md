---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 30e859479df0937b
inputs:
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
---

# Look up a command, or ask how to do something

This page is for anyone working in the forge who wants to read what a command or a working method does, or who knows what they need but not which command meets it. `/man` is the forge's manual: it prints what the files that own a command say, or answers a need you put in your own words. You are the principal here, the person whose thinking is being forged.

## When to use it

- You want the list of commands and working methods.
- You want to know what one command takes and what it looks for before you run it.
- You want one working method explained.
- You have a need and no command in mind, for example "how do I put this project under version control".

## The command

```
/man [command | method | question]
```

`/manual` is an alias that does the same with the same arguments. The word `help` is not used because it is Claude Code's own command, hence the Unix name.

`/man` is read at the moment of the call from the files that own the information, so it is never out of date. It runs nothing it describes, writes nothing and decides nothing.

Typed as they stand:

```
/man
/man critique
/man walkthrough
/man how do I start a new project
```

## What happens

1. Bare `/man` lists every command, with its arguments and its purpose in one line, and then every working method with the first sentence of its paragraph. `/man` and `/manual` are among the commands listed. The last line tells you to ask `/man <command>` or `/man <method>` for a page.

   You should now see the commands and the methods, and the closing line.

2. `/man <command>` prints one command's page: its purpose, its arguments and the fuller statement of its purpose from the table of commands. Where the command works over a roster (the checks, the critic's lenses, the challenger's personas, the genres), it prints every member of that roster with its description and with what that member looks for, so that you know what a check, a lens, a persona or a genre examines before you run it. It closes with one line naming the file of the command's skill, for the reader who wants the whole procedure.

   You should now see the purpose, the arguments, the roster where there is one, and the path of the skill file.

   If no command has that name, it says so and prints the list of commands.

3. `/man <method>` prints the whole paragraph of one working method and, where a skill holds the method's shape, the path of that skill. The name is matched without regard to case, and a hyphen and a space count as the same.

   You should now see the paragraph, and the skill path where there is one.

   If the name matches no method and is not a question either, it says so and lists the methods.

4. `/man <anything else>` takes your words as a need. Claude reads the index of the documentation, where every page carries the one question it answers, and chooses the pages whose question meets your need. Where your need can be read two ways that lead to different pages, it asks once, in one sentence, and waits for your answer. It then reads the chosen pages, and the skill or definition a page names where the detail matters. An article listed in the index is long, so it reads the article's headings first and then only the part that answers. Nothing is answered from memory: every mechanism in the answer was read in that run.

   You should now see an answer in plain sentences.

5. The answer is shaped the same way every time:
   - First the way the forge has, with what you type.
   - Then what matters on that way.
   - Where several ways fit, one is recommended, with its reason, once.
   - Where the way leaves the forge, it says so plainly, for example a repository to initialise or a program to install, because the forge does not do that for you.
   - At the end, the pages it read, named by path.

6. Where the forge has nothing for your need, it says so. It names an open thread of the forge's own project if one carries the need. What Claude would do without a mechanism is marked as its own, not as the forge's.

   You should now see either the way or a plain statement that there is none.

## What you have afterwards

Text in the conversation, in the conversation language. Only the notation stays English: command names, file paths, front-matter keys and the names of the methods, each followed by its translation once. No file is written and no command has run. A question shows you a way; you decide whether to take it.

## If something goes wrong

- A name that is neither a command nor a method is read as a question. If you meant a command, check its spelling against the bare `/man` list.
- If the answer to a question seems to miss the need, say the need in other words. The pages are chosen by the question each one answers, so a clearer need chooses better pages.
- The question answer depends on the documentation's index. It is made by the documentation run, described on [Generate the documentation](generate-the-documentation.md). Without that index, the manual has no pages to choose from.

## A worked example

A command page:

```
/man critique
```

It prints the purpose of `/critique` and its arguments, then each lens the critic has, with its description and what it looks for, and ends with the path `.claude/skills/critique/SKILL.md`. Nothing runs.

A question:

```
/man how do I keep a copy of my project on another machine
```

Suppose the index has a page that answers how a project is saved and shared. Claude reads that page and the skill it names, and answers in this order: the command to type, what matters about it (for instance what it does to the remote), and, because setting up a remote repository is not something the forge does, a plain sentence saying that this step is yours. It ends with the paths of the pages it read. If it had found two pages that fit the need differently, it would first have asked one question to choose between them.

## See also

- [Commands](../reference/commands.md): the same table of commands, as a page.
- [Generate the documentation](generate-the-documentation.md): the run that makes the index the manual reads to answer a question.
- [The public folders of the engine](../about/the-public-folders.md): the articles the index lists and the manual may answer from.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
