# One `make` call per book (and for all books), release downloads on tag push, manual Pages publish

**Status:** implemented and locally verified 2026-11-07 (branch
`per-book-make-and-release`); waiting on the maintainer's first tag push to exercise
`release.yml` on GitHub. `make publish-pages` was written 2026-11-21 (see Decisions 2)
but has never been run; the maintainer plans the first publish for 2026-12-14, and the
proposal to run it in the toolchain container is in "First Pages publish" below, waiting
on the open questions there.

**Priority:** 4

**Difficulty:** 5

## BLUF

Make impo build its books the way modelviewprojection does: **one command**.
`make <book>` builds that book's HTML, PDF, and EPUB, and `make books` builds all 17
book folders. Then publish in two parts. (1) **Pushing a version tag** (`v*`) runs a
GitHub Actions job that builds every book and attaches the PDFs and EPUBs to a GitHub
Release, like mvp's `release.yml`. (2) The HTML web editions would go to **GitHub Pages
by a manual `make publish-pages`**, which is deferred. Everything cannot go on Pages,
because the outputs total about 4 GB (mostly EPUBs) and a Pages site is capped at 1 GB.
Done = both make targets work locally (done) and the tag workflow produces a Release
with every PDF/EPUB attached (needs a real tag push).

## Decisions (William Emerison Six <billsix@gmail.com>, 2026-11-07)

1. **Pages publishing is manual**: `make publish-pages`, run on the host (ghp-import),
   like geometricalgebra's manual PyPI upload. No CI deploys the website.
2. **`make publish-pages` is deferred** (done in
   `tasks/archive/impo/2026/11/21/openstax-publish-books.md`, which took the
   maintainer's 2026-11-21 billsix.github.io request) (and with it the question of where
   the website's files live: a separate repo, or a `gh-pages` branch in impo; decided
   2026-11-21: the `gh-pages` branch). The mvp-style build target is still required:
   `make books` builds every book's HTML/PDF/EPUB into one output tree, the way
   modelviewprojection's `make docs` does.
3. **PDFs/EPUBs become GitHub Release assets, built and attached by a CI job on tag
   push.** The maintainer asked for help with the mechanism; the design is below.
4. **The model is modelviewprojection:** one `make` call builds a book's three formats
   (github.com/billsix/modelviewprojection: `make docs` → HTML+PDF+EPUB; `release.yml`
   on `v*` tags runs `make release-artifacts` and attaches `dist/*` with
   `softprops/action-gh-release@v2`).

## Context

- Read first: `CLAUDE.md`, `openstax/CLAUDE.md`, `trench/CLAUDE.md`,
  `tasks/archive/impo/2026/11/21/openstax-publish-books.md` (the older publish task,
  done 2026-11-21; this task answers its open questions and narrows it to the
  cross-book-link work), `tasks/archive/impo/2026/11/21/openstax-ia-crossref-links.md`
  (done 2026-11-21; was parked until stable URLs exist).
- **Today:** each book folder has its own Makefile. OpenStax books have
  `pdf`/`html`/`epub`/`dist`. **Trench has `pdf`/`html`/`epub` but no `dist`.** There is
  no root `Makefile`. `tools/build-web-editions.sh` builds `html epub` for the 16
  OpenStax books only (non-fatal per book, logs to `$LOGDIR`).
- One folder can produce several books (biology-bundle → `concepts-biology`,
  `biology-2e`, `biology-ap-courses`), so the targets are **per book folder** (17: 16
  OpenStax + 1 Trench).
- **Sizes (2026-11-07, `du` of existing `checkout/output/`):** ~4 GB total across the
  OpenStax folders, mostly EPUB (biology-2e.epub 392 MB). HTML dirs total ~253 MB, which
  looks too small to include the figures. **Verify** whether the web edition references
  images outside `output/<book>/`. If it does, the published site must copy them in.

## Limits that shaped the design (researched 2026-11-07)

