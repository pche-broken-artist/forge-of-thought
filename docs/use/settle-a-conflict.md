---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: b7c47351eaf183cd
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

The step of a conflict is how a rebase or a merge that git left in
conflict is finished with Claude's help. This page is for you as the
principal (the person whose thinking is forged in the project, and
who decides every part of it). It shows what you see when `/save`
stops on a conflict with the remote, or when a merge leaves one
standing, and how you get from there to a clean, pushed repository.

## When to use it

Use it whenever a rebase or a merge stands in conflict, whoever
started it:

- a save whose rebase of your commits onto the remote conflicts;
- a merge made by hand;
- a session that found a rebase or a merge already standing. A
  session is one run of Claude Code, Anthropic's agent for the
  command line, in which you work with Claude.

The merge itself is not made by the forge. It is git's. The
integrator makes it on his own clone with git itself, outside the
forge's scripts, or it is made by a merge request. A merge request
without a conflict is merged on the server. What git leaves standing
on a clone is settled in this step.

## What you do

First see where the repository stands:

```
python scripts/forge-status.py <slug>
```

Then ask Claude to settle the conflict. When the step is finished,
save again:

```
/save
```

## What happens

1. **The conflict is reported.** Where `/save` met it, the save
   script has already made your commit and left the rebase standing,
   so nothing is lost. It prints the files in conflict and the step
   that follows. The status script says a rebase or a merge is in
   progress and how many files are in conflict.
   You should now see a line such as `rebase in progress - 2 file(s)
   in conflict; the step of a conflict (.claude/skills/save/SKILL.md),
   then forge-save` under the repository.

2. **A further save is refused.** While the rebase or the merge
   stands, a save stops before anything is staged or committed.
   Because of that, conflict markers are never committed. The script
   names the files again and the commands that finish the step.
   You should now see `A rebase is in progress in <slug> - nothing was
   staged or committed.` (or `A merge ...`), with the files listed
   below it.

3. **The conflict is left standing, not aborted.** Claude reads both
   sides of each conflict. It then puts the conflicts in front of you
   as a walkthrough (a list of decisions worked one item per message).
   Each message carries one conflict: what each side says, what would
   change, and Claude's proposition with the wording the file would
   receive. It closes with the verdict line `(a)ccept / (m)odify /
   (q)uestion / (r)eject / (p)ark`. You answer with your verdict,
   and the next conflict follows.
   You should now see one conflict per message, never a table asking
   for every verdict at once.

4. **The chosen wording is written.** At the end of the round Claude
   writes the wording you chose into the file, in place of the
   conflict markers. For an artefact (a document of the chain, such as
   the intent) it also writes a `changed` record into the artefact's
   history, as for any change. The record files merge as text. A
   conflict in a history, in `decisions.md` or in an index is two
   tails, one appended on each side, and both are kept.
   You should now see the files free of conflict markers, and for an
   artefact one new record at the end of its history.

5. **The commands that finish the step run on your yes.** The git
   hook (a script Claude Code runs before every command Claude sends)
   blocks every write to git but these, which it puts to you instead:
   - `git add <file>` without `--force`: stages the settled file;
   - `git rebase --continue` or `git merge --continue`: goes on with
     the rebase or the merge;
   - `git rebase --abort` or `git merge --abort`: gives the rebase or
     the merge up;
   - `git merge <branch>` with one branch name and no option: a merge
     Claude is asked to start.

   A rebase may stop again at the next conflict. Each file is settled
   and added, and the rebase is continued again until it ends.
   You should now see Claude Code ask you for each such command, and
   the command run only after your yes.

6. **Save again.** `/save` pushes the clean repository that is ahead
   of the remote.
   You should now see `saved and pushed to` followed by the origin.

## What you have afterwards

A repository with no rebase or merge in progress, your work and the
other side's joined in the wording you chose, a record of each
settled artefact in its history, and everything pushed to the remote.

## If something goes wrong

- **A save refuses with "A rebase is in progress" or "A merge is in
  progress".** The step is not finished. Settle each file, add it,
  and continue the rebase or the merge, then save again.
- **"The pull with rebase failed in <slug> and left no rebase to
  finish".** The commit is made and nothing was lost. The script says
  to check the network or the access to the remote and to save again.
- **"Push failed in <slug>".** The script says to check the network or
  the access to the remote and to try again. A later save pushes the
  clean repository that is ahead.
- **Both sides raised one document to the same version.** Git shows
  the clash at the end of the document's history, where both sides
  appended their records. The header's `version:` line conflicts only
  where the two numbers differ, and merges silently where they are the
  same. Whoever merges settles it: the merged document takes the next
  number, with one `changed` record naming the merge and what was
  joined. The records of both sides keep their numbers.
- **Both sides took the same item number.** The younger item is
  renumbered with a record, as [Stable IDs](../about/stable-ids.md)
  explains.

## A worked example

You and a colleague both work on the project `<slug>`. Each of you
changed the same sentence of one item in `10-intent.md`, and each
change was written with a record at the end of
`10-intent.history.md`. Your colleague pushed first.

1. You run `/save`. The script commits your work, finds that the
   remote has moved on, and rebases. The rebase stops and the script
   prints:

   ```
   Remote changes in <slug> conflict with yours. The rebase stands where it stopped, the commit is made and nothing was lost. The step of a conflict follows (.claude/skills/save/SKILL.md), one file at a time:
     10-intent.history.md
     10-intent.md
   ```

   followed by the commands to add each file, to continue the rebase
   and to save again.

2. You ask Claude to settle it. Claude reads both sides of the item.
   In one message it shows your sentence, your colleague's sentence,
   and a proposed wording that joins them, closed with the verdict
   line. You answer `a`.

3. The history is next. Its conflict is two tails: your record and
   your colleague's, each appended at the end. Claude keeps both.

4. At the end of the round Claude writes the accepted sentence into
   `10-intent.md` and one `changed` record into
   `10-intent.history.md`. If both of you had raised the intent to the
   same version, the merged intent takes the next number, and that
   record names the merge.

5. Claude Code asks you for `git add` on each file, then for `git
   rebase --continue`. You say yes to each.

6. You run `/save` again. It pushes the clean repository that is
   ahead.

## See also

- [Save your work](save-your-work.md): the save that stops on the
  conflict and the save that follows it.
- [Walk through a list](walk-through-a-list.md): the
  one-item-per-message shape the step runs in.
- [Working together on one project](../about/working-together.md):
  what the forge promises two people on one project and how each kind
  of file merges.
- [Stable IDs](../about/stable-ids.md): how an item number taken twice
  is settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
