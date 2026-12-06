---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 98d2974925b4341a
inputs:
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

Settling a conflict is the step that follows when git cannot join
your changes with someone else's on its own. This page is for you
when a save stops on a conflict with the remote, or when a merge you
made leaves one. It walks you from the first message you see to the
repository pushed again. In this step you work with Claude as the
principal, that is the person whose thinking the project forges and
who decides every question.

## When to use it

Use it in one of two situations:

- a save (see [Save your work](save-your-work.md)) found that the
  remote had moved on as well, replayed your commits onto it by
  rebase (git's way of putting your commits on top of the remote's),
  and that rebase conflicts;
- a merge of a branch left files in conflict.

A merge itself is done by git, never by a script of the forge. The
integrator (the person who merges the work of others) makes it by
hand on his own clone. A merge request that has no conflict needs no
hand and is merged on the server. Only what git leaves standing comes
to this step. What the forge promises two people on one project is
explained in
[Working together on one project](../about/working-together.md).

## What you do

When a save has stopped, look at the state of the repository first:

```
python scripts/forge-status.py <slug>
```

Then settle the conflicts with Claude, one at a time, and save again
with `/save` once the rebase or the merge is finished.

## What happens

1. **The save stops and says so.** The save script has made your
   commit and left the rebase standing where it stopped, so nothing
   is lost. It prints the files in conflict and the commands that
   follow.
   You should now see "Remote changes in ... conflict with yours. The
   rebase stands where it stopped, the commit is made and nothing was
   lost." followed by the list of files.

2. **The status report confirms it.** `python scripts/forge-status.py
   <slug>` reports the rebase or the merge in progress and how many
   files are in conflict.
   You should now see a line such as "rebase in progress - 2 file(s)
   in conflict; the step of a conflict, then forge-save".

3. **Claude lays the conflicts out as a walkthrough.** A walkthrough
   is the forge's way of working a list of decisions: one item per
   message, each closed by your verdict (see
   [Walk through a list](walk-through-a-list.md)). Claude reads both
   sides of each conflict. It puts one conflict per message in front
   of you: what each side says, what would change, and its
   recommendation with the exact wording the file would receive.
   You should now see one conflict and the line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.

4. **You give a verdict on each conflict.** Answer with the verdict,
   a single letter being enough. A question keeps the conflict open
   until you close it. Claude acknowledges your verdict and brings
   the next conflict.
   You should now see your verdict named in full and the next
   conflict, until none is left.

5. **Claude writes the chosen wording.** At the round's end Claude
   writes the wording you chose into each file. For an artefact (a
   document of the forge's chain, such as an intent) it also writes a
   `changed` record into the artefact's history, as for any change. A
   conflict in a history, in `decisions.md` or in an index is two
   tails appended after one last line. It is settled by keeping both
   tails.
   You should now see the files written with no conflict left in
   them.

6. **The finishing commands are put to you.** The forge's hook (a
   script Claude Code runs before every command Claude sends) lets
   Claude run only a few commands of git that write. It puts each of
   them to you, and the command runs on your yes:
   - `git add <file>` marks a settled file;
   - `git rebase --continue` goes on with the rebase, again after
     each conflict until it ends;
   - `git rebase --abort` gives the rebase up;
   - `git merge --continue` or `git merge --abort` does the same
     after a merge;
   - `git checkout --ours <file>` or `git checkout --theirs <file>`
     takes one side for a file in conflict;
   - `git merge <branch>`, with one branch name and no flag, starts a
     merge you ask Claude to make.

   Every other command of git that writes is refused, with the script
   to use instead.
   You should now see the rebase or the merge ended, and the status
   report no longer saying it is in progress.

7. **You save again.** `/save` pushes the clean repository that is
   ahead of the remote. After a merge made by hand, the branch is
   pushed as it stands, so its merge commit is kept.
   You should now see that the repository is saved and pushed.

## When both sides raised one document to the same version

Both sides may have raised one document to the same version. Git
shows this itself:

- the `version:` line of the header merges silently where both sides
  wrote the same number, and conflicts only where the numbers differ;
- the end of the document's history conflicts, because both sides
  appended their records there.

You settle it in the same step. The merged document takes the next
number. Its history gets one `changed` record naming the merge and
what was joined. The records of both sides keep their numbers.

An item number taken on both sides is renumbered as
[Stable IDs](../about/stable-ids.md) describes.

## What you have afterwards

A repository with no rebase or merge in progress, every conflict
settled by your verdict, the chosen wording in the files, the record
files holding both sides' records, and the result pushed to the
remote.

## If something goes wrong

- **A save refuses to start.** A rebase or a merge already in
  progress makes the save stop before it stages anything, so that
  conflict markers are never committed. The message reads "A rebase
  is in progress in ... - nothing was staged or committed. Finish the
  step of a conflict first, then save again", with the files and the
  commands that finish the step. Finish the step, then save again.
- **The pull failed but left no rebase.** The message reads "The pull
  with rebase failed in ... and left no rebase to finish; the commit
  is made and nothing was lost. Check network / remote access and
  save again." Check the network and the access to the remote, then
  save again.
- **The push failed.** The message reads "Push failed in ... Check
  network / remote access and try again." A clean repository that is
  ahead is pushed by the next save.
- **You want to give the step up.** Say so. Claude puts
  `git rebase --abort` (or `git merge --abort` after a merge) to you,
  and it runs on your yes.

## A worked example

A save of the project `<slug>` meets a remote where a colleague
changed the same sentence of one artefact, and where both of you
raised that artefact to version 0.4.

The save prints:

```
Remote changes in <slug> conflict with yours. The rebase stands where it stopped, the commit is made and nothing was lost. The step of a conflict follows, one file at a time:
  <artefact file>
  <its history file>
  settle each file (both sides laid out, the principal deciding), then: git -C '<path>' add <file>
  git -C '<path>' rebase --continue   (again after each conflict, until it ends; --abort gives it up)
  python scripts/forge-save.py <slug>   (pushes the clean repository that is ahead)
```

The header's `version:` line does not conflict, because both sides
wrote 0.4. Claude brings the first conflict: the sentence as you
wrote it, the sentence as your colleague wrote it, what each would
change, and its recommendation with the wording that would stand. The
message closes with the verdict line. You answer `m` and say which
half of each to keep. Claude puts the joined wording forward, and you
answer `a`.

The second conflict is the end of the history. Your record and your
colleague's record were both appended after the same last line.
Claude proposes keeping both, and you accept.

At the round's end Claude writes the joined sentence into the
artefact. The artefact takes version 0.5. Its history keeps both
records of 0.4 and gets one `changed` record naming the merge and
what was joined. Claude then asks for `git add` on each file and for
`git rebase --continue`; each runs on your yes. Last, `/save` pushes
the repository.

## See also

- [Save your work](save-your-work.md): the save that stops on the
  conflict and the save that follows it.
- [Walk through a list](walk-through-a-list.md): the
  one-item-per-message shape the step runs in.
- [Working together on one project](../about/working-together.md):
  what the forge promises two people on one project and how each kind
  of file merges.
- [Stable IDs](../about/stable-ids.md): how an item number taken
  twice is settled.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
