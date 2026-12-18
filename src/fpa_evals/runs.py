"""Runs: collections of responses (one response.md per case) stored under runs/<name>/.

Built-in baselines write their responses directly. External responses come in through
export (prompts only, written to a folder outside the repo) and import.
"""
from __future__ import annotations

import shutil
from pathlib import Path

import yaml

from . import baselines
from .cases import load_case_ids, load_key, load_report

BASELINES = ("template", "sloppy")
EXPORT_README = """FP&A AI evals: blind response set
=================================

Each case_NNN folder holds a prompt.md: a synthetic monthly variance report plus
instructions. There are no answer keys in this folder, on purpose.

For each case folder, read prompt.md and write your commentary to response.md in the
same folder. Follow the instructions at the end of each prompt. Work on each case on its
own, using only the figures in that case's report.

When every folder has a response.md, import and score from the harness repo:

    python -m fpa_evals import --from "{out}" --name <run-name>
"""


class RunImportError(ValueError):
    """Raised when an import folder doesn't match the case set."""


def find_repo_root(start: Path) -> Path | None:
    for p in [start.resolve(), *start.resolve().parents]:
        if (p / "pyproject.toml").exists() and (p / "src" / "fpa_evals").exists():
            return p
    return None


def run_baseline(model: str, cases_dir: Path, runs_dir: Path, name: str | None = None) -> Path:
    if model not in BASELINES:
        raise ValueError(f"unknown baseline {model!r}; choose from {', '.join(BASELINES)}")
    out = runs_dir / (name or model)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    log: dict[str, list] = {}
    for cid in load_case_ids(cases_dir):
        report = load_report(cases_dir, cid)
        if model == "template":
            text = baselines.template_response(report)
        else:
            text, errors = baselines.sloppy_response(report, load_key(cases_dir, cid), cid)
            log[cid] = errors
        (out / cid).mkdir()
        (out / cid / "response.md").write_text(text, encoding="utf-8")
    if model == "sloppy":
        (out / "seeded_errors.yaml").write_text(yaml.safe_dump(log, sort_keys=True), encoding="utf-8")
    return out


def export_prompts(cases_dir: Path, out: Path) -> list[Path]:
    """Write only the prompt files (and a README.txt) to a folder outside the repo."""
    out = out.expanduser().resolve()
    root = find_repo_root(cases_dir)
    if root is not None and (out == root or root in out.parents):
        raise ValueError(f"export folder {out} is inside the harness repo ({root}); "
                         "choose a folder outside it so the answering session can't see answer keys")
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for cid in load_case_ids(cases_dir):
        (out / cid).mkdir(exist_ok=True)
        dest = out / cid / "prompt.md"
        shutil.copyfile(cases_dir / cid / "prompt.md", dest)
        written.append(dest)
    (out / "README.txt").write_text(EXPORT_README.format(out=out), encoding="utf-8")
    return written


def import_responses(src: Path, name: str, cases_dir: Path, runs_dir: Path) -> Path:
    """Copy each case's response.md into runs/<name>/. Rejects missing or extra case folders."""
    src = src.expanduser()
    if not src.is_dir():
        raise RunImportError(f"import folder not found: {src}")
    if name in BASELINES:
        raise RunImportError(f"run name {name!r} is reserved for a built-in baseline")
    expected = set(load_case_ids(cases_dir))
    present = {p.name for p in src.iterdir() if p.is_dir()}
    with_response = {c for c in present if (src / c / "response.md").is_file()}
    extra = sorted(present - expected)
    missing_dirs = sorted(expected - present)
    missing_resp = sorted((expected & present) - with_response)
    problems = []
    if missing_dirs:
        problems.append(f"missing case folders: {', '.join(missing_dirs)}")
    if missing_resp:
        problems.append(f"case folders without response.md: {', '.join(missing_resp)}")
    if extra:
        problems.append(f"extra folders that are not cases: {', '.join(extra)}")
    if problems:
        raise RunImportError(f"cannot import {src}: " + "; ".join(problems))
    out = runs_dir / name
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for cid in sorted(expected):
        (out / cid).mkdir()
        shutil.copyfile(src / cid / "response.md", out / cid / "response.md")
    return out


def load_run(name: str, runs_dir: Path) -> dict[str, str]:
    d = runs_dir / name
    if not d.is_dir():
        raise FileNotFoundError(f"run not found: {d}")
    return {p.parent.name: p.read_text(encoding="utf-8") for p in sorted(d.glob("case_*/response.md"))}


def load_seeded_errors(name: str, runs_dir: Path) -> dict[str, list]:
    p = runs_dir / name / "seeded_errors.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}
