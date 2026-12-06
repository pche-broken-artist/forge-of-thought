#!/usr/bin/env python3
"""
forge-save.py - save the Forge to git: commit and push - the engine
and every project that is a repository of its own.

SYNOPSIS
    python scripts/forge-save.py [slug | path] [-m MESSAGE | -F FILE] [--tag NAME]

WHAT IT DOES
    Writes: git of the engine and of the projects: every change
    committed, a tag where asked, the commits rebased onto the origin
    and pushed.

    The engine (this repository) and the projects under projects/ are
    separate git repositories; the engine tracks no project, its own
    project projects/forge is a repository of its own beside it
    (POS.1980). Without arguments the script visits the engine and
    every project that is a repository of its own and gives each one
    with changes its own commit. With a slug it saves that one
    repository only; 'forge' names the whole, the engine and the
    forge's own project where it is cloned beside it, each its own
    commit, one message for both. A project directory without a
    repository is skipped with a note (bare) or refused (slug); a
    directory the engine tracks is the engine's and passed over.

    Per repository: stage everything, commit, then - when an origin is
    configured - push. The message is a subject and, after a blank
    line, a body (SOL.0990 of the forge solution design): read whole
    from a file through -F, the way a message with a body reaches the
    script in one short command, or given through -m; both at once are
    refused. Given none, the script makes one of the same shape from
    the files, 'save N file(s)' with the files in the body, one to a
    line. After the commit it prints the subject alone.

    Only where the remote's branch has moved on as well, the histories
    diverged, are the remote changes integrated first, by rebase; a
    branch that is merely ahead is pushed as it stands, so that a merge
    made by hand - the integrator's merge of a branch, a contributor's
    merge of the upstream - keeps its merge commit and nothing of the
    other side is replayed. A clean repository that is ahead of its
    upstream - a rebase finished by hand, a push that failed - is pushed
    the same way, so that the push has a door (SOL.0780 of the forge
    solution design); a branch with no upstream yet reaches the remote
    with its first commit.

    A rebase that conflicts is left standing, the commit made and
    nothing lost: the script prints the files in conflict and the step
    that follows, the step of a conflict, as the save skill has it
    (.claude/skills/save/SKILL.md), then this script again, which
    pushes the clean repository that is ahead. A repository with a rebase or a merge already in
    progress is refused before anything is staged, so that conflict
    markers are never committed.

    Without an origin the commit is kept locally and reported. With
    --tag <name> (one repository, so a slug is required) the commit is
    tagged and the tag pushed with it; when there is nothing to commit,
    the current HEAD is tagged, so a tag can mark a state before a
    large change; with 'forge' the tag goes on both, the engine and the
    project beside it, the same name, so that one release is one tag in
    both repositories (POS.1980). An existing tag is refused.

    The script never sets an identity, a remote or initialises a
    repository. It never uses git add -f and never git clean.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH. `forge_repos.py` beside it.

EXAMPLES
    python scripts/forge-save.py                   # every repository with changes
    python scripts/forge-save.py platform-strategy   # one thought project: projects/platform-strategy
    python scripts/forge-save.py forge             # the engine, and the forge's own project beside it
    python scripts/forge-save.py /tmp/fixture-copy # a project by its path
    python scripts/forge-save.py -m "my message"   # custom commit message
    python scripts/forge-save.py forge -F tmp/commit-message.txt   # the message, subject and body, from a file
    python scripts/forge-save.py forge --tag v3.33 # save the engine and tag the commit
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402


def save_repo(name, path, message, tag):
    if not fr.git_out(["config", "user.email"], path):
        fr.say(fr.label(name, "no commit identity - git resolves none for this host: run /setup "
                              f"for the per-host identity, or set a local one: git -C '{path}' "
                              "config user.name/user.email"), "yellow")
        return
    if tag and fr.git(["rev-parse", "--verify", "--quiet", f"refs/tags/{tag}"], path).returncode == 0:
        fr.fail(f"Tag '{tag}' already exists in {name} - nothing was changed.")
    standing = fr.in_progress(path)
    if standing:
        files = fr.conflicted(path)
        shown = "\n".join(f"  {f}" for f in files) or "  (none left in conflict)"
        fr.fail(f"A {standing} is in progress in {name} - nothing was staged or committed. "
                "Finish the step of a conflict first (.claude/skills/save/SKILL.md), "
                f"then save again:\n{shown}\n"
                f"  settle each file, then: git -C '{path}' add <file>\n"
                f"  git -C '{path}' {standing} --continue   (or --abort to give it up)")

    fr.git(["add", "-A"], path, check=True)
    nothing_to_commit = fr.git(["diff", "--cached", "--quiet"], path).returncode == 0
    ahead = 0
    if nothing_to_commit and not tag:
        counts = fr.git_out(["rev-list", "--count", "@{u}..HEAD"], path)
        if not counts and fr.git_out(["remote", "get-url", "origin"], path):
            # no upstream yet (a branch made locally, a clone switched by
            # forge-branch): count against the remote's branch of the same
            # name after a fetch, or push a branch the remote does not have
            branch = fr.git_out(["rev-parse", "--abbrev-ref", "HEAD"], path)
            fr.git(["fetch", "origin", branch], path)
            if fr.git(["rev-parse", "--verify", "--quiet", f"refs/remotes/origin/{branch}"], path).returncode == 0:
                counts = fr.git_out(["rev-list", "--count", f"origin/{branch}..HEAD"], path)
            else:
                counts = fr.git_out(["rev-list", "--count", "HEAD"], path)
        ahead = int(counts) if counts else 0
        if not ahead:
            fr.say(fr.label(name, "nothing to save"), "grey")
            return

    msg = message
    if not msg and not nothing_to_commit:
        files = fr.git_out(["diff", "--cached", "--name-only"], path).splitlines()
        msg = f"save {len(files)} file(s)\n\n" + "\n".join(files)

    if nothing_to_commit and tag:
        fr.say(fr.label(name, "nothing to commit - tagging the current state"), "grey")
    elif nothing_to_commit:
        fr.say(fr.label(name, f"nothing to commit - {ahead} commit(s) ahead of origin, pushing"), "grey")
    else:
        r = fr.git(["commit", "-m", msg], path)
        if r.returncode != 0:
            fr.fail(f"Commit failed in {name}.\n{r.stdout.strip()}")
        print(fr.label(name, f"committed: {msg.splitlines()[0]}"))
        print(fr.git_out(["diff-tree", "--no-commit-id", "--stat", "-r", "HEAD"], path))

    if tag:
        if fr.git(["tag", tag], path).returncode != 0:
            fr.fail(f"Tag '{tag}' could not be created in {name}.")
        print(fr.label(name, f"tagged: {tag}"))

    origin = fr.git_out(["remote", "get-url", "origin"], path)
    if not origin:
        kept = "commit and tag kept locally" if tag else "commit kept locally"
        fr.say(fr.label(name, f"not pushed - no origin configured ({kept})"), "yellow")
        return

    branch = fr.git_out(["rev-parse", "--abbrev-ref", "HEAD"], path)
    if fr.git(["ls-remote", "--exit-code", "--heads", "origin", branch], path).returncode == 0:
        # The rebase only where the remote's branch moved on: a branch that
        # is merely ahead is pushed as it stands, so that a merge made by
        # hand keeps its merge commit instead of being flattened into the
        # other side's commits replayed one by one (THR.0820).
        state = fr.remote_state(path)
        if state.startswith("diverged"):
            print(fr.label(name, f"{state}: integrating the remote changes by rebase"))
        if state.startswith("diverged") and fr.git(["pull", "--rebase", "origin", branch], path, capture=False).returncode != 0:
            slug = "forge" if name.startswith("forge") else name
            if fr.in_progress(path) != "rebase":
                fr.fail(f"The pull with rebase failed in {name} and left no rebase to finish; "
                        "the commit is made and nothing was lost. Check network / remote access and save again.")
            files = fr.conflicted(path)
            shown = "\n".join(f"  {f}" for f in files) or "  (none left in conflict)"
            fr.fail(f"Remote changes in {name} conflict with yours. The rebase stands where it stopped, "
                    "the commit is made and nothing was lost. The step of a conflict follows "
                    "(.claude/skills/save/SKILL.md), one file at a time:\n"
                    f"{shown}\n"
                    f"  settle each file (both sides laid out, the principal deciding), then: git -C '{path}' add <file>\n"
                    f"  git -C '{path}' rebase --continue   (again after each conflict, until it ends; --abort gives it up)\n"
                    f"  python scripts/forge-save.py {slug}   (pushes the clean repository that is ahead)")
    if fr.git(["push", "-u", "origin", branch], path, capture=False).returncode != 0:
        fr.fail(f"Push failed in {name}. Check network / remote access and try again.")
    if tag and fr.git(["push", "origin", tag], path, capture=False).returncode != 0:
        fr.fail(f"Tag '{tag}' was created but could not be pushed from {name}. "
                f"Push it later: git -C '{path}' push origin {tag}")
    what = f"saved and pushed (with tag {tag}) to {origin}" if tag else f"saved and pushed to {origin}"
    fr.say(fr.label(name, what), "green")


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("slug", nargs="?", help="one repository: a project's slug or the path of its directory ('forge' = the engine); bare = every one with changes")
    ap.add_argument("-m", "--message", help="commit message (default: made from the files)")
    ap.add_argument("-F", "--message-file", help="a file holding the commit message: a subject and, after a blank line, a body")
    ap.add_argument("--tag", help="tag the commit (needs a slug)")
    a = ap.parse_args(argv)
    fr.need_git()
    fr.need_engine_repo()
    if a.tag and not a.slug:
        fr.fail("--tag needs one repository: name the slug ('forge' for the engine).")
    message = a.message
    if a.message_file:
        if a.message:
            fr.fail("The message comes through -m or from a file through -F, not both.")
        source = Path(a.message_file)
        if not source.is_file():
            fr.fail(f"No message file at {a.message_file} - nothing was changed.")
        message = source.read_text(encoding="utf-8-sig").strip()
        if not message:
            fr.fail(f"The message file {a.message_file} is empty - nothing was changed.")
    repos = fr.repos_to_visit(
        a.slug, "Project '{slug}' is not a repository - run 'git -C projects/{slug} init -b main' once, then save.")
    for name, path in repos:
        # the tag on both where 'forge' names two: one release, one tag in both repositories (POS.1980)
        save_repo(name, path, message, a.tag)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
