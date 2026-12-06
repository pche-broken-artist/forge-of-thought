---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 0f9ccc2c9502e6a0
inputs:
  - .claude/skills/save/SKILL.md#The step of a conflict
  - CLAUDE.md#Persistence (git)
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/hook-git.py
  - .claude/skills/walkthrough/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0840
  - projects/forge/10-intent.md#POS.1710
  - projects/forge/10-intent.md#POS.1750
  - projects/forge/10-intent.md#POS.1790
---

# Settle a conflict

The step of a conflict is how you finish a git rebase or merge that
has stopped on a conflict, with Claude laying out both sides and you
deciding each one. This page is for the principal (the person whose
thinking is forged in the project, and who decides everything in it).
It covers what you see when `/save` stops on a conflict with the
remote or when a merge leaves one, what you do, and how the repository
ends up saved again. Terms of the forge used here are listed in the
[Glossary](../reference/glossary.md).

## When to use it

Use it whenever a rebase or a merge stands in conflict, whoever
started it:

- a save whose rebase of your commits onto the remote conflicts;
- a merge made by hand;
- a rebase or a merge that Claude finds already standing when it
  starts work.

The merge itself is done by git, not by the forge. The integrator (the
person who merges branches) merges by hand on his own clone with git
itself, outside the forge's scripts, or through a merge request. A
merge request without conflict is merged on the server. What git
leaves standing in conflict is settled in this step.

What can conflict differs by file, as
[Working together on one project](../about/working-together.md)
describes:

- a history, `decisions.md` or an index: two tails, settled by keeping
  both;
- an artefact (a document of the chain, such as the intent): the same
  item or sentence changed on both sides, settled by you with Claude's
  help.

## What you do

When the conflict stands, ask Claude to settle it, then save again:

```
/save <slug>
```

To see the state of a repository at any time:

```
python scripts/forge-status.py <slug>
```

## What happens

1. **The save stops.** `/save` commits your changes first (see
   [Save your work](save-your-work.md)). Where the remote's branch has
   moved on as well, it rebases your commits onto it. When that rebase
   conflicts, the script leaves the rebase standing and does not abort
   it. It prints the files in conflict and the step that follows:

   - settle each file, then `git -C '<path>' add <file>`;
   - `git -C '<path>' rebase --continue`, again after each conflict,
     until it ends (`--abort` gives it up);
   - `python scripts/forge-save.py <slug>`, which pushes the clean
     repository that is ahead.

   You should now see "Remote changes in <name> conflict with yours.
   The rebase stands where it stopped, the commit is made and nothing
   was lost." followed by the list of files in conflict.

2. **The state is reported.** `python scripts/forge-status.py` says a
   rebase or a merge is in progress and how many files are in
   conflict. A further save is refused before anything is staged until
   the step is finished. Because of this refusal, conflict markers are
   never committed.

   You should now see a line such as "rebase in progress - 2 file(s)
   in conflict" under the repository. A save started now prints "A
   rebase is in progress in <name> - nothing was staged or committed."

