"""
forge-config.py: the identity per git server, the guard and the
registration, on a global git configuration of the test's own
(`git_env`: GIT_CONFIG_GLOBAL names an empty file in a temporary
directory, so nothing of the user's is read or written).

What is proved is git's own answer: after `--identity`, a throwaway
repository whose origin carries an address of that server resolves the
identity, and one on another server resolves none. Git matches a
stanza's pattern with the address as written (THR.1150), so every
shape of address the script writes a pattern for has its row here.
"""
import os
import subprocess

import pytest

from conftest import git

NAME, EMAIL = "Jane Doe", "jane@example.invalid"


def resolved(tmp_path, env, url, key="user.email"):
    """What git resolves for `key` in a fresh repository whose origin
    is `url`; empty where it resolves nothing."""
    repo = tmp_path / "throwaway"
    if not repo.exists():
        repo.mkdir()
        git(["init", "-q", "-b", "main"], repo, env)
        git(["remote", "add", "origin", url], repo, env)
    else:
        git(["remote", "set-url", "origin", url], repo, env)
    r = subprocess.run(["git", "config", "--get", key], cwd=str(repo), capture_output=True,
                       text=True, encoding="utf-8", env={**os.environ, **env})
    return r.stdout.strip()


# (what --identity is given, an address of a repository on that server)
SERVED = [
    ("example.com", "https://example.com/team/idea.git"),
    ("example.com", "git@example.com:team/idea.git"),
    ("example.com", "git@example.com:team/sub/idea.git"),
    ("https://example.com/team/idea.git", "git@example.com:other/thing.git"),
    ("git@example.com:team/idea.git", "https://example.com/other/thing.git"),
    ("box:/volume1/git/idea.git", "box:/volume1/git/idea.git"),
    ("box:/volume1/git/idea.git", "box:/srv/other/deep/thing.git"),
    ("box:team/idea.git", "box:team/idea.git"),
    ("box:team/idea.git", "box:other/sub/thing.git"),
    ("box:idea.git", "box:thing.git"),
    ("me@box:/srv/idea.git", "me@box:/srv/thing.git"),
    ("ssh://box/volume1/git/idea.git", "ssh://box/srv/thing.git"),
    ("ssh://git@box:2222/srv/idea.git", "ssh://git@box:2222/other/thing.git"),
    ("http://box/git/idea.git", "http://box/other/thing.git"),
]


@pytest.mark.parametrize("given, url", SERVED)
def test_identity_resolved_for_an_address_of_the_server(run_script, git_env, tmp_path, given, url):
    r = run_script("forge-config", "--identity", given, NAME, EMAIL, env=git_env)
    assert r.returncode == 0, r.stdout + r.stderr
    assert resolved(tmp_path, git_env, url) == EMAIL
    assert resolved(tmp_path, git_env, url, "user.name") == NAME


# (what --identity is given, an address it must not serve)
NOT_SERVED = [
    ("example.com", "https://other.example/team/idea.git"),
    ("example.com", "git@other.example:team/idea.git"),
    ("box:/volume1/git/idea.git", "crate:/volume1/git/idea.git"),
    ("box:/volume1/git/idea.git", "ssh://box/volume1/git/idea.git"),   # another shape: as written
    ("ssh://box/srv/idea.git", "ssh://git@box/srv/idea.git"),          # another authority: as written
]


@pytest.mark.parametrize("given, url", NOT_SERVED)
def test_identity_not_resolved_for_another_server(run_script, git_env, tmp_path, given, url):
    r = run_script("forge-config", "--identity", given, NAME, EMAIL, env=git_env)
    assert r.returncode == 0, r.stdout + r.stderr
    assert resolved(tmp_path, git_env, url) == ""


def test_a_host_gets_the_two_stanzas_and_no_third(load_script):
    fc = load_script("forge-config")
    assert fc.server("example.com") == ("example.com",
                                        ["https://example.com/**", "git@example.com:*/**"])
    assert fc.server("https://example.com/team/idea.git") == fc.server("example.com")
    assert fc.server("git@example.com:team/idea.git") == fc.server("example.com")


@pytest.mark.parametrize("given, host, third", [
    ("box:/volume1/git/idea.git", "box", "box:/**"),
    ("box:team/idea.git", "box", "box:*/**"),
    ("box:idea.git", "box", "box:*"),
    ("me@box:/srv/idea.git", "box", "me@box:/**"),
    ("ssh://box/srv/idea.git", "box", "ssh://box/**"),
    ("ssh://git@box:2222/srv/idea.git", "box", "ssh://git@box:2222/**"),
])
def test_an_address_that_fits_neither_gets_a_third_in_its_own_shape(load_script, given, host, third):
    fc = load_script("forge-config")
    assert fc.server(given) == (host, [f"https://{host}/**", f"git@{host}:*/**", third])