- **GitHub Pages:** published site ≤ 1 GB, deploy ≤ 10 min (docs.github.com, "GitHub
  Pages limits"). This rules out putting the 4 GB of downloads on Pages.
- **GitHub Releases:** each asset < 2 GiB, ≤ 1000 assets per release, **no limit on
  total release size** (docs.github.com, "About releases"). The largest file,
  biology-2e.epub at 392 MB, fits easily.
- **GitHub Actions (hosted runners):** each *job* may run ≤ 6 hours; the free plan
  allows 20 concurrent jobs. So the tag workflow runs **one job per book folder** (a
  matrix): every book gets its own 6-hour budget and its own disk, and they run in
  parallel. **Verify:** the runner's free disk (the Fedora + TeX Live image plus one
  book's output must fit, and a "free disk space" step may be needed), that `podman` is
  present on `ubuntu-latest` (the book Makefiles call podman), and that impo is public.
  Private-repo Actions minutes are metered, and 17 TeX builds per tag would use them
  quickly.

## Design

**Local (the mvp-style one call):**

- Root `Makefile`: a pattern rule so `make anatomy-physiology` (the folder slug without
  `osbooks-`), `make elementary-differential-equations`, etc. each runs that folder's
  `make dist`. Also `make books` (all folders, via the script), `make list-books`, and
  `help`. No 17 hand-written stanzas: derive the list from `openstax/osbooks-*/` +
  `trench/*/`.
- Add `dist` to the Trench Makefile so every folder answers the same target.
- `tools/build-books.sh [book…]` generalizes `build-web-editions.sh` to all three
  formats and both families, keeping the non-fatal PASS/FAIL summary. Keep
  `build-web-editions.sh` as a two-line shim (or update its references in `CLAUDE.md`).
- `make release-assets BOOK=<slug>` copies that folder's PDFs + EPUBs into `dist/` with
  unambiguous names (`<book>.pdf`, `<book>.epub`).

**CI on tag push (`.github/workflows/release.yml`, a thin wrapper over make, like
mvp):**

1. Trigger: `push: tags: ['v*']`.
2. Job `books` (matrix over the 17 folder slugs, `fail-fast: false`): checkout →
   `make <slug>` → `make release-assets BOOK=<slug>` → `actions/upload-artifact` of
   `dist/`.
3. Job `release` (`needs: books`, `permissions: contents: write`):
   `actions/download-artifact` (merge all) → `softprops/action-gh-release@v2` with
   `files: dist/*`.
4. Each matrix job builds the shared toolchain image itself. If that dominates the run
   time, build it once in a first job and pass it to the others as a `podman save`
   artifact.
5. The maintainer cuts a release by `git tag vX.Y.Z && git push github vX.Y.Z`. This is
   the only step the workflow needs from him, and it only runs on GitHub (it cannot be
   tested locally until the first tag push).

**Pages (manual, host):** `make publish-pages` collects every book's HTML dir (plus
figures, per the verify item) into one staging dir with an index page linking each book
and its Release downloads, then runs `ghp-import -n -o -p` (`-n` writes `.nojekyll`;
`-o` keeps a single commit on the branch so it does not grow with every publish; `-p`
pushes). Where it pushes depends on open question 2. Because the tag job already builds
the HTML, adding an automatic Pages deploy to it later would be one extra step, if the
maintainer ever wants that.

## Plan

1. Root `Makefile` + Trench `dist` + `tools/build-books.sh`; build one book end to end
   with `make <slug>`, and record per-book build times here (they size the CI
   expectation).
2. Resolve the HTML-figures verify item and measure the real site size.
3. `make release-assets` + `.github/workflows/release.yml`; dry-run the make side
   locally (`make <slug> release-assets`) for two books.
4. Maintainer pushes a test tag (e.g. `v0.0.1`) and checks the Release. Fix whatever
   only GitHub reveals (disk, podman, timing).
5. `make publish-pages` once open question 2 is answered; then narrow
   `tasks/openstax-publish-books.md` to the cross-book links and un-park the IA-link
   task (both done 2026-11-21, archived under `tasks/archive/impo/2026/11/21/`).

## Progress (2026-11-07)

- **Added:** root `Makefile` (`make books`, `make <book>` for each of the 17 folders
  derived from the tree, `make list-books`, `make clean-output`, `help`);
  `tools/build-books.sh` (fetch if no checkout → `apply.sh` → `make dist` → collect into
  `output/`, non-fatal per folder, exit 1 if any failed, logs in `output/logs/`); `dist`
  in the Trench Makefile; root `.gitignore` (`/output/`);
  `.github/workflows/release.yml` (`list` job reads `make -s list-books` into the
  matrix; one `book` job per folder, `fail-fast: false`, frees ~30 GB of unused runner
  SDKs, runs `make <book>`, uploads `output/*.pdf` + `*.epub`; `release` job merges the
  artifacts and attaches them with `softprops/action-gh-release@v2`). README and
  `CLAUDE.md` document the one-call build.
- `tools/build-web-editions.sh` was left as it is (an HTML+EPUB validation sweep over
  the OpenStax books only); `build-books.sh` is the general builder.
