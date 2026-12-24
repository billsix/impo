"""The cross-book link data resolves, and the links render as LaTeX."""

from __future__ import annotations

import pathlib

import crossbook
import pytest
import site_files


def test_every_prerequisite_resolves() -> None:
    lines: list[str] = (
        crossbook.review_lines()
    )  # raises KeyError on a bad code or section
    assert len(lines) == len(crossbook.entries()) > 0


def test_every_book_has_a_known_licence() -> None:
    assert crossbook.BOOK_LICENCES.keys() == crossbook.BOOKS.keys()
    assert all(crossbook.book_licence(code) for code in crossbook.BOOKS)
    with pytest.raises(KeyError):
        crossbook.book_licence("ZZ")


def test_boxes_never_point_at_their_own_module() -> None:
    module: str
    targets: list[crossbook.SectionRef]
    for module, targets in crossbook.module_prerequisites().items():
        assert targets
        assert all(
            crossbook.book_index(t[0])[t[1]]["module"] != module for t in targets
        )


def test_box_is_a_prerequisites_environment() -> None:
    module: str = crossbook.book_index("C1")["1.1"]["module"]
    box: str = crossbook.prerequisites_box(module)
    assert box.startswith("\\begin{prerequisites}")
    assert "/college-algebra-2e.pdf}{" in box


def test_ia_reference_official_numbering() -> None:
    linked: str = crossbook.link_ia_references("(IA 8.2.1)")
    assert crossbook.book_index("IA")["8.2"]["title"] == "Simplify Radical Expressions"
    assert "/intermediate-algebra-2e.pdf}{IA 8.2.1}" in linked


def test_links_go_to_the_site_when_there_is_one(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(crossbook, "SITE_BASE", "https://example.org/books/")
    page: str = crossbook.book_index("IA")["8.2"]["page"]
    assert (
        crossbook.section_url(("IA", "8.2"))
        == "https://example.org/books/intermediate-algebra-2e/" + page
    )


def test_site_files_keeps_only_used_media(tmp_path: pathlib.Path) -> None:
    (tmp_path / "media").mkdir()
    (tmp_path / "media" / "used.png").write_text("x")
    (tmp_path / "media" / "unused.png").write_text("x")
    (tmp_path / "index.html").write_text(
        '<img src="media/used.png"><a href="https://x.org">x</a>'
    )
    assert site_files.site_files(str(tmp_path)) == ["index.html", "media/used.png"]
