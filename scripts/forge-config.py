#!/usr/bin/env python3
"""
forge-config.py - show or set the global git configuration the forge
needs, through git alone: the registration of the merge driver ours,
the guard against a guessed identity, and the identity per git server.

SYNOPSIS
    python scripts/forge-config.py
    python scripts/forge-config.py --register [--zdiff3]
    python scripts/forge-config.py --guard [--unset-identity]
    python scripts/forge-config.py --identity <host | address> <name> <email> [--replace]
    python scripts/forge-config.py --identity github.com --from-account [--replace]
    python scripts/forge-config.py --account

WHAT IT DOES
    Writes: the user's global git configuration and, with --identity,
    the identity file beside it. Nothing when run bare or with
    --account.

    The one door of the forge to the user's global git configuration
    (SOL.0150, SOL.0740 of the forge solution
    design). Every read and every write goes through
    `git config --global`, so it lands in the file git itself reads,
    wherever that lies: the forge names no path to it, because git
    decides it (HOME, HOMEDRIVE and HOMEPATH, GIT_CONFIG_GLOBAL) and
    it may differ from place to place - a network home at work, the
    local profile at home. On such a machine the configuration is made
    once in each place; forge-status says where it is missing.

    A key that already carries the value asked is reported and left;
    a key that carries another value is reported and left as well,
    never overwritten, unless --replace is given for an identity.
    Values are compared as git stores them, so a name differing in a
    diacritic differs.

    Bare: what is there - the file git reads, the registration of the
    merge driver ours, the guard, a global identity and the identity
    stanzas. Changes nothing.

    --register: the merge driver ours and the settings it needs, once per
    place (SOL.0740): merge.ours.driver true, merge.renormalize true,
    rebase.backend merge (the apply backend ignores drivers) and
    rerere.enabled true, a convenience. --zdiff3 adds
    merge.conflictStyle zdiff3. They hold for every repository the
    configuration serves.

    --guard: user.useConfigOnly true (why:
    .claude/skills/setup/SKILL.md).
    It bites only once no global user.name or user.email is left;
    --unset-identity removes them.

    --register, --guard and --identity may stand in one call; each
    only adds. What removes or rewrites, --unset-identity and
    --replace, is asked for by its own flag.

    --identity <host | address> <name> <email>: the identity of one
    git server. Git compares a stanza's pattern with the address of a
    remote exactly as the repository carries it: it resolves no host
    alias of the SSH configuration and rewrites nothing. So the
    server is given as a host (`example.com`) or as the address of a
    repository on it, as it is cloned. Written are the two stanzas of
    the host, includeIf "hasconfig:remote.*.url:https://<host>/**"
    and includeIf "hasconfig:remote.*.url:git@<host>:*/**", and,
    where the address given fits neither, a third in the address's
    own shape, covering the whole server as the address writes it:

        <scheme>://<authority>/**     ssh://box/srv/git/idea.git,
                                      ssh://git@box:2222/idea.git
        [<user>@]<host>:/**           box:/volume1/git/idea.git
        [<user>@]<host>:*/**          box:team/idea.git
        [<user>@]<host>:*             box:idea.git

    Each with path = .gitconfig-<host>, a path relative to the global
    file, so the identity file always lies beside the file that
    includes it; then that file, with [user] name and email, written
    by `git config --file` where it is missing. A stanza that carries
    another path, an absolute one among them, and an identity file
    that carries another name or e-mail are reported and left;
    --replace rewrites them. A directory on this machine is no server
    and is refused: such a repository takes an identity set in itself.

    --from-account, with --identity github.com: the name and the
    e-mail are read from the account gh is logged in to instead of
    being given, the name of the account, its login where it has
    none, and GitHub's noreply address of the account,
    `<number>+<login>@users.noreply.github.com`, which GitHub counts
    as the account's own; no address is carried in the command.

    --account: what gh says of the account it is logged in to on
    github.com, the login, the name and the noreply address, or gh's
    own words where it could not be read; and the credential helper
    git would ask for https://github.com, as git resolves it. Changes
    nothing; how to log in: .claude/reference/git-login.md.

WHAT IT NEEDS
    Python 3.8 or newer; git 2.36 or newer on PATH (hasconfig in
    includeIf). `forge_repos.py` and `forge_tools.py` beside it. gh
    on PATH and logged in for --account and --from-account.

EXAMPLES
    python scripts/forge-config.py
    python scripts/forge-config.py --guard --register --zdiff3
    python scripts/forge-config.py --guard --unset-identity
    python scripts/forge-config.py --identity example.com "Jane Doe" jane@example.com
    python scripts/forge-config.py --identity box:/volume1/git/idea.git "Jane Doe" jane@example.com
    python scripts/forge-config.py --identity github.com --from-account
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402

ROOT = fr.ENGINE_ROOT

_URL = re.compile(r"^([A-Za-z][A-Za-z0-9+.-]*)://([^/\s]*)(?:/.*)?$")
_SCP = re.compile(r"^((?:[^@/:\s]+@)?([^@/:\s]+)):(\S+)$")
_HOST = re.compile(r"^[A-Za-z0-9._-]+$")


def get(key, *scope):
    return fr.git_out(["config", *(scope or ("--global",)), "--get", key], ROOT)


def put(key, value, *scope):
    fr.git(["config", *(scope or ("--global",)), key, value], ROOT, check=True)


def ensure(key, value, replace=False, *scope):
    """Write `key` unless it already carries a value; say what was done."""
    current = get(key, *scope)
    if current == value:
        print(f"   {key} = {value} - already there, left")
    elif current and not replace:
        fr.say(f"   {key} = {current} - carries another value than {value}, left", "yellow")
    else:
        put(key, value, *scope)
        word = f"replaced {current} with" if current else "written"
        fr.say(f"   {key} = {value} - {word}", "green")


def server(text):
    """The git server a host or a repository's address names, as
    (host, patterns): the host, and the patterns of the stanzas to
    write, the two of the host first and then, where the address fits
    neither, one in the address's own shape. None where the text names
    no server (a directory of this machine, a drive)."""
    text = text.strip()
    own = None
    m = _URL.match(text)
    if m:
        scheme, authority = m.group(1), m.group(2)
        if scheme.lower() == "file" or not authority:
            return None
        host = re.sub(r":\d+$", "", authority.rsplit("@", 1)[-1])
        own = f"{scheme}://{authority}/**"
    else:
        m = _SCP.match(text)
        if m and len(m.group(2)) > 1:      # one letter before the colon is a drive
            host, prefix, path = m.group(2), m.group(1) + ":", m.group(3)
            own = prefix + ("/**" if path.startswith("/") else "*/**" if "/" in path else "*")
        elif _HOST.match(text):
            host = text
        else:
            return None
    patterns = [f"https://{host}/**", f"git@{host}:*/**"]
    if own and own not in patterns:
        patterns.append(own)
    return host, patterns


def stanza_key(pattern):
    return f"includeIf.hasconfig:remote.*.url:{pattern}.path"


def show():
    files = fr.global_config_files()
    print("global git config: " + (files[0] if files
                                   else "none yet - git creates it at its first write"))
    missing = fr.registration_state()
    if not missing:
        fr.say("registration:      ok", "green")
    else:
        fr.say("registration:      missing " + ", ".join(missing) + " - --register", "yellow")
    guard = get("user.useConfigOnly")
    fr.say("guard:             " + ("user.useConfigOnly = true" if guard == "true"
                                    else "missing - --guard"),
           "green" if guard == "true" else "yellow")
    name, email = get("user.name"), get("user.email")
    if name or email:
        fr.say(f"global identity:   {name} <{email}> - the guard does not bite while it stands",
               "yellow")
    listing = fr.git_out(["config", "--global", "--get-regexp", r"^includeif\..*\.path$"], ROOT)
    for line in listing.splitlines():
        key, _, path = line.partition(" ")
        relative = not (Path(path).is_absolute() or path.startswith("~") or ":" in path[:3])
        print(f"identity stanza:   {key} -> {path}"
              + ("" if relative else "  (not relative to the global file)"))
    if not listing:
        print("identity stanza:   none")


def account():
    found, said = fr.github_account(ROOT)
    if said:
        fr.say(f"github account:    not read: {said}", "yellow")
    else:
        print(f"github account:    {found['login']}"
              + (f" ({found['name']})" if found["name"] else " (no name set)"))
        print(f"noreply address:   {found['noreply']}")
    helper = fr.git_out(["config", "--get-urlmatch", "credential.helper", "https://github.com"], ROOT)
    if not helper:
        fr.say("credential helper: none for https://github.com - over https git asks at every "
               "push; `gh auth setup-git` makes gh the helper", "yellow")
    elif "gh" in helper and "git-credential" in helper:
        fr.say(f"credential helper: {helper} - git takes the credential for "
               "https://github.com from gh", "green")
    else:
        print(f"credential helper: {helper} - not gh; left as it is")


def register(zdiff3):
    print("registration of the merge driver ours (SOL.0740):")
    for key, value in fr.REGISTRATION:
        ensure(key, value)
    ensure("rerere.enabled", "true")
    if zdiff3:
        ensure("merge.conflictStyle", "zdiff3")


def guard(unset_identity):
    print("the guard:")
    ensure("user.useConfigOnly", "true")
    for key in ("user.name", "user.email"):
        value = get(key)
        if not value:
            continue
        if unset_identity:
            fr.git(["config", "--global", "--unset-all", key], ROOT, check=True)
            fr.say(f"   {key} = {value} - removed", "green")
        else:
            fr.say(f"   {key} = {value} - the guard does not bite while it stands; "
                   "--unset-identity removes it", "yellow")


def identity(target, name, email, replace):
    found = server(target)
    if not found:
        fr.fail(f"'{target}' is neither a host nor the address of a repository on a server. "
                "A repository in a directory of this machine has no server to take an identity "
                "by; set one in the repository itself.")
    host, patterns = found
    print(f"identity for {host}:")
    include = ".gitconfig-" + re.sub(r"[^A-Za-z0-9._-]", "-", host)
    for pattern in patterns:
        ensure(stanza_key(pattern), include, replace)
    files = fr.global_config_files()
    if not files:
        fr.fail("git reports no global configuration file after the write.")
    target_file = Path(files[0]).parent / include
    scope = ("--file", str(target_file))
    ensure("user.name", name, replace, *scope)
    ensure("user.email", email, replace, *scope)
    print(f"   identity file: {target_file}")


def from_account(target):
    found = server(target)
    if not found or found[0] != "github.com":
        fr.fail("--from-account reads the account gh is logged in to on github.com; "
                "for another server give the name and the e-mail.")
    acc, said = fr.github_account(ROOT)
    if said:
        fr.fail(f"The account could not be read: {said}. "
                "How to log in: .claude/reference/git-login.md")
    return acc["name"] or acc["login"], acc["noreply"]


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("--register", action="store_true",
                    help="the merge driver ours and the settings it needs")
    ap.add_argument("--zdiff3", action="store_true",
                    help="with --register: merge.conflictStyle zdiff3")
    ap.add_argument("--guard", action="store_true", help="user.useConfigOnly true")
    ap.add_argument("--unset-identity", action="store_true",
                    help="with --guard: remove a global user.name and user.email")
    ap.add_argument("--identity", nargs="+", metavar="SERVER [NAME EMAIL]",
                    help="the includeIf stanzas of one git server, a host or the address of "
                         "a repository on it, and its identity file")
    ap.add_argument("--from-account", action="store_true",
                    help="with --identity github.com: the name and GitHub's noreply address "
                         "of the account gh is logged in to")
    ap.add_argument("--replace", action="store_true",
                    help="with --identity: rewrite a stanza or an identity that differs")
    ap.add_argument("--account", action="store_true",
                    help="what gh says of the account it is logged in to, and git's "
                         "credential helper for https://github.com")
    a = ap.parse_args(argv)
    fr.need_git()
    if a.zdiff3 and not a.register:
        ap.error("--zdiff3 goes with --register")
    if a.unset_identity and not a.guard:
        ap.error("--unset-identity goes with --guard")
    if a.replace and not a.identity:
        ap.error("--replace goes with --identity")
    if a.from_account and not a.identity:
        ap.error("--from-account goes with --identity")
    if a.identity and len(a.identity) != (1 if a.from_account else 3):
        ap.error("--identity takes <host | address> <name> <email>, "
                 "or <host | address> alone with --from-account")
    if a.account:
        account()
        if not (a.register or a.guard or a.identity):
            return 0
        print()
    if not (a.register or a.guard or a.identity):
        show()
        return 0
    if a.register:
        register(a.zdiff3)
    if a.guard:
        guard(a.unset_identity)
    if a.identity:
        name, email = from_account(a.identity[0]) if a.from_account else a.identity[1:]
        identity(a.identity[0], name, email, a.replace)
    print()
    show()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
