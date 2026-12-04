#!/usr/bin/env python3
"""
docs-state.py - compute the state of every page of the documentation
from the content of its inputs, and prepare the writers' tasks.

SYNOPSIS
    python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
    python scripts/docs-state.py <map> --previous <path>   # the map as last committed, for the planner

WHAT IT DOES
    Writes: the `- state:` lines of the map and the task files in
    <tmp-dir>, every *.md there removed first; with --previous only
    the file at <path>.

    Reads the documentation map (`docs_map.py` is its reader) and, for
    every entry, hashes the entry's text (its `state` line excepted)
    together with the content of every input the entry names: a whole
    file, or the part of a file named after `#` (a section by its
    heading, an item by its ID), hashed as that part, so that a change
    elsewhere in the file leaves the page as it is (POS.1450).
    The generator is hashed with the inputs: the writer's definition
    (`.claude/agents/docs-writer.md`) and the contract
    (`.claude/skills/docs-contract/SKILL.md`), with their whitespace
    normalised, so that a change of the rule a page is made by
    regenerates every page made by the old one and a re-wrap of the
    rule regenerates nothing; the planner's rules reach the pages
    through the entries it writes.
    The page that exists at the entry's path carries in its
    front-matter the hash it was made from, `inputs-hash`; the two are
    compared and the entry's `state` is set in the map:
        new         no page at the path
        regenerate  a page exists, its hash differs (an input or the
                    entry changed)
        keep        a page exists with the same hash
    A page under <docs-dir> that no entry names, and the page of an
    entry the planner marked `remove`, are listed as `remove` (the
    index `README.md` excepted); such an entry keeps its state and
    gets no task. The state is computed, never judged: a page whose
    inputs did not change is not regenerated.

    For every `new` or `regenerate` entry one task file is written to
    <tmp-dir>: the engine root, the page's path, the date, the version
    the page is made for (the owning project's intent beside the map),
    the hash the page is to carry, the entry verbatim and the links
    of the pages it links to, ready to copy. The task is a
    `docs-writer` agent's whole prompt
    (`.claude/skills/document/SKILL.md`, step 4).

    An input the map names and the disk does not have, a file or a
    part, is reported and hashed as missing; the page is regenerated
    and its writer will report the gap.

    With --previous <path> it does one other thing and stops: it
    writes the map as git last committed it to <path> and prints the
    path, or prints `none` where the map was never committed or the
    project is outside git; the previous map of a documentation run
    (SOL.0700).

WHAT IT NEEDS
    Python 3.8 or newer. `docs_map.py` beside it. Nothing else.

NOTES
    The map's `inputs` are relative to the target's root: the engine
    root when `target: engine`, else the owning project's directory.
    The script rewrites only the `- state:` line of each entry and
    leaves the rest of the map byte for byte.

EXAMPLES
    python scripts/docs-state.py projects/forge/docs-map.md docs --tasks tmp/docs-tasks
    python scripts/docs-state.py projects/<slug>/docs-map.md projects/<slug>/docs --tasks tmp/docs-tasks
"""

import datetime
import hashlib
import posixpath
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docs_map  # noqa: E402
import forge_tools as ft  # noqa: E402

STATE_RE = re.compile(r"^- state:\s*.*$")
HASH_RE = re.compile(r"^inputs-hash:\s*([0-9a-f]+)\s*$", re.M)


GENERATOR = (".claude/agents/docs-writer.md", ".claude/skills/docs-contract/SKILL.md")
ENGINE = Path(__file__).resolve().parent.parent


def _normalised(text):
    """The generator's text with its whitespace normalised: every run
    of whitespace, line breaks included, collapsed to one space, so that
    a re-wrap of the contract or the writer's definition regenerates
    nothing and a change of a sentence regenerates every page
    (SOL.0460, 2026-11-01)."""
    return " ".join(text.split())


def entry_hash(entry, root):
    h = hashlib.sha256()
    for line in entry["lines"]:
        if STATE_RE.match(line):
            continue
        h.update(line.encode("utf-8"))
        h.update(b"\n")
    for rel in GENERATOR:
        h.update(f"--- generator {rel}\n".encode("utf-8"))
        h.update(_normalised((ENGINE / rel).read_text(encoding="utf-8")).encode("utf-8"))
    missing = []
    for rel, part in docs_map.input_parts(entry):
        name = rel if part is None else f"{rel}#{part}"
        h.update(f"--- {name}\n".encode("utf-8"))
        text = docs_map.part_text(root, rel, part)
        if text is not None:
            h.update(text.encode("utf-8"))
        else:
            h.update(b"<missing>")
            missing.append(name)
    return h.hexdigest()[:16], missing


def page_hash(page_path):
    if not page_path.is_file():
        return None
    head = page_path.read_text(encoding="utf-8", errors="replace")[:2000]
    m = HASH_RE.search(head)
    return m.group(1) if m else ""


def set_state(lines, state):
    out, done = [], False
    for line in lines:
        if STATE_RE.match(line):
            out.append(f"- state: {state}")
            done = True
        else:
            out.append(line)
    if not done:
        out.append(f"- state: {state}")
    return out


