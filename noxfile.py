#!/usr/bin/env -S uv run --script --quiet
# Copyright (c) 2023 - 2026 Chair for Design Automation, TUM
# Copyright (c) 2025 - 2026 Munich Quantum Software Company GmbH
# All rights reserved.
#
# SPDX-License-Identifier: MIT
#
# Licensed under the MIT License

# /// script
# dependencies = [
#   "nox>=2026.10.20",
#   "mqt-nox~=1.0.2",
# ]
# ///

"""Nox sessions."""

from __future__ import annotations

import mqt.nox
import nox

nox.needs_version = ">=2026.10.20"
nox.options.default_venv_backend = "uv"

PYPROJECT = nox.project.load_toml("pyproject.toml")
PYTHON_VERSIONS = nox.project.python_versions(PYPROJECT)


@nox.session(reuse_venv=True, default=True)
def lint(session: nox.Session) -> None:
    """Run the linter."""
    mqt.nox.lint(session)


@nox.session(python=PYTHON_VERSIONS, reuse_venv=True, default=True)
def tests(session: nox.Session) -> None:
    """Run the test suite."""
    mqt.nox.tests(session)


@nox.session(python=PYTHON_VERSIONS, reuse_venv=True, default=True)
def minimums(session: nox.Session) -> None:
    """Test the minimum versions of dependencies."""
    mqt.nox.minimums(session)


@nox.session(python=PYTHON_VERSIONS, reuse_venv=True)
def qiskit(session: nox.Session) -> None:
    """Test against Qiskit's main branch."""
    mqt.nox.tests(session, extra_deps=["qiskit @ git+https://github.com/Qiskit/qiskit.git"])


@nox.session(python="3.14", reuse_venv=True)
def docs(session: nox.Session) -> None:
    """Build the docs.

    Use "--non-interactive" to avoid serving. Pass "-b linkcheck" to check links.
    """
    mqt.nox.docs(session)


if __name__ == "__main__":
    nox.main()
