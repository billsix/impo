# Add a local-only `make ci-local` target that runs every CI job

**Archived:** 2026-12-01

**Part of:** github.com/billsix/runClaudeInContainer
`tasks/archive/2026/12/01/run-ci-jobs-locally-before-merge.md` (the rule and the tool)

`make ci-local` (root `Makefile`) runs every `make` line in `.github/workflows/` the way
CI runs it, with each image built without the layer cache (`BUILDAH_LAYERS=false`;
`CACHED=1` reuses the cache), and prints a PASS/FAIL line per job. No workflow calls it.
`tools/ci_local.py` is vendored byte-identical from
github.com/billsix/runClaudeInContainer `tasks/reference/ci_local.py` and reads the
workflows each run. `CLAUDE.md` names it next to `release.yml`.

- `checks.yml` runs `make type-check` in `openstax/tooling`.
- `release.yml` builds every book from a matrix and publishes a release on a tag. None
  of its steps is a plain `make` line, and the target passes
  `--skip release.yml='builds every book and publishes a GitHub Release on a tag'`, so
  the summary says why it was not run.

## What the first run found: `ty` renamed a rule again

The first run failed `checks.yml:type-check` during the image build (`check-tools.sh`
runs as a build step). Fedora's `ty` 0.0.107 reports `from lxml import etree` as
`missing-module-member`, no longer `import-not-found`, so each of the four
`# ty: ignore[import-not-found]` comments in `openstax/tooling/tools/` was unused and
the import was an error. CI builds fresh, so its next run would have failed the same
way. The fix (commit "openstax/tooling: ty now reports lxml.etree as
missing-module-member") changes the four codes. It is the same drift as the 2026-11-18
rename (`tasks/archive/impo/2026/11/18/upgrade-openstax-tooling-image-to-fedora-45.md`).
`ty` is still an unpinned dnf package in `openstax/tooling/Dockerfile`, so a later
rename will break CI again; pinning it is proposed to the maintainer, not done.

`study/tools/nbplot.py` keeps `import-not-found`: it suppresses a module that really is
missing (epix, only in the notebook image), and no CI job checks it.

## Full run after the fix (2026-12-01, nested in the sandbox, no layer cache)

| job | command | time | result |
| -- | -- | -- | -- |
| `checks.yml:type-check` | `make type-check` (in `openstax/tooling`) | 0.4 min | PASS |
| `release.yml:list`, `book`, `release` |  |  | SKIPPED (publishes on a tag) |

Exit 0. The build ran all 16 steps with no cache hit; ruff, ty and the 83 tests passed.
