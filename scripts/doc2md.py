#!/usr/bin/env python3
"""
doc2md.py - convert documents (Word, PowerPoint, PDF, Excel and more)
or a web page by its address to Markdown, through markitdown.

SYNOPSIS
    python scripts/doc2md.py <input> [<input> ...] [-o <dir>] [--suffix <text>]
        [--name <name>] [--recurse] [--force] [--as-list]
        [--markitdown-path <exe>] [--dry-run] [--list-tools]

WHAT IT DOES
    Writes: <name>.md beside each document, or in the directory of -o;
    a web page it downloads, into the engine's tmp/. Nothing with
    --dry-run or --list-tools.

    Accepts three input notations, which can be mixed and repeated:
      1) a single file name   doc2md.py report.docx
      2) glob / star notation doc2md.py "*.pdf" "docs/**/*.pptx"
      3) a list file          doc2md.py files.txt
         (plain text, one path or glob per line; '#' or ';' starts a
          comment; relative paths are resolved against the list
          file's own directory)
      +) a directory          doc2md.py docs --recurse
      +) a web address        doc2md.py https://example.org/article/ --name article
         (http or https; that one page is downloaded into the
          engine's tmp/ and converted like a file; no link on it is
          followed; --name gives the downloaded file, and so the
          .md, its name, for a single address only; without it the
          name is the last part of the address)

    Each document becomes <name>.md next to it, or in the directory
    -o names; an existing .md is skipped unless --force; --suffix
    inserts text before the .md extension (--suffix .text gives
    report.text.md); a name collision within one run gets _1, _2 ...
    --dry-run lists what would be converted and writes nothing;
    --list-tools checks that markitdown is reachable and exits.

    Handled extensions: .pdf .docx .docm .pptx .pptm .xlsx .xlsm .xls
    .epub .html .htm .csv .json .xml .msg. Legacy binary .doc .ppt
    .rtf .odt .odp .ods are reported as unsupported - resave them as
    .docx/.pptx/.xlsx first.

WHAT IT NEEDS
    Python 3.8 or newer. Conversion is done exclusively by markitdown
    (MIT, Microsoft): https://github.com/microsoft/markitdown, resolved
    from PATH or named by --markitdown-path. This script never installs
    anything. Install the engine yourself with:
        pip install "markitdown[docx,pptx,pdf,xlsx,xls]"

EXAMPLES
    python scripts/doc2md.py presentation.pptx
    python scripts/doc2md.py report.pdf --suffix .text
    python scripts/doc2md.py "*.pdf" "*.docx" -o md
    python scripts/doc2md.py files.txt -o md --force
    python scripts/doc2md.py docs --recurse --dry-run
    python scripts/doc2md.py https://example.org/article/ --name article -o sources
"""

import glob
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_tools as ft  # noqa: E402

DOC_EXT = {".pdf", ".docx", ".docm", ".pptx", ".pptm", ".xlsx", ".xlsm", ".xls",
           ".epub", ".html", ".htm", ".csv", ".json", ".xml", ".msg"}
LIST_EXT = {".txt", ".lst", ".list", ".files", ".filelist"}
UNSUPPORTED_EXT = {".doc", ".ppt", ".odt", ".odp", ".ods", ".rtf", ".pages", ".key"}


def warn(text):
    print(f"WARNING: {text}", file=sys.stderr)


TMP_DIR = Path(__file__).resolve().parent.parent / "tmp"
USER_AGENT = "Mozilla/5.0 (compatible; doc2md)"


def is_url(token):
    return token.strip().strip("\"'").lower().startswith(("http://", "https://"))


def url_stem(url):
    """A file name for a downloaded page: the last part of the address."""
    parts = urllib.parse.urlsplit(url)
    last = [p for p in parts.path.split("/") if p]
    raw = Path(urllib.parse.unquote(last[-1])).stem if last else parts.netloc
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", raw).strip("-.")
    return (stem or "page")[:80]


def fetch_url(url, name, tmp_dir):
    """Download one address into tmp_dir; the path of the file, or None.

    The extension is the address's own where markitdown reads it, .pdf
    for a PDF by its content type, .html for anything else. Nothing but
    the address is sent, and no link of the page is followed.
    """
    url = url.strip().strip("\"'")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            ctype = (resp.headers.get("Content-Type") or "").lower()
    except (urllib.error.URLError, OSError, ValueError) as e:
        print(f"FAIL  {url} -> could not be downloaded: {e}")
        return None
    ext = Path(urllib.parse.urlsplit(url).path).suffix.lower()
    if ext not in DOC_EXT:
        ext = ".pdf" if "application/pdf" in ctype else ".html"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    target = tmp_dir / f"{name or url_stem(url)}{ext}"
    target.write_bytes(data)
    print(f"GOT   {url} -> {target} ({round(len(data) / 1024, 1)} kB)")
    return target


