"""
forge_shell.py - what the hooks on the Bash and the PowerShell tool
share (hook-git, hook-shell): a command of a shell split into its
simple commands, so that each is judged on its own and the reading
stands once. Not a command.

A command is split at the shell's separators (; && || | & and the
parentheses) into token lists, one per simple command. The body of a
heredoc is text and is cut out first. What runs inside `$( )` is
marked by SUBSTITUTED as its first token. A command the lexer cannot
read, an open quote among them, gives None, and the hook that asked
decides what an unreadable command means for it.
"""
import re
import shlex

SEPARATORS = {";", "&&", "||", "|", "|&", "&", "(", ")", "\n"}
SUBSTITUTED = "\x00$("  # the first token of a part that runs inside `$( )`


def split_parts(command):
    """The command as a list of token lists, one per simple command;
    None where the command cannot be read."""
    # heredoc bodies are text, not commands: cut them out first
    lines = command.split("\n")
    kept, i = [], 0
    while i < len(lines):
        line = lines[i]
        m = re.search(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1", line)
        kept.append(line)
        i += 1
        if m:
            delim = m.group(2)
            while i < len(lines) and lines[i].strip() != delim:
                i += 1
            i += 1  # the delimiter line
    text = "\n".join(kept)
    try:
        lex = shlex.shlex(text, posix=True, punctuation_chars=";|&()")
        lex.whitespace_split = True
        lex.commenters = ""
        tokens = list(lex)
    except ValueError:
        return None
    parts, cur = [], []
    for t in tokens:
        if t in SEPARATORS or (set(t) <= set(";|&()") and t):
            # `$(` is a substitution, not a subshell: what follows is
            # run inside another command and is marked so
            if t == "(" and cur and cur[-1].endswith("$"):
                cur[-1] = cur[-1][:-1]
                if cur[-1] == "":
                    cur.pop()
                if cur:
                    parts.append(cur)
                cur = [SUBSTITUTED]
                continue
            if cur:
                parts.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        parts.append(cur)
    # a newline inside a token is a separator shlex did not see
    out = []
    for p in parts:
        chunk = []
        for t in p:
            if t == "\n":
                if chunk:
                    out.append(chunk)
                chunk = []
            else:
                chunk.append(t)
        if chunk:
            out.append(chunk)
    return out