3. **Claude lays out the conflicts as a walkthrough.** A walkthrough is
   the forge's way of putting a list of decisions to you: one item per
   message, each closing with a proposition and the verdict line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark` (see
   [Walk through a list](walk-through-a-list.md)). Claude reads both
   sides of each conflict and puts one conflict per message in front of
   you. Each message says what each side holds, what would change, and
   Claude's recommendation with the exact wording the file would
   receive. You give the verdict.

   You should now see one conflict in the message, with both sides and
   the proposed wording, ending in the verdict line.

4. **Claude writes the result.** Verdicts are carried in the
   conversation and written once, at the round's end, on your `write`.
   Claude writes the chosen wording into the file in place of the
   conflict markers. For an artefact, it also appends a `changed`
   record to the artefact's history (its companion file
   `<file>.history.md`), as for any change. The record files merge as
   text: a conflict in one of them is two tails, and both are kept.

   You should now see the files with no conflict markers left, and
   Claude naming each file it wrote.

5. **The finishing commands run on your yes.** Only the commands that
   the git hook names for this step are put to you. The git hook is the
   check that Claude Code runs before every command Claude sends. The
   commands are:

   - `git add <file>` without `--force`, to mark the settled file;
   - `git rebase --continue` or `git rebase --abort`, to continue or
     give up the rebase;
   - `git merge --continue` or `git merge --abort`, to continue or
     give up the merge;
   - `git merge <branch>` with one branch name and no option, where
     you ask Claude to start the merge of that branch;
   - `git checkout --ours <file>` or `git checkout --theirs <file>`,
     to take one side of a file whole.

   Claude Code asks you before each of them and runs it on your yes.
   They run through the Bash tool, because the hook refuses git in the
   PowerShell tool. In a rebase, `rebase --continue` may stop at the
   next conflicting commit. Steps 3 to 5 then repeat until the rebase
   ends.

   You should now see the rebase or the merge finished, and
   `python scripts/forge-status.py` no longer reporting it in progress.

6. **You save again.** `/save <slug>` finds a clean repository that is
   ahead of its remote and pushes it.

   You should now see "nothing to commit - N commit(s) ahead of
   origin, pushing" and then "saved and pushed to ...".

## What you have afterwards

- The repository is clean and pushed, with your commits and the
  remote's together.
- Every conflicted file holds the wording you chose.
- Every artefact settled in the step carries a `changed` record of the
  settlement in its history.
- Every record file keeps the records of both sides.

## If something goes wrong

- **The save says "The pull with rebase failed in <name> and left no
  rebase to finish".** The commit is made and nothing was lost. Check
  the network or the access to the remote and save again.
- **The save says "A rebase is in progress" or "A merge is in
  progress" and stages nothing.** The step is not finished. Settle the
  files it lists and mark each with `git add <file>`. Continue with
  `rebase --continue` or `merge --continue`, or give it up with
  `--abort`. Then save again.
- **Claude's git command is refused when sent through PowerShell.**
  The hook allows git only through the Bash tool. The same command
  goes to the Bash tool instead.
- **Any other git command that writes is refused.** The hook names the
  forge script to use instead, or says to ask you. Writes of git go
  through the scripts in `scripts/`. The commands listed in step 5 are
  the only exception.
- **Both sides raised one document to the same version.** Git shows
  the clash at the end of the document's history, where both sides
  appended their records. The header's `version:` line conflicts only
  where the two numbers differ, and merges silently where they are the
  same. The merged document takes the next version number, with one
  `changed` record naming the merge and what was joined. The records of
  both sides keep their numbers.
- **One item number was taken on both sides.** The younger item is
  renumbered with a record, in a walkthrough, as
  [Stable IDs](../about/stable-ids.md) describes.

## A worked example

You run `/save <slug>`. Someone else has pushed a change to the same
project. Both of you changed one sentence of the intent and raised it
to the same version. The rebase stops, and the script lists:

```
  10-intent.md
  10-intent.md.history.md
```

In `10-intent.md`, git has left both sides of the sentence between
its markers:

```
<<<<<<< <one side>
- **<ID>** <the sentence as the remote has it>
=======
- **<ID>** <the sentence as you wrote it>
>>>>>>> <the other side>
```

In `10-intent.md.history.md`, each side appended its record at the
end:

```
<<<<<<< <one side>
<the record the remote appended>
=======
<the record you appended>
>>>>>>> <the other side>
```

Claude puts the sentence in front of you. It says what each side
says, what would change, and its recommendation with the exact wording
to keep, closing with the verdict line. You accept. The history needs
no decision: it is two tails, and both are kept.

You say `write`. Claude writes the chosen sentence into
`10-intent.md` and raises it to the next version. It keeps both
records in `10-intent.md.history.md` and appends one `changed` record
naming the merge and what was joined.

Claude Code then asks you to run `git add 10-intent.md`,
`git add 10-intent.md.history.md` and `git rebase --continue`, one at
a time. You say yes to each. The rebase ends. You run `/save <slug>`
again, and the clean repository is pushed.

## See also

- [Save your work](save-your-work.md): the save that stops on the
  conflict and the save that follows it.
- [Walk through a list](walk-through-a-list.md): the one-item-per-message
  shape the step runs in.
- [Working together on one project](../about/working-together.md): what
  the forge promises two people on one project and how each kind of
  file merges.
- [Stable IDs](../about/stable-ids.md): how an item number taken twice
  is settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
