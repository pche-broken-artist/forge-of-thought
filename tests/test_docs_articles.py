"""
The public folder of articles (POS.1540, SOL.1040): a file of
docs/articles/ is no page of the documentation, and the index lists
it by its title and its first paragraph. A folder in tmp_path; no
git, no model.
"""
import importlib.util
from pathlib import Path

import docs_map as dm

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ARTICLE = """# Behind the thing

Why the thing works the way it does:
in two lines.

## First part

Body.
"""


def docs(tmp_path):
    d = tmp_path / "docs"
    (d / "articles").mkdir(parents=True)
    (d / "videos").mkdir()
    (d / "use").mkdir()
    (d / "articles" / "behind.md").write_text(ARTICLE, encoding="utf-8")
    (d / "use" / "page.md").write_text("---\n---\n# Page\n", encoding="utf-8")
    return d


def test_an_article_is_no_page(tmp_path):
    d = docs(tmp_path)
    assert dm.is_page(d, d / "use" / "page.md")
    assert not dm.is_page(d, d / "articles" / "behind.md")
    assert not dm.is_page(d, d / "videos" / "any.md")
    check = load("docs-check")
    assert [p.name for p in check.pages_of(d)] == ["page.md"]


def test_the_title_and_the_first_paragraph(tmp_path):
    d = docs(tmp_path)
    assert dm.articles(d) == [
        ("articles/behind.md", "Behind the thing",
         "Why the thing works the way it does: in two lines.")]
    assert dm.articles(tmp_path / "none") == []


def test_the_index_lists_the_articles(tmp_path):
    d = docs(tmp_path)
    index = load("docs-index")
    with_articles = index.render({}, [], [], "map.md", "2026-01-01", "", dm.articles(d))
    assert "## Articles" in with_articles
    assert ("- [Behind the thing](articles/behind.md): "
            "Why the thing works the way it does: in two lines.") in with_articles
    assert "## Articles" not in index.render({}, [], [], "map.md", "2026-01-01", "")