@pytest.mark.parametrize("given", ["C:/work/idea", "C:\\work\\idea", "/srv/git/idea.git",
                                   "../idea", "file:///srv/git/idea.git", "two words"])
def test_a_directory_is_no_server_and_is_refused(run_script, git_env, given):
    r = run_script("forge-config", "--identity", given, NAME, EMAIL, env=git_env)
    assert r.returncode == 1
    assert "neither a host nor the address" in r.stdout
    assert git(["config", "--global", "--list"], ".", git_env) == ""


def test_an_identity_that_differs_is_left_and_replaced_only_on_the_flag(run_script, git_env, tmp_path):
    url = "https://example.com/team/idea.git"
    run_script("forge-config", "--identity", "example.com", NAME, EMAIL, env=git_env)
    r = run_script("forge-config", "--identity", "example.com", NAME, "other@example.invalid",
                   env=git_env)
    assert "carries another value" in r.stdout
    assert resolved(tmp_path, git_env, url) == EMAIL
    run_script("forge-config", "--identity", "example.com", NAME, "other@example.invalid",
               "--replace", env=git_env)
    assert resolved(tmp_path, git_env, url) == "other@example.invalid"


def test_the_identity_file_lies_beside_the_global_file(run_script, git_env):
    run_script("forge-config", "--identity", "box:/volume1/git/idea.git", NAME, EMAIL, env=git_env)
    beside = os.path.join(os.path.dirname(git_env["GIT_CONFIG_GLOBAL"]), ".gitconfig-box")
    assert os.path.isfile(beside)
    assert git(["config", "--global", "--get",
                "includeIf.hasconfig:remote.*.url:box:/**.path"], ".", git_env) == ".gitconfig-box"


def test_guard_registration_and_zdiff3_in_one_call(run_script, git_env):
    r = run_script("forge-config", "--guard", "--register", "--zdiff3", env=git_env)
    assert r.returncode == 0, r.stdout + r.stderr
    for key, value in (("user.useConfigOnly", "true"), ("merge.ours.driver", "true"),
                       ("merge.renormalize", "true"), ("rebase.backend", "merge"),
                       ("rerere.enabled", "true"), ("merge.conflictStyle", "zdiff3")):
        assert git(["config", "--global", "--get", key], ".", git_env) == value


def test_the_guard_leaves_a_global_identity_unless_told(run_script, git_env):
    git(["config", "--global", "user.name", NAME], ".", git_env)
    r = run_script("forge-config", "--guard", env=git_env)
    assert "does not bite while it stands" in r.stdout
    assert git(["config", "--global", "--get", "user.name"], ".", git_env) == NAME
    run_script("forge-config", "--guard", "--unset-identity", env=git_env)
    assert git(["config", "--global", "--list"], ".", git_env) == "user.useconfigonly=true"


def test_bare_changes_nothing(run_script, git_env):
    r = run_script("forge-config", env=git_env)
    assert r.returncode == 0
    assert "identity stanza:   none" in r.stdout
    assert git(["config", "--global", "--list"], ".", git_env) == ""


def test_from_account_takes_the_name_and_the_noreply_address(load_script, git_env, tmp_path,
                                                             monkeypatch):
    fc = load_script("forge-config")
    for key, value in git_env.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(fc.fr, "github_account", lambda cwd: (
        {"login": "jdoe", "name": "", "noreply": "42+jdoe@users.noreply.github.com"}, None))
    assert fc.main(["--identity", "github.com", "--from-account"]) == 0
    url = "https://github.com/jdoe/idea.git"
    assert resolved(tmp_path, git_env, url) == "42+jdoe@users.noreply.github.com"
    assert resolved(tmp_path, git_env, url, "user.name") == "jdoe"     # no name set: the login


def test_from_account_refuses_another_server_and_a_missing_login(load_script, git_env, monkeypatch):
    fc = load_script("forge-config")
    for key, value in git_env.items():
        monkeypatch.setenv(key, value)
    with pytest.raises(SystemExit):
        fc.main(["--identity", "example.com", "--from-account"])
    monkeypatch.setattr(fc.fr, "github_account", lambda cwd: (None, "gh not on PATH"))
    with pytest.raises(SystemExit):
        fc.main(["--identity", "github.com", "--from-account"])
    assert git(["config", "--global", "--list"], ".", git_env) == ""


def test_the_noreply_address_is_composed_from_number_and_login(monkeypatch):
    import forge_repos as fr
    monkeypatch.setattr(fr, "gh_graphql", lambda query, variables, cwd: (
        {"data": {"viewer": {"login": "jdoe", "name": "Jane Doe", "databaseId": 42}}}, None))
    assert fr.github_account(".") == (
        {"login": "jdoe", "name": "Jane Doe", "noreply": "42+jdoe@users.noreply.github.com"}, None)
    monkeypatch.setattr(fr, "gh_graphql", lambda query, variables, cwd: (None, "no login"))
    assert fr.github_account(".") == (None, "no login")
