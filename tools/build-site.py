#!/usr/bin/env python3
"""Build the GitHub Pages site from the web editions attached to every Release.

A Pages site is replaced whole by each deployment, and a link into it must work for
good, so the site is made anew each time from what the Releases hold:

    <site>/v2026.12.23/calculus-volume-1/047-....html   that release's copy, for good
    <site>/v2026.12.23/                                 that release's list of books
    <site>/                                             the list of releases
    <site>/calculus-volume-1/                           goes on to the newest copy
    <site>/images/<hash>.jpg                            every picture, stored once

- **Links between books** are relative (`../calculus-volume-1/...`), so a book leads to
  the other books of its own release. One that leads to a book the site does not hold
  is pointed at that book's PDF, in the same release.
- **Pictures are nine tenths of a site and rarely change**, so all the releases share
  one copy of each: a further release costs little more than its text.
- **404.html** sends an address without a date on to the newest release (the PDFs of
  `v2026.12.23` hold such addresses), and offers the PDF of a book the site lacks.

The input is a directory with one directory per release, named for its tag, which holds
the `<book>-html.zip` files. `.github/workflows/pages.yml` downloads them. A book that a
release does not have is left out of that release.

Usage: python3 tools/build-site.py [--limit-mb N] <downloads> <site>
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import html
import json
import pathlib
import re
import sys
import zipfile
from typing import NamedTuple

REPOSITORY: str = "https://github.com/billsix/impo"
# Where Pages serves the site: https://billsix.github.io/impo/.
BASE: str = "/impo/"
LIST: pathlib.Path = pathlib.Path(__file__).resolve().parent / "pages-books.txt"
# GitHub's limit for a published site is 1 GB.
LIMIT_MB: int = 980
IMAGES: str = "images"
IMAGE_TYPES: frozenset[str] = frozenset(
    {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
)
# A release's tag, "v2026.12.24" or "v2026.12.24.1": year, month, day, which that day.
TAG: re.Pattern[str] = re.compile(r"v(\d{4})\.(\d{2})\.(\d{2})(?:\.(\d+))?")
# An attribute that names a file, src="media/a.jpg" or href='x.html': the attribute with
# its equals sign, the quote, the value.
REFERENCE: re.Pattern[str] = re.compile(r"""\b((?:src|href)=)(["'])(.*?)\2""")
# A link to another book of the site, "../calculus-volume-1/047-x.html#y": the book.
OTHER_BOOK: re.Pattern[str] = re.compile(r"\.\./([a-z0-9-]+)/")
# A page's title: the text.
TITLE: re.Pattern[str] = re.compile(r"<title>([^<]+)</title>")

STYLE: str = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font-family: Georgia, serif; max-width: 46rem; margin: 2rem auto;
  padding: 0 1rem; line-height: 1.5; color: #1a1a1a; background: #fff; }
h1, a { color: #00507d; } li { margin: .5rem 0; } .downloads { font-size: .9rem; }
footer { margin-top: 2rem; font-size: .85rem; color: #555; }
</style>"""
FOOTER: str = """<footer>The book content is © OpenStax and the respective authors
(<a href="https://openstax.org">openstax.org</a>), except <em>Elementary Differential
Equations</em> © William F. Trench. Each book is under the Creative Commons licence that
its own "About This Edition" page states, with its attribution. Not affiliated with or
endorsed by OpenStax.</footer>"""


class Release(NamedTuple):
    """One release on the site, and the title of each of its books."""

    tag: str
    titles: dict[str, str]


def tag_order(tag: str) -> tuple[int, ...]:
    """The numbers of a release's tag, to sort by.

    >>> sorted(["v2026.12.24.10", "v2026.12.24.9", "v2026.12.24"], key=tag_order)
    ['v2026.12.24', 'v2026.12.24.9', 'v2026.12.24.10']
    """
    found: re.Match[str] | None = TAG.fullmatch(tag)
    if found is None:
        raise ValueError(f"not a release's tag: {tag}")
    return tuple(int(number or 0) for number in found.groups())


def download(tag: str, file: str) -> str:
    """The address of a file of a release."""
    return f"{REPOSITORY}/releases/download/{tag}/{file}"


def rewrite(page: str, tag: str, pictures: dict[str, str], books: set[str]) -> str:
    """Point a page's links at where things are on the site.

    Args:
        page: the page's HTML.
        tag: its release.
        pictures: the name each picture of the book has on the site.
        books: the books of this release that the site holds.

    Returns:
        str: the page.

    >>> rewrite('<img src="media/a.jpg">', "v2026.12.24", {"media/a.jpg": "0f.jpg"}, set())
    '<img src="../../images/0f.jpg">'
    >>> rewrite("<a href='../algebra/1.html#x'>", "v2026.12.24", {}, {"algebra"})
    "<a href='../algebra/1.html#x'>"
    >>> rewrite("<a href='../algebra/1.html#x'>", "v2026.12.24", {}, set())
    "<a href='https://github.com/billsix/impo/releases/download/v2026.12.24/algebra.pdf'>"
    """

    def target(value: str) -> str:
        """Where one link leads on the site."""
        other: re.Match[str] | None = OTHER_BOOK.match(value)
        if value in pictures:
            return f"../../{IMAGES}/{pictures[value]}"
        elif other is not None and other[1] not in books:
            return download(tag, f"{other[1]}.pdf")
        else:
            return value.replace(
                f"{REPOSITORY}/releases/latest/download/",
                download(tag, ""),
            )

    return REFERENCE.sub(
        lambda found: f"{found[1]}{found[2]}{target(found[3])}{found[2]}",
        page,
    )


def add_book(archive: pathlib.Path, site: pathlib.Path, tag: str, books: set[str]) -> str:
    """Unpack one book's web edition into the site; its title."""
    book: str = archive.name.removesuffix("-html.zip")
    home: pathlib.Path = site / tag / book
    home.mkdir(parents=True)
    pictures: dict[str, str] = {}
    with zipfile.ZipFile(archive) as files:
        # Every name is "<book>/...".
        names: dict[str, zipfile.ZipInfo] = {
            entry.filename.removeprefix(f"{book}/"): entry
            for entry in files.infolist()
            if not entry.is_dir()
        }
        for name in names:
            if pathlib.PurePosixPath(name).is_absolute() or ".." in name.split("/"):
                raise ValueError(f"{archive}: a file outside the book: {name}")
        for name, entry in names.items():
            suffix: str = pathlib.PurePosixPath(name).suffix.lower()
            if suffix in IMAGE_TYPES:
                data: bytes = files.read(entry)
                stored: str = f"{hashlib.sha256(data).hexdigest()[:20]}{suffix}"
                pictures[name] = stored
                (site / IMAGES / stored).write_bytes(data)
        for name, entry in names.items():
            place: pathlib.Path = home / name
            if name in pictures:
                continue
            elif name.endswith(".html"):
                page: str = files.read(entry).decode("utf-8")
                place.write_text(rewrite(page, tag, pictures, books), encoding="utf-8")
            else:
                place.parent.mkdir(parents=True, exist_ok=True)
                place.write_bytes(files.read(entry))
    title: re.Match[str] | None = TITLE.search((home / "index.html").read_text("utf-8"))
    return title[1].strip() if title is not None else book


def release_page(release: Release) -> str:
    """The list of a release's books."""
    entries: str = "\n".join(
        f'<li><a href="{book}/index.html">{title}</a> <span class="downloads">('
        f'<a href="{download(release.tag, book)}.pdf">PDF</a>, '
        f'<a href="{download(release.tag, book)}.epub">EPUB</a>, '
        f'<a href="{download(release.tag, book)}-html.zip">HTML zip</a>)</span></li>'
        for book, title in release.titles.items()
    )
    return f"""<!DOCTYPE html>
<html lang="en"><head>{STYLE}
<title>Open textbooks, {release.tag}</title></head><body>
<h1>Open textbooks, {release.tag}</h1>
<p>The addresses of these pages do not change. <a href="{BASE}">Every release</a></p>
<ul>
{entries}
</ul>
<p><a href="{REPOSITORY}/releases/tag/{release.tag}">Every book of this release</a>, as
PDF, EPUB and zipped HTML.</p>
{FOOTER}
</body></html>
"""


def front_page(releases: list[Release]) -> str:
    """The list of the releases, the newest first."""
    entries: str = "\n".join(
        f'<li><a href="{release.tag}/">{release.tag}</a></li>' for release in releases
    )
    return f"""<!DOCTYPE html>
<html lang="en"><head>{STYLE}
<title>Open textbooks</title></head><body>
<h1>Open textbooks</h1>
<p>Web editions of open textbooks, built from their sources by
<a href="{REPOSITORY}">impo</a>. Each release stays where it is, so a link to one of its
pages keeps working. The newest is <a href="{releases[0].tag}/">{releases[0].tag}</a>.</p>
<ul>
{entries}
</ul>
{FOOTER}
</body></html>
"""


def forward_page(tag: str, book: str) -> str:
    """A page that goes on to a book's newest copy."""
    return f"""<!DOCTYPE html>
<html lang="en"><head>{STYLE}
<meta http-equiv="refresh" content="0; url={BASE}{tag}/{book}/">
<title>{book}</title></head><body>
<p><a href="{BASE}{tag}/{book}/">The newest copy</a></p></body></html>
"""


def missing_page(releases: list[Release]) -> str:
    """404.html: Pages shows it for any address that has no file."""
    held: str = json.dumps({release.tag: list(release.titles) for release in releases})
    return f"""<!DOCTYPE html>
<html lang="en"><head>{STYLE}
<title>Not here</title></head><body>
<h1>This page is not here</h1>
<p id="where">See <a href="{BASE}">the releases</a>.</p>
<script>
// The books that the site holds, by release, the newest release first.
const held = {held};
const newest = Object.keys(held)[0];
const parts = location.pathname.slice({len(BASE)}).split("/");
const dated = parts[0] in held;
const [tag, book] = dated ? parts : [newest, parts[0]];
if (!dated && held[newest].includes(book)) {{
  // An address without a date: the same page of the newest release.
  location.replace("{BASE}" + newest + "/" + parts.join("/") + location.hash);
}} else if (/^[a-z][a-z0-9-]*$/.test(book ?? "") && !held[tag].includes(book)) {{
  const link = document.createElement("a");
  link.href = "{REPOSITORY}/releases/download/" + tag + "/" + book + ".pdf";
  link.textContent = "Download it as a PDF";
  document.getElementById("where").replaceChildren(
    "The site does not hold the book \\u201c" + book + "\\u201d. ", link, ".");
}}
</script>
</body></html>
"""


def megabytes(directory: pathlib.Path) -> float:
    """The size of the files under a directory."""
    return sum(f.stat().st_size for f in directory.rglob("*") if f.is_file()) / 1e6


def main() -> int:
    """Build the site; the exit status."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description=(__doc__ or "").split("\n", 1)[0],
    )
    parser.add_argument("downloads", type=pathlib.Path)
    parser.add_argument("site", type=pathlib.Path, help="made here; must not exist")
    parser.add_argument("--limit-mb", type=int, default=LIMIT_MB)
    options: argparse.Namespace = parser.parse_args()
    site: pathlib.Path = options.site
    wanted: list[str] = [
        line.strip()
        for line in LIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    tags: list[str] = sorted(
        (d.name for d in options.downloads.iterdir() if TAG.fullmatch(d.name)),
        key=tag_order,
        reverse=True,
    )
    (site / IMAGES).mkdir(parents=True)
    releases: list[Release] = []
    for tag in tags:
        # In the order of the list, which is the order to read them in.
        archives: list[pathlib.Path] = [
            archive
            for book in wanted
            if (archive := options.downloads / tag / f"{book}-html.zip").is_file()
        ]
        books: set[str] = {a.name.removesuffix("-html.zip") for a in archives}
        add: functools.partial[str] = functools.partial(
            add_book,
            site=site,
            tag=tag,
            books=books,
        )
        if archives:
            releases.append(
                Release(tag, {a.name.removesuffix("-html.zip"): add(a) for a in archives}),
            )
            (site / tag / "index.html").write_text(release_page(releases[-1]), "utf-8")
    if not releases:
        sys.exit(f"build-site.py: no release with a listed book in {options.downloads}")
    for book in releases[0].titles:
        (site / book).mkdir()
        (site / book / "index.html").write_text(
            forward_page(releases[0].tag, html.escape(book)),
            "utf-8",
        )
    (site / "index.html").write_text(front_page(releases), "utf-8")
    (site / "404.html").write_text(missing_page(releases), "utf-8")
    # Pages would otherwise leave out names that start with "_".
    (site / ".nojekyll").touch()

    total: float = megabytes(site)
    for release in releases:
        size: float = megabytes(site / release.tag)
        print(f"{release.tag}: {len(release.titles)} books, {size:.0f} MB of text")
    print(f"pictures: {megabytes(site / IMAGES):.0f} MB")
    print(f"the site: {total:.0f} MB of {options.limit_mb}")
    if total > options.limit_mb:
        print(
            "build-site.py: too large for GitHub Pages. Nothing is published, and the "
            "site stays as it was. See tasks/reference/openstax/publishing.md, "
            '"When the site is full".',
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
