#!/usr/bin/env python3
"""
forge-clone.py - bring an existing project into the Forge - clone its
repository into projects/, or list the repositories the GitHub account
reaches.

SYNOPSIS
    python scripts/forge-clone.py <url>
    python scripts/forge-clone.py --list
    python scripts/forge-clone.py --forge

WHAT IT DOES
    Writes: a new directory under projects/, the clone of the
    repository. Nothing with --list.

    Clones the repository at the given URL into
    projects/<repository name> - the directory name falls out of the
    URL, and an existing directory is never overwritten. The commit
    identity is git's (POS.0950); the script sets none
    and carries no identity and no URL. Afterwards it reports facts:
    the last commit, the origin, the commit identity git resolves for
    the fresh clone, whether the account may write, and the project
    file (templates/project.md): its kind and language, or what a
    project without the file is, as the template says; a project with
    neither file nor ledger was not scaffolded by the forge, a fact,
    not a defect.

    Where git resolves no identity the line says so and names the
    call that writes one for the server of this origin
    (forge-config.py --identity, its header); /import-project asks
    for it.

    may write: of a repository on GitHub, what GitHub says the account
    gh is logged in to may do there (forge_repos.github_permission):
    yes or no with GitHub's own word, or why it could not be read.
    The account of gh and the login git cloned with may differ, over
    SSH above all; the line says whose right it is. Of a repository
    on another server nothing is known before the first save, and the
    line says that.

    A clone that fails is said with git's own words above it and the
    page that leads a login, .claude/reference/git-login.md; nothing
    is left behind by the script.

    --list: the repositories the account gh is logged in to reaches,
    its own, those it collaborates on and those of its organisations
    (forge_repos.github_repositories), the hundred pushed to last,
    the most recent first: the day of the last push, the right, public
    or private, the address GitHub gives, and "here" where
    projects/<name> exists already; a last line says how many are not
    listed. Whatever keeps gh from answering is one line in its own
    words, exit 1.

    --forge: the forge's own project, cloned into projects/forge. Its
    repository is named `forge` and lies beside the engine's, on the
    same server under the same account (POS.1980), so its address is
    the engine's origin with the last name replaced; the script
    carries none. For whoever develops the forge; no user needs it.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH. `forge_repos.py` beside it. gh
    on PATH and logged in for --list and for the may write line of a
    repository on GitHub; without it the line says so.

EXAMPLES
    python scripts/forge-clone.py https://example.com/team/my-idea.git
    python scripts/forge-clone.py git@example.com:team/my-idea.git
    python scripts/forge-clone.py --list
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402


def listing():
    repos, total, said = fr.github_repositories(fr.ENGINE_ROOT)
    if said:
        fr.fail(f"The repositories could not be read: {said}. "
                "How to log in: .claude/reference/git-login.md")
    if not repos:
        print("The account reaches no repository.")
        return 0
    width = max(len(r["nameWithOwner"]) for r in repos)
    for r in repos:
        name = r["nameWithOwner"].split("/")[-1]
        here = "  here" if fr.project_path(name).exists() else ""
        print(f"{r['nameWithOwner']:<{width}}  {(r.get('pushedAt') or '')[:10] or 'never pushed':<12}  "
              f"{(r.get('viewerPermission') or '-'):<8}  "
              f"{'private' if r.get('isPrivate') else 'public':<7}  {r['url']}{here}")
    if total > len(repos):
        print(f"... and {total - len(repos)} pushed to earlier, not listed; "
              "give the address of one of those.")
    return 0


def forge_address():
    origin = fr.git_out(["remote", "get-url", "origin"], fr.ENGINE_ROOT)
    m = re.match(r"^(.*[/:])[^/:]+?(\.git)?/?$", origin)
    if not m:
        fr.fail("The engine has no origin to read the address of the forge's own project "
                "from; give the address itself.")
    return m.group(1) + "forge" + (m.group(2) or "")


def may_write(target):
    owner, name, _ = fr.github_origin(target)
    if not owner:
        return "not known before the first save - the origin is not on GitHub"
    word, said = fr.github_permission(owner, name, target)
    if said:
        return f"not read: {said}"
    whose = "of the account gh is logged in to"
    if word in fr.WRITING:
        return f"yes - GitHub says {word} {whose}"
    return f"no - GitHub says {word or 'no right'} {whose}; a save will stop at the push"


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("url", nargs="?", help="the repository to clone")
    ap.add_argument("--list", action="store_true",
                    help="list the repositories the GitHub account reaches; clones nothing")
    ap.add_argument("--forge", action="store_true",
                    help="clone the forge's own project, its address read from the engine's origin")
    a = ap.parse_args(argv)
    if sum(map(bool, (a.url, a.list, a.forge))) != 1:
        ap.error("give one of: <url>, --list, --forge")
    fr.need_git()
    if a.list:
        return listing()
    url = forge_address() if a.forge else a.url
    name = re.split(r"[/\\:]", url.rstrip("/\\"))[-1]
    name = re.sub(r"\.git$", "", name)
    if not name:
        fr.fail(f"Cannot derive a repository name from '{url}'.")
    target = fr.project_path(name)
    if target.exists():
        fr.fail(f"projects/{name} already exists - never overwritten. Rename or remove it first.")
    if fr.git(["clone", url, str(target)], fr.ENGINE_ROOT, capture=False).returncode != 0:
        fr.fail(f"Clone of {url} failed; git's own words are above. Where it could not log in: "
                ".claude/reference/git-login.md")
    origin = fr.git_out(["remote", "get-url", "origin"], target)
    last = fr.git_out(["log", "-1", "--format=%h %ad %s", "--date=short"], target)
    print()
    fr.say(f"Cloned into projects/{name}", "green")
    print(f"  origin:      {origin}")
    print(f"  last commit: {last}")
    id_name = fr.git_out(["config", "user.name"], target)
    id_email = fr.git_out(["config", "user.email"], target)
    if id_name and id_email:
        print(f"  identity:    {id_name} <{id_email}> (from your git configuration)")
    else:
        print("  identity:    none - git resolves no user.name/user.email for this repository; "
              "forge-save commits nothing until it does. /import-project asks for one, or: "
              f"python scripts/forge-config.py --identity {origin} <name> <email>")
    print(f"  may write:   {may_write(target)}")
    info = fr.project_file(target)
    if info["shape"] == "current":
        print(f"  project:     kind {info['kind']}, language {info['language']}"
              + (", fixture" if info["fixture"] else ""))
    elif info["shape"] == "before the migration":
        print(f"  project:     shape before the migration - kind {info['kind']}, language {info['language']} "
              "from the ledger's header; run /migrate")
    else:
        print("  project:     no project file - not scaffolded by the forge (a fact, not a defect)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
