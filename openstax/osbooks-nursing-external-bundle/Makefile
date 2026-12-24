# Makefile -- OpenStax Nursing (Pharmacology, Nutrition and Population Health for Nurses) LaTeX port (imps).
#
# Thin, per the imps OpenStax family contract (../CLAUDE.md): the shared
# toolchain lives in ../tooling/. The container image is built from
# ../tooling/Dockerfile (context ../tooling) and every target runs it against the
# fetched-and-overlaid book checkout, bind-mounted at the fixed path /book.
#
# First run:  ./fetch.sh && make dist   (every build runs ./apply.sh itself)

.DEFAULT_GOAL := help

CONTAINER_CMD ?= $(shell command -v podman >/dev/null 2>&1 && echo podman || echo docker)
# One image for every book folder and the trench book: they all build it from
# ../tooling/Dockerfile, so one name means one image, current or not.
CONTAINER_NAME = impo-openstax-toolchain

TOOLING  = ../tooling
CHECKOUT = checkout

# The overlay stamp. Its rule runs ./apply.sh before every build, so a toolchain
# edit in ../tooling/ always reaches the checkout; apply.sh touches the stamp only
# when it copied something, so an unchanged toolchain forces no reconvert.
APPLIED = $(CHECKOUT)/.applied

# Extra flags for every container `run`. Auto-set when running nested inside a
# runClaudeInContainer/runCrushInContainer sandbox (which exports NESTED_PODMAN=1,
# making --cgroups=disabled apply so podman-in-podman works); empty -- and
# byte-identical behavior -- on a normal host. Overridable:
#   make dist PODMAN_RUN_FLAGS='--cgroups=disabled --network=host'
# On `run` lines only, never `build` (podman build rejects --cgroups).
# Only where the cgroup tree is read-only (an older host stack); elsewhere a nested run keeps
# its cgroup, so --memory, --cpus, --pids-limit and podman stats work.
PODMAN_RUN_FLAGS ?= $(if $(filter 1,$(NESTED_PODMAN)),$(if $(shell test -w /sys/fs/cgroup/cgroup.subtree_control || echo ro),--cgroups=disabled))

# Mount the book checkout at /book, plus the shared entrypoint scripts over
# /usr/local/bin so a toolchain edit takes effect without an image rebuild
# (html-single.sh and fetch-exercises.sh are NOT baked into the image, so they
# rely on these mounts). :Z relabels for SELinux.
FILES_TO_MOUNT = \
	-v "$(shell pwd)/$(CHECKOUT)":/book/:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/shell.sh":/usr/local/bin/shell.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/pdf.sh":/usr/local/bin/pdf.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/convert.sh":/usr/local/bin/convert.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/html.sh":/usr/local/bin/html.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/html-single.sh":/usr/local/bin/html-single.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/epub.sh":/usr/local/bin/epub.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/fetch-exercises.sh":/usr/local/bin/fetch-exercises.sh:Z \
	-v "$(shell pwd)/$(TOOLING)/entrypoint/format.sh":/usr/local/bin/format.sh:Z

# impo provenance for the converter's "About This Edition" colophon: the impo repo
# HEAD + build date, captured on the host and passed into the container (convert.py
# reads IMPO_COMMIT / IMPO_BUILD_DATE from the env). See
# ../../tasks/archive/impo/2026/09/19/openstax-about-this-edition-colophon.md.
IMPO_COMMIT ?= $(shell git rev-parse HEAD 2>/dev/null)
IMPO_BUILD_DATE ?= $(shell date +%Y-%m-%d)
IMPO_PROVENANCE = -e IMPO_COMMIT="$(IMPO_COMMIT)" -e IMPO_BUILD_DATE="$(IMPO_BUILD_DATE)" \
	$(if $(OSBOOK_DOWNLOAD_BASE),-e OSBOOK_DOWNLOAD_BASE="$(OSBOOK_DOWNLOAD_BASE)") \
	$(if $(OSBOOK_SITE_BASE),-e OSBOOK_SITE_BASE="$(OSBOOK_SITE_BASE)")

