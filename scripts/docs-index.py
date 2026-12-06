#!/usr/bin/env python3
"""
docs-index.py - derive the documentation index from the documentation
map.

SYNOPSIS
    python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]

WHAT IT DOES
    Writes: README.md of <docs-dir>, the index.

    Reads the documentation map a `docs-planner` run wrote (one entry
    per page; the reader of the map is `docs_map.py`) and writes
    `<docs-dir>/README.md`: one line per page, grouped by section in
    the order of the outline (start, use, about, extend, reference),
    each line the page's title linked to its relative path and the
    entry's `line` (the first sentence of its `says` where an entry
    has no `line`); before the sections, the reader paths of the map's
    `## Paths` section, each page a link; after the sections, a
    section Articles where `<docs-dir>/articles/` holds any: each
    file's title linked, and its first paragraph as its line
    (SOL.1040). Deterministic: the same map and the same articles
    give the same index. No model is involved.

    The index is a derivation of the map and never edited by hand:
    change the map (through the planner) and run this script again.

WHAT IT NEEDS
    Python 3.8 or newer. `docs_map.py` beside it. Nothing else.

NOTES
    The front-matter of the index names the map as its one input and
    carries the version of the owning project's intent (`10-intent.md`
    beside the map), which for the engine is its version; the opening
    says the same in words.
    The opening paragraph is fixed text of this script, the one place
    that owns it; the reading paths are the planner's, in the map
    (POS.1450, SOL.0460). Run by `/document`
    (`.claude/skills/document/SKILL.md`).

EXAMPLES
    python scripts/docs-index.py projects/forge/docs-map.md docs
    python scripts/docs-index.py projects/<slug>/docs-map.md projects/<slug>/docs
"""

import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docs_map  # noqa: E402
import forge_tools as ft  # noqa: E402

ORDER = docs_map.ORDER
HEADINGS = {
    "start": "Start",
    "use": "Use",
    "about": "About",
    "extend": "Extend",
    "reference": "Reference",
}
READERS = {"user": "the user", "extender": "the extender", "evaluator": "the evaluator"}


def first_sentence(text):
    text = text.strip()
    if not text:
        return ""
    # cut at the first full stop followed by a space or the end, outside backticks
    depth = 0
    for i, ch in enumerate(text):
        if ch == "`":
            depth ^= 1
        elif ch == "." and depth == 0 and (i + 1 == len(text) or text[i + 1] == " "):
            return text[: i + 1]
    return text


def render(front, entries, paths, map_rel, date, version, articles=()):
    out = []
    out.append("---")
    out.append(f"generated: {date}")
    if version:
        out.append(f"version: {version}")
    out.append("made: derived")
    out.append("inputs:")
    out.append(f"  - {map_rel}")
    out.append("---")
    out.append("")
    out.append("# Documentation")
    out.append("")
    out.append("This is the documentation of Forge of Thought: pages of one topic")
    out.append("each, generated from the engine as it stands, for three readers.")
    out.append("Every page stands on its own; start where your question is.")
    if version:
        out.append("")
        out.append(f"Generated on {date} for Forge of Thought at version {version}")
        out.append("(the version of the engine's intent; a release carries the same")
        out.append("number).")
    out.append("")
    titles = {e["path"]: (e["fields"].get("title") or e["name"].replace("-", " ").capitalize())
              for e in entries}
    if paths:
        out.append("## Where to start")
        out.append("")
        for reader, pages in paths:
            links = ", ".join(f"[{titles.get(pg, pg)}]({pg[len('docs/'):]})" for pg in pages)
            out.append(f"- **{READERS.get(reader, reader)}**: {links}.")
        out.append("")
    by_section = {}
    for e in entries:
        by_section.setdefault(e["section"], []).append(e)
    for sec in ORDER + [s for s in by_section if s not in ORDER]:
        if sec not in by_section:
            continue
        out.append(f"## {HEADINGS.get(sec, sec.capitalize())}")
        out.append("")
        for e in by_section[sec]:
            f = e["fields"]
            if f.get("state", "").strip() == "remove":
                continue
            title = f.get("title") or e["name"].replace("-", " ").capitalize()
            rel = e["path"][len("docs/"):]
            says = f.get("line", "").strip() or first_sentence(f.get("says", ""))
            line = f"- [{title}]({rel})"
            if says:
                line += f": {says}"
            out.append(line)
        out.append("")
    if articles:
        out.append("## Articles")
        out.append("")
        for rel, title, says in articles:
            line = f"- [{title}]({rel})"
            if says:
                line += f": {says}"
            out.append(line)
        out.append("")
    out.append("The map these pages are generated from, with every page's inputs,")
    out.append(f"is `{map_rel}`. This index is derived from it by")
    out.append("`scripts/docs-index.py` and never edited by hand.")
    out.append("")
    return "\n".join(out)


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("map", help="path of the documentation map")
    ap.add_argument("docs", help="documentation directory; README.md is written into it")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    map_path = Path(a.map)
    text = map_path.read_text(encoding="utf-8")
    front, entries = docs_map.parse(text)
    if not entries:
        print("no entries found in the map", file=sys.stderr)
        return 1
    docs = Path(a.docs)
    docs.mkdir(parents=True, exist_ok=True)
    map_rel = map_path.as_posix()
    out = render(front, entries, docs_map.reader_paths(text), map_rel, a.date,
                 docs_map.intent_version(map_path), docs_map.articles(docs))
    with open(docs / "README.md", "w", encoding="utf-8", newline="\n") as f:   # Path.write_text has no newline before 3.10
        f.write(out)
    print(f"{len(entries)} entries, index written to {docs / 'README.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
