# A GitHub Pages site with a dated, permanent copy of each release

**Status:** parked 2026-12-24 by the maintainer, in favour of links to the Release's
PDFs (`tasks/archive/impo/2026/12/24/cross-book-links-to-release-pdfs.md`)

**Priority:** 8

**Difficulty:** 4

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

A tag would also publish the web editions, under addresses that never change. It works
for a few books now; all 72 need a site for each book, or paid storage. The size is what
has to be decided.

## Request (William Emerison Six <billsix@gmail.com>, 2026-12-24)

"on tagged commit, I'd also like to make GitHub pages. ... The URLs should stay constant
over time, meaning there should be a prefix of the date or something in there so that
links will resolve. I intend to make updates over time, and I want links to the previous
material to persist ... Be aware that all of these books are being built at once, so the
references can be between the books, let's say from Calc 3 to Calc 1. Take that all into
account, tell me my options." HTML only, "no pdf nor epub".

## What is known (2026-12-24)

- **Limits:** a repository has one Pages site, of 1 GB at most; a deployment may take 10
  minutes; about 100 GB of traffic a month (docs.github.com, "GitHub Pages limits"). An
  account may have a site for each of its repositories.
- **Sizes:** the 72 web editions are 9.5 GB, of which 0.5 GB is text. The seven books of
  `tools/pages-books.txt` are 860 MB, of which 78 MB is text.
- **Pictures rarely change**, so releases can share one copy of each. Measured with two
  releases of the seven books: 743 MB of pictures and 78 MB for each release, 900 MB
  together. Three just fit.
- **Links between books** are relative within a release's directory, so Calculus 3 leads
  to the Calculus 1 of the same date.

## The draft

An unfinished `tools/build-site.py`, removed on 2026-12-24 because nothing ran it. It is
in the history: `git show 33a625d7:tools/build-site.py`. It makes the whole site from
the `<book>-html.zip` files of every Release: `/impo/v2026.12.23/<book>/`, a picture
store, an undated address that goes on to the newest copy, and a 404 page that offers a
missing book's PDF. It has no workflow yet, and its output was not opened in a browser.
A workflow should be triggered by `workflow_run` after `release`, because by default a
tag may not deploy to the `github-pages` environment. The books must be built with
`OSBOOK_SITE_BASE`, to have links to pages.

## Options

1. **The seven mathematics books, in impo's own site.** Least work, but full after about
   three releases.
2. **A repository and site for each book.** Every book fits: the largest is 512 MB,
   nearly all pictures, so each has room for many releases. It costs 72 repositories,
   and addresses such as `billsix.github.io/<repository>/v2026.12.23/`. Each can fetch
   its own zip from impo's Release and publish itself, so no credential passes between
   them.
3. **Storage elsewhere**, such as Cloudflare R2: 10 GB a month free, then about 2 cents
   per GB a month, no charge for traffic (developers.cloudflare.com, read 2026-12-24).
   One address for all books; needs an account, and an upload credential in GitHub's
   secrets.

Recommended: 2 if every book should be readable on the web, 1 if the mathematics books
are enough for now.

## Open questions

1. Which of the three?