- **The "too small" HTML mystery:** `html.sh` replaces each site's `media/` (and
  `exercises/`) with a symlink back into the checkout, to save ~100 MB per book. The
  collector copies with `cp -rL`, so each `output/<book>/` is self-contained (verified:
  `media/` is a real directory).
- **Verified locally (nested podman):**
  `make introduction-python-programming elementary-differential-equations` → `PASS` (69
  s) and `PASS` (113 s), giving `output/introduction-python-programming/` (96 MB site) +
  `.pdf` (6.4 MB) + `.epub` (5.4 MB) and `output/elementary-differential-equations/` (19
  MB site, its own `index.html`) + `.pdf` (5.5 MB) + `.epub` (9.5 MB). The first run
  also built the shared TeX Live image (~65 min, once). Nested gotcha: the image build
  had to be run by hand with `podman build --network=host` (nested `RUN dnf` dies with
  `pasta failed`); later `make image` steps cache-hit it.
- **Not verified here:** the full 17-folder `make books` (hours; the 15 untested folders
  use the same OpenStax path as the one that passed), and `release.yml` on GitHub (disk,
  podman on `ubuntu-latest`, timing). **Maintainer step:** push a test tag
  (`git tag v0.0.1 && git push github v0.0.1`) and check the Actions run and the
  Release; then this task can be archived.
- **Release on partial success (William Emerison Six <billsix@gmail.com>, 2026-11-07):**
  the `release` job runs `if: !cancelled() && needs.list.result == 'success'`, so the
  Release carries every book that built and a failed book is only a red matrix job (it
  no longer blocks the whole Release). If every book fails, `download-artifact` finds
  nothing and the job fails rather than publishing an empty Release. The per-book
  handoff artifacts use `retention-days: 1` (the Release holds the files; GitHub's
  default would keep the handoff copies 90 days). Branch `release-partial-books`.

## First Pages publish (planned 2026-12-14)

The maintainer asked (2026-12-14) what the first `make publish-pages` involves, whether
it can damage the user site `billsix.github.io`, and whether the publish, including
`ghp-import`, can run in a container instead of on the host.

### Findings (checked 2026-12-14)

- **The user site is not touched.** `tools/publish-pages.sh` runs
  `ghp-import --no-history --no-jekyll --force --push --remote github --branch gh-pages`.
  It force-pushes only impo's own `gh-pages` branch, which does not exist on GitHub yet
  (the GitHub API lists only `master`), so nothing gets overwritten. GitHub serves the
  result as a project site at `https://billsix.github.io/impo/`.
  `github.com/billsix/billsix.github.io` is never written to. Its top level has no
  `impo/` directory, which the project site would hide, and no `CNAME` file, which would
  move the project site to a custom domain. The `origin` remote on the maintainer's
  Pi is not pushed to.
- **The cost is size.** impo on GitHub grows by the published site (about 820 MB for
  the seven books in `tools/pages-books.txt`, one parentless commit that each publish
  replaces), and a plain clone of impo downloads it. This was accepted when the
  `gh-pages` layout was chosen on 2026-11-21.
- `https://billsix.github.io/` itself returns 404, while
  `https://billsix.github.io/modelviewprojection/` returns 200. It was like that before
  this work, and publishing impo does not change it.
- **State on 2026-12-14:** impo is public; Pages is not enabled (`has_pages: false`);
  there are no tags and no releases, so every book's download links return 404 until a
  `v*` tag is pushed. None of the seven published books are built in this tree
  (`output/` does not exist). Their folders are `prealgebra-bundle` (Prealgebra 2e,
  Elementary and Intermediate Algebra 2e), `college-algebra-bundle` and
  `calculus-bundle` (Volumes 1 to 3). The latest `checks` run on master failed; that
  does not block Pages, and this task does not cover it.

### Steps, as the scripts stand (host publish)

1. [HOST] `pip install ghp-import` (required).
2. `make prealgebra-bundle college-algebra-bundle calculus-bundle` (required; the slow
   step). Each folder builds PDF, EPUB and HTML of every volume it holds, including the
   ones not published. If the shared TeX Live image is not present, the first build
   makes it (about 65 minutes in 2026-11).
3. `DRY_RUN=1 make publish-pages` (recommended): stages `output/pages/`, refuses over
   1000 MB, no push. Open `output/pages/index.html`.
4. [HOST] `make publish-pages` (required).
5. GitHub, impo → Settings → Pages → "Deploy from a branch" → `gh-pages` / root
   (required, once).