def link_line(page, target, titles):
    """The link from one page to another as the writer copies it, its
    path computed here and not by the writer, who wrote it wrong
    (2026-11-29). A page the map has no title for is named by its path,
    said so and given no link, since no page stands there."""
    if not titles.get(target):
        return f"- `{target}`: (no title in the map)"
    return f"- [{titles[target]}]({posixpath.relpath(target, posixpath.dirname(page))})"


def task_text(entry, root, docs_dir, date, version, digest, titles):
    rel = entry["path"][len("docs/"):]
    page = (docs_dir / rel).resolve()
    body = "\n".join(entry["lines"]).rstrip() + "\n"
    linked = docs_map.linked_paths(entry)
    tl = "\n".join(link_line(entry["path"], p, titles) for p in linked) or "- none"
    return (
        f"Target root (input paths are relative to it): `{root}`.\n"
        f"Page to write: `{page}` (this is `{entry['path']}`; relative links are computed from that place).\n"
        f"Date: {date}.\n"
        f"Version the page is made for (the `version` of its front-matter): {version or 'none'}.\n"
        f"inputs-hash to carry in the front-matter, exactly: {digest}\n\n"
        f"Your entry from the map, verbatim:\n\n{body}\n"
        f"Links of the pages your entry links to, ready to copy, their paths computed from your page:\n\n{tl}\n\n"
        f"Write the page, then report in a few lines.\n"
    )


def previous_map(map_path, out):
    """Write the map as last committed to `out` through forge_repos
    (`git show HEAD:<map>`), the previous map of a documentation run
    now that the header carries no `previous` (SOL.0700): 0 and the
    path when there is one, 0 and 'none' when the map was never
    committed."""
    import forge_repos as fr
    map_path = map_path.resolve()
    proj = map_path.parent
    if fr.own_repo(proj):
        repo = proj
    elif proj == fr.ENGINE_ROOT or fr.inside_engine(proj):
        repo = fr.ENGINE_ROOT  # a directory the engine tracks is the engine's (POS.1980)
    else:  # a project outside git: the forge runs no git on it (POS.0550)
        print("none")
        return 0
    rel = map_path.relative_to(repo).as_posix()
    text = fr.git_out(["show", f"HEAD:{rel}"], repo)
    if not text:
        print("none")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8", newline="\n")
    print(out.as_posix())
    return 0


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("map")
    ap.add_argument("docs", nargs="?")
    ap.add_argument("--tasks", help="directory for the writers' task files")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--previous", metavar="PATH",
                    help="write the map as last committed to PATH and stop: the previous map of a run (SOL.0700)")
    a = ap.parse_args(argv)
    map_path = Path(a.map)
    if a.previous:
        return previous_map(map_path, Path(a.previous))
    if not a.docs or not a.tasks:
        ap.error("docs and --tasks are required unless --previous is given")
    text = map_path.read_text(encoding="utf-8")
    front, entries = docs_map.parse(text)
    if not entries:
        print("no entries found in the map", file=sys.stderr)
        return 1
    root = docs_map.target_root(map_path, front)
    docs_dir = Path(a.docs)
    tasks_dir = Path(a.tasks)
    tasks_dir.mkdir(parents=True, exist_ok=True)
    for old in tasks_dir.glob("*.md"):
        old.unlink()
    titles = {e["path"]: e["fields"].get("title", "").strip() for e in entries}
    version = docs_map.intent_version(map_path)

    counts = {"new": 0, "regenerate": 0, "keep": 0}
    all_missing = []
    marked = []  # pages of the entries the planner marked `remove`
    new_lines = text.splitlines()
    # rebuild the map text entry by entry, replacing only the state line
    for e in entries:
        if e["fields"].get("state", "").strip() == "remove":
            page = docs_dir / e["path"][len("docs/"):]
            if page.is_file():
                marked.append(page.as_posix())
            continue
        digest, missing = entry_hash(e, root)
        all_missing += [(e["path"], m) for m in missing]
        rel = e["path"][len("docs/"):]
        have = page_hash(docs_dir / rel)
        state = "new" if have is None else ("keep" if have == digest else "regenerate")
        counts[state] += 1
        if state != "keep":
            name = rel.replace("/", "-").replace(".md", "") + ".md"
            (tasks_dir / name).write_text(task_text(e, root, docs_dir, a.date, version, digest, titles),
                                          encoding="utf-8", newline="\n")
        # locate the entry's lines in the file and replace the state line
        start = new_lines.index(e["lines"][0])
        end = start + len(e["lines"])
        new_lines[start:end] = set_state(new_lines[start:end], state)
    map_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8", newline="\n")

    mapped = {e["path"] for e in entries}
    remove = sorted(set(marked) | {
        (docs_dir / p.relative_to(docs_dir)).as_posix()
        for p in docs_dir.rglob("*.md")
        if p.name != "README.md" and docs_map.is_page(docs_dir, p)
        and ("docs/" + p.relative_to(docs_dir).as_posix()) not in mapped
    })
    print(f"entries {len(entries)}: new {counts['new']}, regenerate {counts['regenerate']}, "
          f"keep {counts['keep']}; remove {len(remove)}; tasks written to {tasks_dir}")
    for r in remove:
        print(f"  remove: {r}")
    for page, m in all_missing:
        print(f"  missing input: {m} (named by {page})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
