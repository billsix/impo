# Push the first release tag, and check what GitHub makes of it

**Status:** blocked

**Blocked on:** the maintainer pushing the first `vYYYY.MM.DD` tag.

**Recheck:** `curl -s https://api.github.com/repos/billsix/impo/releases/latest` names a
`v20…` tag.

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

The release is prepared (`tasks/archive/impo/2026/12/24/first-dated-release.md`), but
`release.yml` has never run on GitHub. Done means a published Release with three files
for each of 72 books, and working download links in the books.

## Plan

1. `[HOST]`, the maintainer, with the branch merged and `master` pushed:
   `git tag vYYYY.MM.DD && git push github vYYYY.MM.DD`, the day being that day.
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
