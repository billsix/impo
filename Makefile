# impo root Makefile — build the books in one call, the way modelviewprojection's
# `make docs` builds its book: every format (PDF, HTML web edition, EPUB), collected
# into output/ at the repo root. The per-book work stays in each book folder's own
# Makefile (`make dist`); this file only fans out and collects, via
# tools/build-books.sh.
#
#   make books                  every book folder -> output/
#   make anatomy-physiology     one folder (any name from `make list-books`)
#   make list-books             the folder names this accepts
#   make publish-pages          [HOST] push the built HTML to the gh-pages branch

.DEFAULT_GOAL := help

# Book folder names: openstax/osbooks-<name> (listed without the osbooks- prefix)
# and trench/<name>. Derived from the tree, so a new book folder needs no edit here.
OPENSTAX_BOOKS := $(patsubst openstax/osbooks-%/Makefile,%,$(wildcard openstax/osbooks-*/Makefile))
TRENCH_BOOKS   := $(patsubst trench/%/Makefile,%,$(wildcard trench/*/Makefile))
BOOKS          := $(OPENSTAX_BOOKS) $(TRENCH_BOOKS)

.PHONY: help books list-books clean-output publish-pages $(BOOKS)

# Lists each target whose line carries a "## description" comment, such as
# "image: ## Build the image". The pattern matches a target name (letters, digits,
# "_", "-") and a colon, then "## " and the text; awk splits each match at
# ":...## " into the name and the description.
help: ## Show this help
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-22s\033[0m %s\n", $$1, $$2}'
	@echo "  <book>                 build one book folder -> output/ (names: make list-books)"

books: ## Build every book (PDF + HTML + EPUB) into output/ — the one-call build
	bash tools/build-books.sh

$(BOOKS):
	bash tools/build-books.sh $@

list-books: ## List the book folder names `make <book>` accepts
	@printf '%s\n' $(BOOKS)

publish-pages: ## [HOST] Publish the sites tools/pages-books.txt lists to gh-pages (BOOKS="a b" others, DRY_RUN=1 stage only)
	bash tools/publish-pages.sh

clean-output: ## Remove the collected output/ tree (book folders' own outputs are kept)
	rm -rf output

# Every `make` line in .github/workflows/, run here the way CI runs it, each
# image built without the layer cache, then a PASS/FAIL line per job. Local only:
# no workflow calls it. tools/ci_local.py reads the workflow files each run, so a
# new CI job needs no change here. Run it before asking to merge; CACHED=1 reuses
# the layer cache for a quick rerun. Rule: github.com/billsix/runClaudeInContainer
# tasks/reference/git-workflow-conventions.md.
.PHONY: ci-local
CONTAINER_CMD ?= $(shell command -v podman >/dev/null 2>&1 && echo podman || echo docker)
# Only where the cgroup tree is read-only (an older host stack); elsewhere a nested run keeps
# its cgroup, so --memory, --cpus, --pids-limit and podman stats work.
PODMAN_RUN_FLAGS ?= $(if $(filter 1,$(NESTED_PODMAN)),$(if $(shell test -w /sys/fs/cgroup/cgroup.subtree_control || echo ro),--cgroups=disabled))

.PHONY: format-markdown
format-markdown: ## Rewrap the repo's Markdown to 88 columns (mdformat in the openstax/tooling image; .mdformat.toml)
	$(MAKE) -C openstax/tooling image
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm --entrypoint /bin/bash \
		-v $(CURDIR):/markdown:z -w /markdown osbook-tooling \
		openstax/tooling/entrypoint/format-markdown.sh

.PHONY: check-format-markdown
check-format-markdown: format-markdown ## (CI) rewrap the Markdown, then fail if it changed any tracked file
	git diff --exit-code

ci-local: ## (local only) Run every CI job's make commands, images built fresh (CACHED=1 reuses the cache)
	python3 tools/ci_local.py $(if $(filter 1,$(CACHED)),--cached) --skip release.yml='builds every book and publishes a GitHub Release on a tag'