def resolve_inputs(token, base, recurse, as_list, depth=0):
    """Expand one input token into document paths."""
    tok = token.strip().strip("\"'")
    if not tok:
        return []
    if depth > 5:
        warn(f"List nesting too deep at '{tok}' - skipped.")
        return []
    candidate = Path(tok) if Path(tok).is_absolute() else base / tok
    if "*" in tok or "?" in tok:
        deep = recurse or "**" in tok
        hits = [Path(h) for h in glob.glob(str(candidate), recursive=True)]
        if deep and "**" not in tok:
            hits += [Path(h) for h in glob.glob(str(candidate.parent / "**" / candidate.name), recursive=True)]
        hits = [h for h in dict.fromkeys(hits) if h.is_file() and h.suffix.lower() in DOC_EXT]
        if not hits:
            warn(f"Pattern '{tok}' matched nothing.")
        return hits
    if not candidate.exists():
        warn(f"Not found: '{tok}'")
        return []
    if candidate.is_dir():
        it = candidate.rglob("*") if recurse else candidate.glob("*")
        return [p for p in it if p.is_file() and p.suffix.lower() in DOC_EXT]
    ext = candidate.suffix.lower()
    if as_list or ext in LIST_EXT:
        out = []
        for line in candidate.read_text(encoding="utf-8", errors="replace").splitlines():
            l = line.strip()
            if not l or l.startswith("#") or l.startswith(";"):
                continue
            out += resolve_inputs(l, candidate.parent, recurse, False, depth + 1)
        return out
    if ext in DOC_EXT:
        return [candidate]
    if ext in UNSUPPORTED_EXT:
        warn(f"markitdown cannot read legacy format '{ext}' - resave as .docx/.pptx/.xlsx: {candidate}")
    else:
        warn(f"Unsupported extension '{ext}': {candidate}")
    return []


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("inputs", nargs="*", help="files, globs, list files, directories or web addresses")
    ap.add_argument("--name", help="the name of the file a single web address is downloaded as")
    ap.add_argument("-o", "--out-dir", help="where to write the .md files (default: next to each source)")
    ap.add_argument("--suffix", default="", help="text inserted before the .md extension")
    ap.add_argument("--markitdown-path", help="explicit path to the markitdown executable")
    ap.add_argument("--recurse", action="store_true", help="descend into directories and globs without **")
    ap.add_argument("--force", action="store_true", help="overwrite existing .md files")
    ap.add_argument("--as-list", action="store_true", help="treat every input as a list file")
    ap.add_argument("--dry-run", action="store_true", help="show what would be converted, write nothing")
    ap.add_argument("--list-tools", action="store_true", help="check that markitdown is available and exit")
    a = ap.parse_args(argv)

    exe = a.markitdown_path or shutil.which("markitdown")
    if a.markitdown_path and not Path(a.markitdown_path).exists():
        print(f"ERROR: markitdown not found at '{a.markitdown_path}'.", file=sys.stderr)
        return 1
    if a.list_tools:
        if exe:
            print(f"markitdown  OK   {exe}")
        else:
            print("markitdown  --   not found on PATH\n\nInstall it with:\n"
                  '  pip install "markitdown[docx,pptx,pdf,xlsx,xls]"\n'
                  "Then reopen the shell, or pass --markitdown-path <exe>.")
        return 0
    if not a.inputs:
        ap.print_help()
        return 0
    if not exe and not a.dry_run:
        print('ERROR: markitdown not found. Install it with: pip install "markitdown[docx,pptx,pdf,xlsx,xls]" '
              "(or pass --markitdown-path).", file=sys.stderr)
        return 1

    base = Path.cwd()
    urls = [t for t in a.inputs if is_url(t)]
    if a.name and len(urls) != 1:
        print("ERROR: --name names the download of exactly one web address.", file=sys.stderr)
        return 1
    files = []
    fetch_failed = 0
    for t in a.inputs:
        if not is_url(t):
            files += resolve_inputs(t, base, a.recurse, a.as_list)
        elif a.dry_run:
            print(f"Dry run: would download {t} into '{TMP_DIR}' and convert it.")
        else:
            got = fetch_url(t, a.name, TMP_DIR)
            if got:
                files.append(got)
            else:
                fetch_failed += 1
    files = sorted({f.resolve() for f in files})
    if not files:
        if fetch_failed:
            return 1
        if not (urls and a.dry_run):
            warn("No supported documents found.")
        return 0

    out_dir = Path(a.out_dir).resolve() if a.out_dir else None
    if out_dir and not out_dir.exists():
        if a.dry_run:
            print(f"Dry run: would create output directory '{out_dir}'.")
        else:
            out_dir.mkdir(parents=True)

    written = set()
    ok = skipped = 0
    failed = fetch_failed
    for i, f in enumerate(files, 1):
        d = out_dir or f.parent
        target = d / f"{f.stem}{a.suffix}.md"
        if str(target).lower() in written:
            n = 1
            while str(target).lower() in written:
                target = d / f"{f.stem}{a.suffix}_{n}.md"
                n += 1
        elif target.exists() and not a.force:
            print(f"SKIP  {f.name}  -> already exists (use --force)")
            skipped += 1
            continue
        if a.dry_run:
            print(f"[{i}/{len(files)}] would convert {f} -> {target}")
            continue
        r = subprocess.run([exe, str(f), "-o", str(target)], text=True, encoding="utf-8",
                           errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if r.returncode != 0 or not target.exists():
            failed += 1
            msg = " ".join((r.stdout or "").split())
            print(f"FAIL  {f.name:<45} -> markitdown exited with code {r.returncode}"
                  + (f": {msg}" if msg else "") if r.returncode else
                  f"FAIL  {f.name:<45} -> markitdown produced no output file.")
            continue
        written.add(str(target).lower())
        ok += 1
        print(f"OK    {f.name:<45} -> {target.name} ({round(target.stat().st_size / 1024, 1)} kB)")

    print()
    print(f"Done: {ok} converted, {skipped} skipped, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