6. Push a `v*` tag (optional for the site): the download links resolve once a release
   exists. A tag starts `release.yml`, which builds all 45 folders on Actions and has
   not yet run on GitHub.

### Proposal: run the publish in the toolchain container

This follows how github.com/billsix/geometricalgebra uploads to PyPI. In that repo,
`twine` is installed in the image and pinned, and the image holds no credential.
`make upload` runs on the host and mounts `~/.pypirc` read-only (`PYPIRC_MOUNT`, only
when the file exists). It also passes `-e TWINE_PASSWORD` through, and runs with `-it` so
twine can ask for a token when neither is given. The credential goes to the upload
target and to nothing else. The same arrangement for impo:

1. **Image:** add `ghp-import` to `openstax/tooling/requirements.in` and re-pin
   (`make update-pins`). The image also needs `git` and `openssh-clients`; today its
   base `dnf install` holds only make, which, findutils, python3 and pandoc. Add them
   in a **new small layer after the TeX Live layer**: adding them to the base layer
   would rebuild every layer after it, the TeX Live one included (about 65 minutes).
2. **Target:** `make publish-pages` runs `tools/publish-pages.sh` inside the toolchain
   image with the repo mounted read-write. ghp-import writes the `gh-pages` branch
   into impo's `.git` before it pushes.
3. **Identity:** mount `~/.gitconfig` read-only for the commit's author, the way
   github.com/billsix/runClaudeInContainer does (`GITCONFIG_MOUNT`).
4. **Credential.** The push goes to `git@github.com:billsix/impo.git`, so it needs SSH
   (or a token over HTTPS). There are three choices:
   - (a) Forward the host's ssh-agent socket (`$SSH_AUTH_SOCK`). The key never enters
     the container and there is no passphrase prompt. But while the container runs it
     can do anything the maintainer's key can do, on every repository.
   - (b) A deploy key just for impo (recommended). Make a new key and add it in impo →
     Settings → Deploy keys with write access. Store it at e.g. `~/.ssh/impo-pages`, and
     mount that file plus a `known_hosts` entry for github.com read-only, only when
     present. This is the closest match to `~/.pypirc`, and a leak reaches only impo.
     Mount the single files, never the whole `~/.ssh` with `:z`, which would relabel
     the host's `~/.ssh` for SELinux.
   - (c) A fine-grained GitHub token for impo only with Contents: write, passed as
     `-e GH_TOKEN` (the `TWINE_PASSWORD` counterpart) and pushed over HTTPS. It needs
     no ssh client or `known_hosts`, but the token expires and needs renewing.
5. **Who pushes:** the agent's sandbox has no SSH key, agent or GitHub host key (a
   `git ls-remote github` from it fails with "Host key verification failed"). Without
   further change, the agent does the image and Makefile change, the three-bundle build
   and `DRY_RUN=1 make publish-pages`. The maintainer runs `make publish-pages` on the
   host, which mounts the key into the container. For the agent to push as well,
   github.com/billsix/runClaudeInContainer would also have to mount the key into the
   sandbox.

Nothing in the proposal is implemented yet.

### Open questions (2026-12-14)

1. Which credential for the push: (a) the host ssh-agent, (b) a deploy key just for
   impo, or (c) a fine-grained token? Recommendation: (b).
2. Who runs the real push: the maintainer on the host through `make publish-pages`, or
   the agent from its sandbox (which needs the key mounted into runClaudeInContainer
   too)? Recommendation: the maintainer on the host, for the first publish.
3. Should the agent make the image and Makefile change (ghp-import pinned, `git` and
   `openssh-clients` in a layer after TeX Live, the in-container target) and start the
   three-bundle build? Recommendation: yes.
4. Push a `v*` tag the same night, or leave the download links at 404 for now?
   Recommendation: publish the site first; the tag is independent.

## Deferred (not in this task's scope)

- **`make publish-pages`** (manual ghp-import to GitHub Pages). When it is picked up,
  the first question is where the website's files live: (a) a new repo used only for the
  website (e.g. `billsix/openstax-books`, served at
  `billsix.github.io/openstax-books/`), or (b) a `gh-pages` branch inside impo (served
  at `billsix.github.io/impo/`, but every clone of impo then also downloads the
  website). The recommendation was (a), to keep impo small. **Decided 2026-11-21: (b), a
  `gh-pages` branch in impo** (William Emerison Six <billsix@gmail.com>); the work moved
  to `tasks/openstax-publish-books.md`, done 2026-11-21:
  `tasks/archive/impo/2026/11/21/openstax-publish-books.md`.
