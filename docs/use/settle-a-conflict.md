---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 23baf8ff3d93c51e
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

The step of a conflict is how a rebase or a merge that git left
standing in conflict is finished: Claude lays out both sides, you
decide, Claude writes what you chose, and git's finishing commands
run on your yes. This page is for you as the principal (the person
whose thinking is forged and who decides every change) when
`/save` stops on a conflict with the remote, or a merge leaves one.

## When to use it

Use it whenever a rebase or a merge stands in conflict, whoever
started it:

- a save whose rebase of your commits onto the remote conflicts;
- a merge made by hand;
- a session (one run of Claude Code) that found a conflict already
  standing.

The merge itself belongs to git, not to the forge. The integrator
(the person who merges) merges by hand on his own clone, outside
the forge's scripts, or by a merge request. A merge request without
conflict is merged on the server. What git leaves standing on a
clone is settled in this step.

Two kinds of file behave differently in a conflict:

- a history, `decisions.md` or an index: the conflict is two tails,
  and both are kept;
- an artefact (a document of the chain): the same item or sentence
  was changed on both sides, and a person settles it with Claude's
  help.

## What you do

You start nothing yourself: Claude takes up the step as soon as it
meets the conflict. To see where a repository stands, you can type:

```
python scripts/forge-status.py <slug>
```

## What happens

1. **The save stops.** Where the remote's branch moved on as well,
   the save script rebases your commits onto it. If that rebase
   conflicts, the script has already made your commit and leaves the
   rebase standing, so nothing is lost. It prints the files in
   conflict and the step that follows: add each settled file,
   `rebase --continue` again after each conflict until it ends, then
   the save script once more.
   You should now see "Remote changes in <slug> conflict with
   yours. The rebase stands where it stopped, the commit is made and
   nothing was lost.", followed by the list of files in conflict.

2. **The state is visible.** The status script reports the rebase or
   the merge on the repository's own lines. A further save is refused
   before anything is staged until the step is finished. This is so
   that conflict markers are never committed.
   You should now see "rebase in progress - N file(s) in conflict;
   the step of a conflict (.claude/skills/save/SKILL.md), then
   forge-save" (or "merge in progress") in the status report.

3. **Claude lays out the conflicts as a walkthrough.** A walkthrough
   is a list worked one item per message, each item closing with
   your verdict. The conflict is left standing, not aborted. Claude
   reads both sides through the reading commands of git and puts one
   conflict per message in front of you. Each message says what the
   two sides say, what would change, and Claude's proposition with
   the exact wording the file would receive. You answer with one
   verdict: `a`, `m`, `q`, `r` or `p`.
   You should now see one conflict with its proposition, closing
   with the line `(a)ccept / (m)odify / (q)uestion / (r)eject /
   (p)ark`.

4. **Claude writes what you chose.** Your verdicts are carried in
   the conversation and written once, at the round's end, on your
   word `write`. Claude first reflects the whole round back. It then
   writes the chosen wording into the file, the conflict markers
   being plain text it replaces. For an artefact it also writes a
   `changed` record into the artefact's history, as for any change.
   A record file (a history, `decisions.md`, an index) merges as
   text: a conflict in one of them is two tails, and both are kept.
   You should now see the files holding the wording you chose, with
   no conflict markers left.

5. **The finishing commands run on your yes.** The git hook
   (`scripts/hook-git.py`, which Claude Code runs before every shell
   command Claude sends) refuses every write of git but these, which
   it puts to you instead:
   - `git add <file>` without `--force` and without the interactive
     flags (stages a settled file);
   - `git rebase --continue` and `git rebase --abort` (finish or give
     up a rebase);
   - `git merge --continue` and `git merge --abort` (finish or give
     up a merge);
   - `git merge <branch>` with one name and no flag (a merge Claude
     is asked to start);
   - `git checkout --ours <file>` or `git checkout --theirs <file>`
     (takes one side of a file in conflict).

   They run through the Bash tool (Claude's tool for running a shell
   command). The hook refuses git in the PowerShell tool. A rebase
   asks for `--continue` again after each conflict, until it ends.
   You should now see each command put to you for a yes, and after
   the last one the status report no longer naming a rebase or a
   merge in progress.

6. **Save again.** Type `/save` again; the save script prints it as
   `python scripts/forge-save.py <slug>`. It pushes the clean
   repository that is ahead of its origin.
   You should now see "saved and pushed to" followed by the origin.

### A version or a number given twice

Where both sides raised one document to the same version, git shows
the clash at the end of the document's history. Both sides appended
their records there, and that conflicts as text. The header's
`version:` line conflicts only where the two numbers differ; where
they are the same it merges silently. The merged document takes the
next number, with one `changed` record naming the merge and what was
joined. The records of both sides keep their numbers.

An item number taken twice on two branches is renumbered as
[Stable IDs](../about/stable-ids.md) says.

## What you have afterwards

- A repository with no rebase or merge in progress, pushed to its
  origin.
- Each artefact in conflict holding the wording you chose, with a
  `changed` record in its history.
- Each record file in conflict holding both tails.

## If something goes wrong

- **"The pull with rebase failed in <slug> and left no rebase to
  finish".** The rebase failed without leaving a conflict to settle.
  The commit is made and nothing was lost. Check network and remote
  access, then save again.
- **"A rebase is in progress in <slug> - nothing was staged or
  committed."** (or "A merge is in progress"). The save was refused
  because the step is not finished. Settle the files it lists, run
  the finishing commands on your yes, then save again.
- **The hook refuses a git command in the PowerShell tool.** Git
  runs through the Bash tool alone; the same command is sent there.
- **The hook refuses a merge.** Only a merge of one named branch
  without flags is put to you. A merge with flags or with several
  names is refused.
- **You want to give up the conflict.** `git rebase --abort` or
  `git merge --abort` gives it up, on your yes.
- **"Push failed in <slug>."** Check network and remote access and
  save again.

## A worked example

You save project `<slug>`. A colleague has meanwhile pushed a change
to the same sentence of one item of the intent, and appended a
record to the intent's history.

1. The save script commits your change, tries the rebase and stops.
   It prints "Remote changes in <slug> conflict with yours." and two
   files: the intent and its history.
2. Claude takes up the step. The history is a record file: its
   conflict is two tails, one record from each side, and both are
   kept. The intent is an artefact. Claude's message shows the
   sentence as your colleague wrote it and as you wrote it, and
   proposes a wording that joins both. It closes with
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.
3. You answer `a`. Claude proposes the write, and you say `write`.
   Claude writes the joined sentence into the intent and a `changed`
   record into its history, and keeps both tails of the history.
4. The hook puts `git add <file>` to you for each file, then
   `git rebase --continue`. You say yes to each.
5. You type `/save` again. The script pushes, and says "saved and
   pushed to" followed by the origin.

## See also

- [Save your work](save-your-work.md): the save that stops on the
  conflict and the save that follows it.
- [Walk through a list](walk-through-a-list.md): the one-item-per-message
  shape the step runs in.
- [Working together on one project](../about/working-together.md):
  what the forge promises two people on one project and how each kind
  of file merges.
- [Stable IDs](../about/stable-ids.md): how an item number taken twice
  is settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
