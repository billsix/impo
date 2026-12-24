# Push the first release tag, and check what GitHub makes of it

**Status:** blocked

**Blocked on:** the maintainer tagging again; the correction is on `master`.

**Recheck:** `curl -s https://api.github.com/repos/billsix/impo/releases/latest` lists
`elementary-differential-equations.pdf`.

**Priority:** 3

**Difficulty:** 2

**Created:** 2026-12-24 (William Emerison Six <billsix@gmail.com>)

## BLUF

The first release (`tasks/archive/impo/2026/12/24/first-dated-release.md`) was published
with one book missing, whose fault is corrected. Done means a published Release with
three files for each of 72 books, and working download links in the books.

## The first run (2026-12-24)

https://github.com/billsix/impo/actions/runs/51499850932 published `v2026.12.23` with
213 of 216 files. 45 of 46 folders built; **`elementary-differential-equations` failed**
after 1161 seconds.

- **The cause:** GitHub's `ubuntu-latest` is Ubuntu 26.04 now, whose AppArmor has a
  profile for `/usr/bin/gs` (`/etc/apparmor.d/gs`). It applies by the program's path,
  inside containers too, and lets Ghostscript use documents only under `/home`, `/mnt`,
  `/media` and `/tmp`. The book is mounted at `/book`, so all 206 figures failed. It is
  the only book that runs Ghostscript. Fedora has no AppArmor, so it built here.
- **Found from** the end of the job's log, which the maintainer sent on 2026-12-24. The
  script had thrown Ghostscript's own message away.
- **Reproduced** in a virtual machine with Ubuntu 26.04 and podman 5.7 without root: the
  scripts from before convert 0 of 3 figures, the corrected ones 3 of 3.
- **The correction:** `eps2pdf.sh` and `eps2png.sh` (in
  `trench/elementary-differential-equations/tools/`) give Ghostscript files under `/tmp`
  only, and print the reason for the first failure. The PNG step would have failed next.
- **Re-running the failed job does not help**: it builds the tag's own commit, which has
  the fault. The second try that `release.yml` now makes is for failed downloads.
- **Not a time limit:** 26 folders took longer than its 1161 seconds and passed, up to
  6444 seconds. The "0 errors occurred" it printed was dnf's success message;
  `tools/build-books.sh` prints the end of the log now.

## Plan

1. Done 2026-12-23: the tag. `README.md`, "Release every book", has the commands.
2. Look at the run: https://api.github.com/repos/billsix/impo/actions/runs is readable
   without a login. What only GitHub can show: disk space, time, and `gh` adding files
   to the draft. A failed book does not stop the others.
3. Check the Release: 216 files, and one download link from a book's first page.
4. Tag again: a new date, or the same date with `.1`. The correction was merged and
   pushed on 2026-12-24.

## What follows from it

Versioning by date has its own tasks: github.com/billsix/runClaudeInContainer
`tasks/date-versions-for-published-documents.md` (the shared rule) and
github.com/billsix/programmingFromTheGroundUp `tasks/release-by-date.md`.
