"""
forge-cite: the entry a URL is read with, and the arXiv title checked
against it (SOL.0880). No test touches the network: the entries are
read from text, and where a page is needed the script's fetch is
replaced by a function of the test.

The shapes of a source are those the research notes use: the URL
inside a numbered item, the URL on a wrapped line of it, and the URL
in an item nested under the source, `- URL:`, on its line or on the
line after it. The last two are the shape that gave seven false
mismatches in one research run: the title stood in the item above
and the script read the nested item alone.
"""
import pytest


@pytest.fixture
def script(load_script):
    return load_script("forge-cite")


def entry(script, text, url):
    return dict(script.urls_of(text))[url]


INLINE = """\
## Sources

1. "A Study of Harness Design", A. Author and B. Writer, 17 September
   2026 (arXiv header). https://arxiv.org/abs/2609.00001 - primary.
   Read in full.
2. "Another Paper Entirely", C. Third, 2 May 2026.
   https://arxiv.org/abs/2605.00002
"""

NESTED = """\
## Sources

1. "Instruction Adherence in Configuration Files", D. Fourth.
   - Date: 11 May 2026 (arXiv v1).
   - URL: https://arxiv.org/abs/2605.00003
   - Primary. Original.
2. "Long Memory Benchmarks", E. Fifth and F. Sixth.
   - Date: 4 Mar 2025.
   - URL:
     https://arxiv.org/abs/2410.00004
   - Primary. Original.
"""


def test_a_url_inside_an_item_is_read_with_the_whole_item(script):
    e = entry(script, INLINE, "https://arxiv.org/abs/2609.00001")
    assert "A Study of Harness Design" in e and "Read in full" in e
    assert "Another Paper Entirely" not in e


def test_a_url_on_a_wrapped_line_is_read_with_its_item(script):
    e = entry(script, INLINE, "https://arxiv.org/abs/2605.00002")
    assert "Another Paper Entirely" in e
    assert "Harness Design" not in e


def test_a_url_in_a_nested_item_is_read_with_the_item_above_it(script):
    e = entry(script, NESTED, "https://arxiv.org/abs/2605.00003")
    assert "Instruction Adherence in Configuration Files" in e
    assert "11 May 2026" in e and "Primary. Original." in e
    assert "Long Memory Benchmarks" not in e


def test_a_url_on_the_line_after_a_nested_item_is_read_the_same_way(script):
    e = entry(script, NESTED, "https://arxiv.org/abs/2410.00004")
    assert "Long Memory Benchmarks" in e and "4 Mar 2025" in e
    assert "Instruction Adherence" not in e


def test_an_indented_list_with_no_item_above_keeps_each_item_apart(script):
    text = "Notes:\n\n  - first thing https://example.org/a\n  - second thing https://example.org/b\n"
    assert entry(script, text, "https://example.org/b") == "- second thing https://example.org/b"
    assert "second" not in entry(script, text, "https://example.org/a")


def test_outside_a_list_the_entry_is_the_paragraph(script):
    text = "# Title\n\nSee the page at\nhttps://example.org/page for more.\n\n- an item https://example.org/x\n"
    e = entry(script, text, "https://example.org/page")
    assert "See the page at" in e and "for more." in e
    assert "an item" not in e


def test_a_url_is_listed_once_in_the_order_of_appearance(script):
    text = "- one https://example.org/a\n- two https://example.org/b and again https://example.org/a\n"
    assert [u for u, _ in script.urls_of(text)] == ["https://example.org/a", "https://example.org/b"]


def page(title):
    return f'<html><head><meta name="citation_title" content="{title}"></head></html>'.encode("utf-8")


def test_the_title_of_a_nested_source_matches_its_page(script, monkeypatch):
    monkeypatch.setattr(script, "fetch",
                        lambda url, timeout: (200, page("Instruction Adherence in Configuration Files"), None))
    url = "https://arxiv.org/abs/2605.00003"
    state, detail = script.classify(url, entry(script, NESTED, url), 5)
    assert state == "ok", detail


def test_a_page_with_another_title_is_still_a_mismatch(script, monkeypatch):
    monkeypatch.setattr(script, "fetch",
                        lambda url, timeout: (200, page("Quantum Error Correction on Small Devices"), None))
    url = "https://arxiv.org/abs/2605.00003"
    state, detail = script.classify(url, entry(script, NESTED, url), 5)
    assert state == "mismatch", detail
