# Web edition page names without `:`, so the HTML zips unpack on Windows

**Created:** 2026-11-21 (William Emerison Six <billsix@gmail.com>), split out of
`tasks/archive/impo/2026/11/28/openstax-pages-size-budget.md`. **Done:** 2026-12-04,
overnight batch, branch `overnight-2026-12-04`.

## What was done

The web edition named its pages like `059-mod:m81444.html`: pandoc's chunk template
`%n-%i` puts the section's identifier in the name, and the converter labels a module
`\label{mod:m81444}`. Windows cannot create a file with `:` in its name, so
`<book>-html.zip` would not unpack there. Pages are now named `059-mod-m81444.html`.

- **Where:** a last pass in `openstax/tooling/tools/pandoc/xref.lua` writes every
  identifier and every in-book link target with `-` for `:`. It runs after the numbering
  passes, which key on the labels as written. The converter's LaTeX labels are
  unchanged, so the PDF keeps `mod:`; the EPUB and single-page HTML use the same filter,
  so their anchors change the same way (their file names never came from identifiers).
  Changing the chunk template instead was rejected: without `%i` the names lose the
  module id, which the cross-book index reads.
- **Guard:** `entrypoint/html.sh` fails the build if any file name in a built site has
  `:`.
- **Cross-book index:** `crossbook/index/*.json` (712 page names in 10 books) and the
  examples and pattern in `crossbook.py` and `crossbook_index.py` were rewritten, then
  `crossbook_index.py` was re-run on the rebuilt sites: identical to the rewrite.
- **Checks:** rebuilt the web editions of the prealgebra, college-algebra and calculus
  bundles (11 books, reconverted so the prerequisite links use the new index; the image
  build's `check-tools.sh` gate passed). No file name with `:`; `check_links.py` over
  the 11 sites: 0 broken. No `href` names a `mod:` id. The unpacked
  `prealgebra-2e-html.zip` has no name with a character Windows forbids. The prealgebra
  bundle's EPUBs built; `prealgebra-2e.epub`'s 592 anchors resolve.
- **Not caused by this, found while checking:** 55 of the 64,514 in-book `#mod-` anchors
  in the 11 sites have no target. They link a module that only a sibling book of the
  bundle holds (Algebra and Trigonometry 2e links `m49346`, which is in Precalculus 2e
  alone; most are in the calculus volumes). They were missing under the old names too.
- The other 34 book folders' built sites predate this and still have `:` names until
  their next `make html`. The reference doc's gotcha now describes the new naming
  (`tasks/reference/openstax/publishing.md`).
