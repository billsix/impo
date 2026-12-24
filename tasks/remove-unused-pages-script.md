# Remove the unused draft of the Pages site builder

**Status:** ready to start (go-ahead: William Emerison Six <billsix@gmail.com>,
2026-12-24)

**Priority:** 4

**Difficulty:** 1

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

`tools/build-site.py` is an unfinished draft that nothing runs. It came into `master`
with the merge `b6b5865a` of the branch `pages-site-draft`, which was not meant for
merging. Done means the file is gone from `master` and
`tasks/pages-site-on-tag.md` says where to find it.

## Plan

1. `git rm tools/build-site.py`. On 2026-12-24 only `tasks/pages-site-on-tag.md` named
   it; check again with `git grep build-site`.
2. In `tasks/pages-site-on-tag.md`, "The draft": the branch is deleted. The script stays
   in the history: `git show 33a625d7:tools/build-site.py`. That commit is part of
   `master`, so it does not disappear with the branch.
3. `make format`, commit, archive this task.
