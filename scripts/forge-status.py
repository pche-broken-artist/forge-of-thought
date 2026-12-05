#!/usr/bin/env python3
"""
forge-status.py - report the git state of the engine and every
project: unsaved changes, the branch, the last commit; with --remote
also the state against the origin, what waits on GitHub and how its
runs ended.

SYNOPSIS
    python scripts/forge-status.py [slug | path] [--remote]

WHAT IT DOES
    Writes: nothing; with --remote git's record of each origin, by a
    fetch, the working tree untouched.

    First the global configuration file git actually reads, which
    /setup needs to know, and the registration of the merge driver ours
    in it: "ok", or the keys that are missing (the required keys of
    `forge-config.py --register`, its header) - an unregistered clone
    silently falls back to a conflict on the derived files (SOL.0740 of
    the forge solution design).

    Then, for the engine and each projects/<slug>, or with a slug or a
    path for that one repository only ('forge' means the engine and the
    forge's own project beside it, POS.1980): unsaved changes (or
    "clean"), the branch it is on, the last commit, and the origin - or
    "no origin" / "not under git", and a user.name or user.email set in
    the repository itself, which wins over the per-host stanza and
    which the forge never sets (POS.0950, SOL.0550). Exists so that
    even reading git state goes through the scripts.

    With --remote it also fetches each repository's origin and reports
    the branch against it: "up to date", "behind N", "ahead N" or
    "diverged (ahead N, behind M)"; "no upstream" where the origin was
    reached and has no such branch; and "unreachable", with git's own
    reason, where the origin could not be reached: a state is said only
    of an origin the script has just seen, and the script goes on to
    the next repository and ends green, a state reported being no
    failure of the report. The fetch changes nothing in the working
    tree; without the flag the script touches no network. The forge
    reports this state and offers; it never pulls or merges on its own
    (POS.1490 of the forge intent).

    For a repository on a branch other than main, --remote adds a "to
    main:" line under it: "ahead N, behind M", the commits the branch
    has that the origin's main lacks and those main has that the branch
    lacks, which is what a merge into main will meet; "could not be
    read", with git's own reason, where the origin's main was not
    reached. On main the line is left out. The merge itself stays
    git's.

    With --remote it also tries to read what waits on GitHub outside
    git, through gh: a "github:" line under the "remote:" line with the
    open pull requests, the open issues and the discussions nobody of
    the repository has answered, one line each; whatever keeps it from
    reading - no gh, an origin that is not GitHub, no login, no
    network - is one line saying so, and the script goes on (POS.1970,
    SOL.0910).

    Below it, where GitHub ran anything on the commit the origin's
    branch stands at, a "ci:" line says how it ended, passing, failing
    or running, a failed job with its workflow, the step it stopped at
    and what says why (forge_repos.github_ci, POS.2070); an open pull
    request's line ends with the state of its own. The waiting for a
    run that has just begun is forge-ci's.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH. `forge_repos.py` beside it. gh
    on PATH and logged in for the github: line; without it the line
    says so.

EXAMPLES
    python scripts/forge-status.py             # local state, no network
    python scripts/forge-status.py --remote    # the state against each origin as well
    python scripts/forge-status.py <slug>      # one project
    python scripts/forge-status.py /tmp/fixture-copy   # a project by its path
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402


def show_repo(name, path, remote=False):
    fr.say(f"== {name}", "cyan")
    if not fr.own_repo(path):
        print("   inside the engine's repository - its changes are the engine's" if fr.inside_engine(path)
              else "   not under git")
        print()
        return
    changes = fr.git_out(["status", "--short"], path)
    if changes:
        for line in changes.splitlines():
            print(f"   {line}")
    else:
        fr.say("   clean - nothing to save", "green")
    standing = fr.in_progress(path)
    if standing:
        n = len(fr.conflicted(path))
        fr.say(f"   {standing} in progress - {n} file(s) in conflict; the step of a conflict "
               f"(.claude/skills/save/SKILL.md), then forge-save", "yellow")
    branch = fr.git_out(["rev-parse", "--abbrev-ref", "HEAD"], path)
    print("   branch:      " + (branch or "none yet"))
    last = fr.git_out(["log", "-1", "--format=%h %s"], path)
    print("   last commit: " + (last or "none yet"))
    origin = fr.git_out(["remote", "get-url", "origin"], path)
    print("   origin:      " + (origin or "no origin"))
    name = fr.git_out(["config", "--local", "--get", "user.name"], path)
    email = fr.git_out(["config", "--local", "--get", "user.email"], path)
    if name or email:
        fr.say(f"   identity:    {name} <{email}> - set in this repository, "
               "wins over the per-host stanza", "yellow")
    if remote and origin:
        state = fr.remote_state(path)
        colour = "green" if state == "up to date" else "yellow"
        fr.say("   remote:      " + state, colour)
        to_main = fr.main_state(path)
        if to_main:
            print("   to main:     " + to_main)
        waiting = fr.github_waiting(path)
        fr.say("   github:      " + waiting[0],
               "yellow" if len(waiting) > 1 or waiting[0].startswith("could not") else "green")
        for line in waiting[1:]:
            print("                " + line)
        sha = fr.git_out(["rev-parse", "@{u}"], path)
        if sha and not waiting[0].startswith("could not"):
            word, lines = fr.github_ci(path, sha)
            if lines:
                fr.say("   ci:          " + lines[0], {"passing": "green", "failing": "red"}.get(word, "yellow"))
                for line in lines[1:]:
                    print("                " + line)
    print()


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("slug", nargs="?", help="one repository: a project's slug or the path of its directory ('forge' = the engine and the forge's own project beside it); bare = the engine and every project")
    ap.add_argument("--remote", action="store_true",
                    help="fetch each origin and report the branch against it")
    a = ap.parse_args(argv)
    fr.need_git()
    fr.need_engine_repo()
    # The global configuration file git actually reads; the first is
    # the global file itself, the rest the files it includes.
    files = fr.global_config_files()
    print("global git config: " + (", ".join(files) if files
                                   else "none yet - git creates ~/.gitconfig at its first write"))
    missing = fr.registration_state()
    if not missing:
        fr.say("registration:      ok - the merge driver ours and the settings it needs", "green")
    else:
        fr.say("registration:      missing " + ", ".join(missing) + " - run /setup", "yellow")
    print()
    if a.slug == "forge":
        for name, path in fr.forge_repos():
            show_repo(name, path, a.remote)
        return 0
    if a.slug:
        path = fr.project_path(a.slug)
        if not path.is_dir():
            fr.fail(f"Project '{a.slug}' not found ({path} does not exist).")
        show_repo(fr.project_file(path)["project"], path, a.remote)
        return 0
    show_repo("forge (engine)", fr.ENGINE_ROOT, a.remote)
    projects = fr.ENGINE_ROOT / "projects"
    if projects.is_dir():
        for d in sorted(p for p in projects.iterdir() if p.is_dir()):
            if not fr.inside_engine(d):  # a directory the engine tracks is the engine's
                show_repo(fr.repo_label(d), d, a.remote)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
