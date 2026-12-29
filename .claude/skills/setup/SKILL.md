---
description: First run after cloning the engine — say what of the forge's prerequisites is on the machine, create and fill CLAUDE.local.md by interview, set the session model to the forge's default, offer the forge's status line, lead the login to each git server and write its git identity, the global guard and the registration of the merge driver `ours` through `scripts/forge-config.py`; never overwrites
---

Prepare this instance of the forge (POS.1050). Run after cloning the
engine, before any other work. Two files in the engine — plus, on the
user's word, the global git configuration outside it, which is git's
own (POS.0950), written only through
`scripts/forge-config.py`; what each of its calls writes and what it
leaves is its header's.

The conversation language is not configured yet on a true first run:
speak whatever language the user speaks to you.

First of all, **the prerequisites**, a notice: run
`python scripts/forge-prerequisites.py` and show what it printed as a
table, what is here, what is missing and what each serves. Nothing is
installed, by the script or by this command, and nothing missing
stops the setup: a missing tool is needed only for what its row says,
and the row names where its installing is described. The same script
is run at any later moment a tool is in doubt or the user asks what
is installed.

Then the two document skills `/publish` needs, which the script
cannot see: look in the session's own list of skills for the Word and
the PowerPoint skill, under either of their names
(`scripts/forge_tools.py`, its header), and say in one line whether
each is there. Where one is missing, say that `/publish` makes no
designed file of that format without it, the plain file of `/render`
is made all the same, and ask whether the user wants it installed. On
his yes show the two commands the header names, one after the other,
for him to type into the session: they are commands of Claude Code,
which only the user types, so this command installs nothing itself.
When he has, look in the list of skills again and say whether the
skill is there; where it is not yet, say that it may show only in a
new session. On his no, go on.

1. **`CLAUDE.local.md`** at the engine root.
   - If it already exists: report briefly what it holds, touch
     nothing it has, and offer the lines the template has and the
     file lacks (an `Author` line on an instance made before it
     existed), asked for one by one and written on the user's word.
   - Otherwise copy `templates/CLAUDE.local.md` to the root and fill
     it by elicitation interview, one question at a time, the
     language first so that every later question arrives in it:
     - **Conversation language** — the language the working
       conversation runs in (the template says what follows it);
     - **Principal** — the role, whose thinking is being forged (the
       template's placeholder), asked with examples of a role, "the
       CTO", "a product owner", "an architect", and with what it is
       not: a name or a handle;
     - **Author** — the principal's handle, short, as it stands in
       the author column of every history record he decides
       (templates/history.md), asked with examples of a handle,
       initials or a short nickname such as "JDo", and with what it
       is not: the role.
     An answer that plainly belongs to the other of the last two
     questions is said so and the question asked again; nothing is
     moved between them in silence.
   - Keep the template's format; the file is gitignored and never
     committed.
2. **The git servers**, one at a time (POS.2240). First show what is
   there: `python scripts/forge-config.py` names the file git reads,
   the registration, the guard, a global identity and the identity
   stanzas. Then three questions, each its own message: does the user
   keep repositories on GitHub; on GitLab; on a private git server, a
   company's or his own. Each yes goes at once through the two steps
   below for that server, before the next question; a no goes on. All
   of it may be left for later, and Claude says so: `/import-project`
   asks at the first clone git resolves no identity for.
   - **The login**, led by `.claude/reference/git-login.md`, the
     section of that server; the page says what the forge leaves to
     the user and where a command runs. For GitLab the host is asked,
     gitlab.com or the company's; for a private server the address of
     a repository on it, as it will be cloned.
   - **The identity of that server**, asked anew for each, since a
     user may sign differently on each: a name and an e-mail, written
     on the user's word by one call,
     `python scripts/forge-config.py --identity <host | address>
     <name> <email>`, the server given as the script's header says.
     For GitHub the account is shown first, `--account`, and the
     user chooses between the account's name with GitHub's noreply
     address, written by `--identity github.com --from-account`, and
     a name and an e-mail of his own. Where the harness refuses a
     call that carries an e-mail, the command is printed for the user
     to run himself, behind an exclamation mark in the prompt: it
     asks nothing.
     A stanza or an identity file the script reports and leaves
     (another path, an absolute one among them, another name or
     e-mail) is shown, and `--replace` offered for it apart, again on
     the user's word.
   The identity is verified by git itself at the first
   `/import-project`: `scripts/forge-clone.py` reports the identity
   git resolves for the clone.
3. **The guard and the registration**, one step, on the user's word:
   `python scripts/forge-config.py --guard --register --zdiff3`,
   said in three sentences before it runs. The guard makes a commit
   in a repository on a server with no identity fail aloud instead of
   taking a default one. The registration of the merge driver `ours`
   lets git settle the forge's derived files by itself (SOL.0740).
   `zdiff3` shows a conflict with the text both sides started from.
   They hold for every repository on the machine and the call only
   adds; whoever wants one without the others says so and gets that
   call. Where the bare run reported a global `user.name` or
   `user.email`, say the guard only bites once that identity is
   removed and offer `--guard --unset-identity` apart, again only on
   the user's word. Where git reads another global file in each
   place, as the script's header says, say so: `/setup` runs once in
   each. Declined: print the commands for the user to run by hand.
   `forge-status` reports the registration afterwards, ok or the keys
   missing.
4. **`.claude/settings.local.json`**.
   - If it already exists: report the model it names and touch nothing
     of it but the status line below.
   - Otherwise create it with `{ "model": "fable" }`, the strongest
     model, and tell the user in one sentence: the session is set to
     Fable, which the forge including the blind reviewers runs on,
     and it can be changed at any time with `/model` or by editing
     this file (what runs on another model: POS.0930). Where the
     account does not offer Fable
     (`/model` does not list it), write the strongest model it lists
     and say which. A notice, not a question.
   - Then offer the **forge's status line** once (POS.2090, SOL.1030):
     in one sentence what it shows, and that it is optional and can be
     switched off with `--off` at any time; on the user's word run
     `python scripts/forge-statusline.py --on`. Where the script
     reports a status line of the user's own, show it and offer `--on
     --replace` apart, again on his word. Declined: say that asking
     for it in a word later switches it on.
5. **Whether this instance develops the forge**, asked once: will the
   user also change the forge itself, its commands, scripts and
   intent, or only use it. Only use it: nothing more. Develop it:
   offer to bring the forge's own project in beside the engine
   (POS.1980), on his word
   `python scripts/forge-clone.py --forge`, relayed as
   `/import-project` relays a clone
   (`.claude/skills/import-project/SKILL.md`, step 3). Whoever said
   no and changes his mind runs that call later.
6. Finish by pointing at the next step from the Quickstart: start a
   new project with `/new-project <slug>`, or bring an existing one
   with `/import-project`.
