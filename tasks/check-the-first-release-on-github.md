# Push the first release tag, and check what GitHub makes of it

**Status:** blocked

**Blocked on:** the maintainer re-running the failed job, below.

**Recheck:** `curl -s https://api.github.com/repos/billsix/impo/releases/latest` lists
`elementary-differential-equations.pdf`.

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

The release is prepared (`tasks/archive/impo/2026/12/24/first-dated-release.md`), and
its first run on GitHub is under way. Done means a published Release with three files
for each of 72 books, and working download links in the books.

## The first run (2026-12-24)

https://github.com/billsix/impo/actions/runs/51499850932 published `v2026.12.23` with
213 of 216 files. 45 of 46 folders built; **`elementary-differential-equations` failed**
after 1161 seconds.

- **The line it printed is not the reason.** "0 errors occurred" is dnf's success
  message from the image's first package step; `tools/build-books.sh` printed the first
  line with "error" in it. It prints the end of the log now.
- **It is not a time limit:** 26 folders took longer and passed, up to 6444 seconds.
- **The book builds here** from a fresh clone, and in an image built without the cache
  from that day's Fedora packages: the tools' checks, the PDF, the web edition and the
  EPUB.
- **The reason is not known.** The job's log can be read only after logging in. The
  likely one is a failed download while the image was built: each job fetches some 4,600
  packages, and no other step of the book differs from here. `release.yml` now tries a
  failed book once more, and puts the end of its log where it can be read without a
  login.

## Plan

1. Done 2026-12-23: the tag. `README.md`, "Release every book", has the commands.
2. Look at the run: https://api.github.com/repos/billsix/impo/actions/runs is readable
   without a login. What only GitHub can show: disk space, time, and `gh` adding files
   to the draft. A failed book does not stop the others.
3. Check the Release: 216 files, and one download link from a book's first page.
4. After a correction, tag again with `.1`.

## If it works

The maintainer's request, 2026-12-24; none of these is a task yet:

- **The shared rule**, "a documentation project that is published is versioned by date;
  a project whose software version matters keeps semantic versions, its documents
  included": in github.com/billsix/runClaudeInContainer
  (`tasks/reference/versioning-and-changelogs.md`, and one line in its shared
  `CLAUDE.md`), the copies in github.com/billsix/runCrushInContainer, and the personal
  template in the maintainer's dotfiles repository.
- **A task in github.com/billsix/programmingFromTheGroundUp** to release by date from
  its next release on; its tags so far are `release-0-5` to `release-1-0` and `v0.0.1`.
  `v2026...` is higher than `v0.0.1`, so GitHub's "latest" stays right.
