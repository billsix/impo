# Dockerfile -- the study/ family image: the shared OpenStax toolchain image
# (Fedora 45 + TeX Live + pandoc + the house LaTeX class; built from
# ../openstax/tooling by `make image` and tagged osbook-study-base) plus sympy,
# which checks every answer in the question bank and the cliff notes.
ARG BASE=localhost/osbook-study-base:latest
FROM ${BASE}

# sympy and its LaTeX parsers (the antlr runtime and lark, which parse_latex
# loads) go into the base image's /venv (first on PATH), at the versions the
# problem-notebook image pins in notebooks/constraints.txt, so the gate and the
# notebooks check answers with the same sympy. Fedora's python3-sympy would land
# in the system site-packages, which the venv does not see.
RUN --mount=type=bind,source=notebooks/constraints.txt,target=/tmp/constraints.txt \
    /venv/bin/pip install --no-cache-dir --force-reinstall \
        -c /tmp/constraints.txt sympy antlr4-python3-runtime lark

WORKDIR /impo/study
