# Logging in to a git server

How a user logs in to the server his repositories lie on, before the
first clone or save. Read when `/setup` reaches a git server, when a
clone of `/import-project` or a push of `/save` fails on the login,
and when gh says it is not logged in.

## What the forge does and what it leaves

The forge leads a login and never makes one. It reads and writes
nothing in `~/.ssh`, keeps no password, token or key, and none of
them is typed into the conversation. Claude says each step with the
exact command and the user runs it.

A command that asks questions, opens a browser or shows a one-time
code runs in a terminal of the user's own, outside the session, never
behind an exclamation mark in its prompt: the session shows no such
question. A command that only reports may be run there, behind the
exclamation mark.

The login and the identity are two things. The login is who the
server lets in; the identity is the name and the e-mail git signs a
commit with, written per server by
`python scripts/forge-config.py --identity` (its header). A clone
that worked says nothing of the identity.

The commands below are the vendors' own, as their documentation gave
them on 2026-12-29; where a server's page says otherwise today, the
page holds.

## GitHub

Through gh, GitHub's command line, which the forge also reads GitHub
with.

1. Is gh there and logged in: `python scripts/forge-config.py
   --account`. It names the account, or says in gh's words why it
   could not be read. No gh on PATH: the user installs it from
   GitHub's page of the CLI.
2. Not logged in: in his own terminal the user runs `gh auth login`
   and answers its questions, `GitHub.com`, `HTTPS`, and the login
   through the browser, where he types the one-time code the terminal
   shows.
3. Again `python scripts/forge-config.py --account`. Where the line
   of the credential helper says none, the user runs
   `gh auth setup-git`, which makes gh the helper git asks. A helper
   that is not gh, the Git Credential Manager of Git for Windows
   among them, is left: it asks for the login itself at the first
   push.
4. The identity, on the user's word: the account's name with GitHub's
   noreply address, `python scripts/forge-config.py --identity
   github.com --from-account`, or a name and an e-mail of his own in
   place of `--from-account`. The noreply address keeps his e-mail
   out of public commits and GitHub counts the commits as the
   account's.

## GitLab

On gitlab.com or a company's own host. Three ways; the user takes the
one his server's administrator names, else the first.

- **glab**, GitLab's command line: in his own terminal
  `glab auth login`, for a company host
  `glab auth login --hostname <host>`. It asks for the protocol and
  for a browser login or a token, and offers to become git's
  credential helper for the host.
- **A token over https**: the user makes a personal access token in
  GitLab with the right `write_repository` and gives it as the
  password when git asks at the first clone or push; with two-factor
  login on, the account's password is not taken. See Another server
  over https for where git keeps it.
- **SSH**: as A server over SSH below; GitLab's guide makes the key
  with `ssh-keygen -t ed25519 -C "<comment>"`, the public key goes
  under the avatar, Edit profile, Access, SSH keys, and the test is
  `ssh -T git@<host>`, answered with "Welcome to GitLab".

Then the identity: `python scripts/forge-config.py --identity <host>
<name> <email>`.

## Another server over https

An address that begins with `https://`.

1. Git asks for the name and the password, or a token where the
   server gives one, at the first clone or push, in the terminal or
   in a window of its own.
2. What it was told is kept by a credential helper. Which one git
   uses: `git config --get credential.helper`. Git for Windows comes
   with the Git Credential Manager; macOS has `osxkeychain`; on Linux
   `libsecret` where it is installed. With none, git asks every time:
   the user sets one, `git config --global credential.helper
   <helper>`. The helper `store` writes the password to disk
   unencrypted; the forge does not suggest it.
3. A first clone that asks runs in the user's own terminal, from the
   engine's root: `python scripts/forge-clone.py <address>`. Once the
   helper has the credential, the session clones and saves without a
   question.

Then the identity: `python scripts/forge-config.py --identity
<address> <name> <email>`.

## A server over SSH

An address such as `git@<host>:<path>`, `ssh://<host>/<path>` or
`<alias>:<path>`: a company server, a server at home, GitHub or
GitLab with a key. Everything here happens in the user's own
terminal and in his own `~/.ssh`.

1. **A key.** One he already has for this server serves. A new one:
   `ssh-keygen` with the type the server's own guide names; GitHub's
   shows `ssh-keygen -t ecdsa -b 384 -C "<comment>"`, GitLab's
   `ssh-keygen -t ed25519 -C "<comment>"`. For a server with no guide
   of its own, `ssh-keygen -t ed25519`. Enter accepts the default
   file; a passphrase is the user's choice.
2. **The public key to the server.** The file ending in `.pub`, never
   the other one. GitHub and GitLab take it on a page of the account's
   settings. On a server the user logs in to himself, it is one line
   added to `~/.ssh/authorized_keys` of the account there;
   `ssh-copy-id <user>@<host>` does that where it is installed.
3. **A name for the server**, where the address needs a user, a port
   or a key of its own: a block in `~/.ssh/config`, written by the
   user:

   ```
   Host <alias>
       HostName <the server's real name or address>
       User <the account on the server>
       IdentityFile ~/.ssh/<the key>
   ```

   The repository is then cloned as `<alias>:<path>`. Git keeps that
   address as written, so the identity is written for the same
   spelling (below).
4. **The test.** `ssh -T <alias>` or `ssh -T git@<host>`. The first
   connection asks whether to trust the server; the user compares the
   fingerprint with what the server's owner published and answers.
   GitHub answers "Hi <login>! You've successfully authenticated";
   a plain server may only close the connection without an error.
5. Where the key has a passphrase, an agent keeps it for the session
   of the system: `ssh-add <the key>`; how the agent is started is
   the system's.

Then the identity, with the address as the repository is cloned:
`python scripts/forge-config.py --identity <alias>:<path> <name>
<email>`.

## When it still fails

Claude relays git's or gh's own words and names the section above
that fits the address; he does not guess at the user's keys or
configuration, which he cannot read. `ssh -vT <host>` in the user's
terminal says which key was offered and what the server answered.
