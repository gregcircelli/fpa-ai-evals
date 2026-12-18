from __future__ import annotations

from pathlib import Path

import pytest

from fpa_evals import cases as C
from fpa_evals import runs


@pytest.fixture(scope="session")
def all_cases() -> list[C.Case]:
    return C.generate_cases()


@pytest.fixture(scope="session")
def workspace(tmp_path_factory) -> dict[str, Path]:
    """A temporary repo-like workspace with cases and both baseline runs."""
    root = tmp_path_factory.mktemp("ws")
    cases_dir, runs_dir = root / "cases", root / "runs"
    C.write_cases(C.generate_cases(), cases_dir)
    runs.run_baseline("template", cases_dir, runs_dir)
    runs.run_baseline("sloppy", cases_dir, runs_dir)
    return {"root": root, "cases": cases_dir, "runs": runs_dir}


def case_of(all_cases, template: str) -> C.Case:
    return next(c for c in all_cases if c.template == template)
