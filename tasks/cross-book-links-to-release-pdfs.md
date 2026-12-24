# Links between books open the other book's PDF on the Release

**Status:** done 2026-12-24 (go-ahead: William Emerison Six <billsix@gmail.com>,
2026-12-24)

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## Request (William Emerison Six <billsix@gmail.com>, 2026-12-24)

It began as "on tagged commit, I'd also like to make GitHub pages", with addresses that
stay and links between the books. All 72 web editions are 9.5 GB, and a repository's
Pages site may hold 1 GB. The maintainer then changed it: "maybe the task will need to
be just changed to make the links cross book resolve to the link to the github release
of the pdf", since "anything is better than having it resolve to nothing, as it
currently does". What a site would take is in `tasks/pages-site-on-tag.md`.

## What was done

- `section_url` in `openstax/tooling/tools/cnxml2tex/crossbook.py` gives the PDF of the
  section's book. The study notes in `study/` use the same function.
- `release.yml` sets `OSBOOK_DOWNLOAD_BASE` to its own release, and the 45 book folders'
  Makefiles and the template pass it on, so the links in an old copy keep leading to the
  books it was made with.
- The books already in `v2026.12.23` keep their dead links; the next release has the new
  ones.

## Checked

- The three calculus volumes, built with a release's address, have the same links
  between books in the PDF, the EPUB and the web edition (65, 61 and 48), all to PDFs of
  that release, and none left to a web site.
- Each of the eight books that others link to has its PDF in the Release `v2026.12.23`
  (HTTP 200).
- The toolchain's tests pass, one of them new.
