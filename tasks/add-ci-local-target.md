# Add a local-only `make ci-local` target that runs every CI job

**Status:** in progress
**Priority:** 3
**Difficulty:** 2
**Part of:** github.com/billsix/runClaudeInContainer `tasks/run-ci-jobs-locally-before-merge.md` (the rule and the tool)

## BLUF

Vendor the shared `tools/ci_local.py` and add `make ci-local`. The target runs every `make` line in
`.github/workflows/`, with each image built without the layer cache, and prints a pass/fail summary
per job. Done means the target exists and one full run is recorded here.

## Context

- `checks.yml` runs `make type-check` in `openstax/tooling`. `release.yml` builds every book from a matrix and publishes a release on a tag; none of its steps is a plain `make` line, and the target skips it by name so the summary says why.
- The tool's rules (what it runs, what it reports as not run, `BUILDAH_LAYERS=false`) are in
  runClaudeInContainer `tasks/reference/git-workflow-conventions.md`, "Run every CI job locally before
  asking to merge".

## Plan

1. Copy `tools/ci_local.py` byte-identically from the canonical.
2. Add the `ci-local` target.
3. Run `make ci-local` and record the summary and timings.
