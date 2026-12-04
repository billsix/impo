# Dockerfile -- the problem-notebook image: the study image (TeX Live, pandoc,
# osbook.cls, sympy; ../Dockerfile) plus Jupyter (nbconvert/nbclient/ipykernel),
# jupytext and ePiX, the maintainer's C++ figure library
# (github.com/billsix/epix-mirror), built from source at EPIX_COMMIT with its
# Python front-end, the way github.com/billsix/geometricalgebra's image builds it.
#
# Every Python package goes into /venv with pip, pinned by constraints.txt (also
# the ones Fedora ships), so the notebooks' kernel and the jupyter scripts all
# run the venv's copies.
ARG BASE=localhost/impo-study:latest
FROM ${BASE}

# The commit of epix-mirror to build (the same pin as geometricalgebra's image).
ARG EPIX_COMMIT=5f7a8c29f86c26dcc9fc1670cc99b0b32878a399

RUN --mount=type=bind,source=entrypoint/install-epix-deps.sh,target=/usr/local/bin/install-epix-deps.sh \
    --mount=type=cache,target=/var/cache/libdnf5 \
    --mount=type=cache,target=/var/lib/dnf \
    /usr/local/bin/install-epix-deps.sh && \
    dnf clean dbcache

# pip's check for a newer pip needs the network; the notebook runs are offline.
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
COPY requirements.in constraints.txt /opt/notebooks/
# /venv comes from the base image (the toolchain's pinned gate tools and sympy);
# these packages join it.
RUN --mount=type=cache,target=/root/.cache/pip \
    /venv/bin/pip install --force-reinstall -c /opt/notebooks/constraints.txt \
        -r /opt/notebooks/requirements.in && \
    /venv/bin/python -m ipykernel install --sys-prefix --name python3

RUN --mount=type=bind,source=entrypoint/install-epix.sh,target=/usr/local/bin/install-epix.sh \
    --mount=type=cache,target=/root/.cache/pip \
    CONSTRAINTS=/opt/notebooks/constraints.txt EPIX_COMMIT="$EPIX_COMMIT" \
    /usr/local/bin/install-epix.sh

ENV PATH=/venv/bin:$PATH
WORKDIR /impo/study
