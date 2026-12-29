---
description: Bring an existing project into projects/ — bare = the GitHub account's repositories to choose from, with an address = that repository cloned through scripts/forge-clone.py, the commit identity asked where git resolves none
argument-hint: "[git-url ...]"
---

Bring the project at `$ARGUMENTS` into the forge (POS.1060). Git is
done by `scripts/forge-clone.py` only (CLAUDE.md, Persistence); what
it prints, lists and refuses is its header's.

1. **Which repository.** With one address or several, those. Bare:
   run `python scripts/forge-clone.py --list` and show what it
   printed, the repositories of the GitHub account with the last
   push, the right and whether one is here already. The ones the
   principal names are the ones to clone, and naming them is his word
   for each. Where the script could not read the list, say why in
   its words and ask for the address; a repository on another server
   is always given by its address. The target directory is
   `projects/<repository name>` — the name falls out of the address
   (no slug parameter); if the directory already exists, stop and
   report.
2. **The clone.** On the principal's word run
   `python scripts/forge-clone.py <url>`, several one after another,
   each reported before the next. A clone that fails is relayed in
   git's own words; where they speak of the login, of a permission or
   of a host that could not be reached, lead the login by
   `.claude/reference/git-login.md`, the section the address fits,
   and run the clone again on the principal's word. Nothing is
   checked before the clone: the clone is the check.
3. **What the script reports**, relayed (its header says what); a
   project file missing is said as `templates/project.md` says.
   - *The identity.* The commit identity is git's, resolved per
     server from the user's own configuration (POS.0950); the script
     sets none and reports the one the clone resolves. When git
     resolves none, say in plain words what that means: git has no
     name and e-mail to sign commits for this server — the login
     that cloned the repository is a different thing — and
     `forge-save` commits nothing until git resolves one. Then ask
     for the name and the e-mail to sign with there, and on the
     principal's word write them through
     `python scripts/forge-config.py --identity <origin> <name>
     <email>`, the origin as the script printed it; for a repository
     on GitHub offer the account's own as `/setup` does
     (`.claude/skills/setup/SKILL.md`, step 2). Read back what git
     resolves in the clone and say it. Declined: say the save will
     stop until one is written, and the call that writes it.
   - *May write.* Said as the script says it, a fact: a repository
     the account may only read is still cloned and read, and a save
     into it will stop at the push.
4. **Open it.** Offer to open the project: on the principal's word
   run `/forge <slug>`, the project's map. After several clones the
   offer comes once, at the end, naming them. The engine does not
   track a project and cannot guess it, so a project is selected by
   naming it.

Nothing is written into the imported project by this command.
`/import-project` clones. A project already on this machine, in a
repository of its own, in another's or in none, is copied or linked
into `projects/<slug>` by hand, and the forge knows it from
`/forge <slug>` on (POS.0550).
