"""
The links of a writer's task (SOL.0460): scripts/docs-state.py computes
each from the page's own directory, so that the writer copies it and
computes nothing. Text in, text out; no git, no model.
"""
import importlib.util
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

PAGE = "docs/reference/templates.md"
TITLES = {
    "docs/about/upgrades-and-migration.md": "Upgrades and migration",
    "docs/reference/glossary.md": "Glossary",
    PAGE: "Templates",
}


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_a_page_of_another_folder_is_linked_through_it():
    line = load("docs-state").link_line(PAGE, "docs/about/upgrades-and-migration.md", TITLES)
    assert line == "- [Upgrades and migration](../about/upgrades-and-migration.md)"


def test_a_page_of_the_same_folder_is_linked_by_its_name():
    line = load("docs-state").link_line(PAGE, "docs/reference/glossary.md", TITLES)
    assert line == "- [Glossary](glossary.md)"


def test_a_page_the_map_has_no_title_for_is_named_and_not_linked():
    line = load("docs-state").link_line(PAGE, "docs/use/gone.md", TITLES)
    assert line == "- `docs/use/gone.md`: (no title in the map)"


def test_the_task_carries_the_links_ready_to_copy(tmp_path):
    entry = {"path": PAGE, "lines": [
        f"### {PAGE}",
        "- title: Templates",
        "- links:",
        "  `docs/about/upgrades-and-migration.md`: why a file keeps one line.",
        "  `docs/reference/glossary.md`: every term.",
    ]}
    text = load("docs-state").task_text(entry, tmp_path, tmp_path / "docs", "2030-01-01", "1.0", "abc", TITLES)
    listed = text.split("ready to copy", 1)[1]
    assert "- [Upgrades and migration](../about/upgrades-and-migration.md)\n" in listed
    assert "- [Glossary](glossary.md)\n" in listed
