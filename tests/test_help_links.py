"""Links in the app and the docs must open pages and sections that exist."""

import re
from pathlib import Path
from urllib.parse import unquote

import pytest

import wizard_ui

ROOT = Path(__file__).resolve().parent.parent
DOCS = ["README.md", "docs/DETAILS.md"]


def _text(path):
    """The file without code blocks."""
    return re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)


def _anchors(path):
    """GitHub-style anchors for every heading."""
    return {
        re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        for heading in re.findall(r"^#+ (.+)$", _text(path), re.M)
    }


@pytest.mark.parametrize("name", ["GUIDE_GET_DATA", "GUIDE_LOCAL_FILES", "GUIDE_CHAT_MEDIA"])
def test_guide_link_opens_an_existing_section(name):
    url, _, anchor = getattr(wizard_ui, name).partition("#")
    prefix = wizard_ui.REPO_URL + "/blob/main/"
    assert url.startswith(prefix)
    assert anchor in _anchors(ROOT / url[len(prefix):])


@pytest.mark.parametrize("doc", DOCS)
def test_links_between_docs_work(doc):
    source = ROOT / doc
    for link in re.findall(r"\]\(([^)]+)\)", _text(source)):
        if link.startswith("http"):
            continue
        file, _, anchor = unquote(link).partition("#")
        target = (source.parent / file).resolve() if file else source
        assert target.exists(), link
        if anchor:
            assert anchor in _anchors(target), link
