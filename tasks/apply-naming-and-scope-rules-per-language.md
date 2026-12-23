# Apply the naming and scope rules, per language (Python, bash, JavaScript)

**Completed:** 2026-12-23 (William Emerison Six <billsix@gmail.com>), by the agent in an
overnight batch. Created 2026-11-25 as one of the per-repository tasks of
github.com/billsix/towersofhanoi
`tasks/apply-naming-and-scope-rules-per-language-across-repositories.md`.

## The rules

Five naming and scope rules, written per language in the coding standards of
github.com/billsix/runClaudeInContainer `tasks/reference/` (`python-coding-standard.md`,
"Inline a value used once" and "What earns an extraction"; `shell-and-gate-scripts.md`,
"Names and scope in bash"; `javascript-coding-standard.md`, "locals and helpers").

## Scope

Swept: `openstax/tooling/tools/`, `study/`, `tools/`, and the scripts and `tools/` of
`trench/elementary-differential-equations/`. Left out, by the agent at its discretion:
the books' content; the exercise-fetch script, which could not be run to check a change;
`tools/ci_local.py` and the two ePiX install scripts, copies whose originals are in
other repositories; `tasks/adhoc/`; and `openstax/tooling/entrypoint/`, done in the
fleet pass of 2026-11-26. The 45 `fetch.sh` and `apply.sh` copies were judged on
`tools/book-template/` and needed nothing.

## What changed

- **`convert.py`:** inlined values read once in `_slugs`, `get_title`,
  `render_equation`, `convert_module` and `convert_collection` (`fs`, `t`, `unnful`,
  `referenced`, `path`, `cpath`, `tree`), the loop bound `n` in the two depth-0
  scanners, and `sec_cmd`, an alias of `MODULE_CMD`.
- **Other Python:** `top` in `check_links.py`, `problems` in `literacy.py`, `digits` in
  `solver.py`, `deduplicated` in `web-edition-sizes.py`, `attrs` in `split_html.py`; in
  `study/tools/problems.py`, `section_order` moved inside `sections`, its only caller.
- **bash:** in `tools/build-books.sh`, `resolve` and `collect` declare their loop
  variables `local`.

## What was left alone

- **One-caller Python helpers:** the converter's are its rendering steps, one per CNXML
  or MathML construct, and several are named in the tests; the study, trench and web
  tools' name a stage of their pipeline (`choices_line`, `parse_chapter`,
  `render_page`). Nesting them would move most of a file into its caller.
- **Single-use Python locals:** values of several lines; the parts of a LaTeX or HTML
  string named before it is assembled (`opt`, `lab`, `colspec`, `grid`, `capline`);
  globals saved and restored (`prev`, `prev_wrap`); text converted before its output
  file is opened, so that a failure leaves the old file; the tests' inputs.
- **bash:** settings (`REMOTE`, `TITLE`, `SUBTITLE`) and command output read on the next
  line.
- **JavaScript:** the functions in `osbook-web.js` that `init` calls, which are the list
  of what the page does, and `ctx` in `check-mobile.js`, which would need one `await`
  inside another.

## Verification

- **The converter:** `tools/compare-converter-output.sh` converted all 45 fetched book
  folders with the old and the new `convert.py`; no generated LaTeX file differed. The
  edited toolchain makes each checkout reconvert at its next build, which the 2026-12-22
  toolchain commit had already made due.
- **The tooling gate** (`check-tools.sh`: ruff, annotations, `ty`, 83 tests) and the
  trench tools' ruff and `ty` pass in the existing `osbook-tooling` image.
- **study/:** the gate ran in the existing `impo-openstax-toolchain` image with the
  pinned sympy added. Lint, annotations, `ty`, 24 tests, every bank and cliff-notes
  answer and the exported JSON pass. `ruff format --check` fails on one line of
  `study/tools/notebooks.py`, a file this work did not touch; the comment `32f8565f`
  (2026-12-22) added there made ruff want a line break, and CI does not run this gate.
  The literacy documents and every parsed section of the eight problem books are the
  same as before.
- **The other tools,** old against new: `web-edition-sizes.py` on the 71 built sites,
  `split_html.py` on the converted Trench book, `check_links.py` on a small site with
  broken links, and `build-books.sh`'s two functions on made-up book folders, all the
  same. No book was built.
- **`make ci-local`**, images built fresh: `type-check` passed. The Markdown job failed
  because it ends in `git diff` and this record was not committed yet; its two steps
  (`format-markdown.sh` in the image that run built, then `git diff --exit-code`) were
  run again on the committed branch and passed.
