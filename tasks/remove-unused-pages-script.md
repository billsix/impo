# Remove the unused draft of the Pages site builder

**Status:** done, 2026-12-24

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

`tools/build-site.py`, an unfinished draft that nothing ran, had come into `master` with
the merge `b6b5865a` of a branch that was not meant for merging. It was removed. Only
`tasks/pages-site-on-tag.md` named it; that task now says how to get it from the
history: `git show 33a625d7:tools/build-site.py`.