RUN = $(CONTAINER_CMD) run --rm $(PODMAN_RUN_FLAGS) $(IMPO_PROVENANCE) $(FILES_TO_MOUNT) \
	--entrypoint /bin/bash $(CONTAINER_NAME)

# Every CNXML input the converter reads; a change re-triggers convert. Guarded
# with 2>/dev/null so a pre-fetch `make` (no checkout/ yet) doesn't error.
CNXML_SOURCES := $(shell find $(CHECKOUT)/collections $(CHECKOUT)/modules -type f \
	\( -name '*.cnxml' -o -name '*.collection.xml' \) 2>/dev/null)

.PHONY: image-export image-import all image apply shell pdf convert html html-single epub dist fetch-exercises \
	format test clean help FORCE

all: image pdf ## Build the image and the collection PDF

dist: pdf epub html ## Build every output format (PDF, EPUB, HTML)

image: ## Build the shared toolchain image (context ../tooling)
	$(CONTAINER_CMD) build -t $(CONTAINER_NAME) $(TOOLING)

apply: $(APPLIED) ## Overlay ../tooling/ onto checkout/ (every build target does this itself)

$(APPLIED): FORCE
	./apply.sh

FORCE:

shell: image $(APPLIED) ## Interactive shell in the build container (book at /book)
	$(CONTAINER_CMD) run -it --rm $(PODMAN_RUN_FLAGS) $(FILES_TO_MOUNT) \
		$(CONTAINER_NAME) /usr/local/bin/shell.sh

pdf: image $(CHECKOUT)/latex/.converted ## Build the collection master PDF into checkout/output/
	$(RUN) /usr/local/bin/pdf.sh

# Stamp guarding the generated tex: reconvert only when a CNXML source is newer
# or the overlay changed. Order-only '| image' builds the image first without
# coupling the stamp to the image's (phony) state.
$(CHECKOUT)/latex/.converted: $(CNXML_SOURCES) $(APPLIED) $(TOOLING)/entrypoint/convert.sh | image
	$(RUN) /usr/local/bin/convert.sh
	@touch $@

convert: $(CHECKOUT)/latex/.converted ## Regenerate the LaTeX masters/sections when the CNXML changed

html: image $(CHECKOUT)/latex/.converted ## Build the multipage HTML web edition -> checkout/output/<master>/
	$(RUN) /usr/local/bin/html.sh

html-single: image $(CHECKOUT)/latex/.converted ## Build the legacy single-file HTML -> checkout/output/<master>.html
	$(RUN) /usr/local/bin/html-single.sh

epub: image $(CHECKOUT)/latex/.converted ## Build the EPUB edition -> checkout/output/<master>.epub
	$(RUN) /usr/local/bin/epub.sh

fetch-exercises: image $(APPLIED) ## Download os-embed exercises (network; anatomy has none -> no-op)
	$(RUN) /usr/local/bin/fetch-exercises.sh

format: image $(APPLIED) ## (container) ruff --fix + ruff format + ty check over tools/*.py
	$(RUN) /usr/local/bin/format.sh

test: image $(APPLIED) ## (container) run the converter unit tests + tools/ doctests (pytest)
	$(RUN) -c 'cd /book && python3 -m pytest -q'

image-export: ## Save the built image to a timestamped tar here (the toolchain, kept for offline builds)
	$(CONTAINER_CMD) save $(CONTAINER_NAME) -o $(CONTAINER_NAME)-$(shell date +%m-%d-%Y_%H-%M-%S).tar

image-import: ## Load an image tar: make image-import FILE=foo.tar
	@test -n "$(FILE)" || { echo 'usage: make image-import FILE=foo.tar' >&2; exit 1; }
	$(CONTAINER_CMD) load -i $(FILE)

clean: ## Remove build artifacts (checkout/output and the convert stamp)
	rm -rf $(CHECKOUT)/output/* $(CHECKOUT)/latex/.converted

# Lists each target whose line carries a "## description" comment, such as
# "image: ## Build the image". The pattern matches a target name (letters, digits,
# "_", "-") and a colon, then "## " and the text; awk splits each match at
# ":...## " into the name and the description.
help: ## Show this help
	@grep --extended-regexp '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'
