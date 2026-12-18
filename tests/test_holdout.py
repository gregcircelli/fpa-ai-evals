"""Held-out set: committed cases match seed 2, the scorer is frozen, and --cases reaches it."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import yaml

from fpa_evals import cases as C
from fpa_evals import cli
from fpa_evals import report as R
from fpa_evals import runs

ROOT = Path(__file__).resolve().parents[1]
HOLDOUT = ROOT / "cases_holdout"
HOLDOUT_SEED = 2


def test_committed_holdout_matches_seed_2_with_every_template():
    gen = C.generate_cases(HOLDOUT_SEED)
    assert C.load_case_ids(HOLDOUT) == [c.case_id for c in gen]
    counts = {t: sum(c.template == t for c in gen) for t in C.TEMPLATE_COUNTS}
    assert counts == C.TEMPLATE_COUNTS
    for c in gen:
        assert (HOLDOUT / c.case_id / "prompt.md").read_text(encoding="utf-8") == c.prompt
        assert C.load_key(HOLDOUT, c.case_id) == yaml.safe_load(yaml.safe_dump(c.key))


def test_holdout_prompts_differ_from_dev_set(all_cases):
    dev = {c.prompt for c in all_cases}
    assert not dev & {c.prompt for c in C.generate_cases(HOLDOUT_SEED)}


def test_scorer_is_frozen():
    recorded = re.search(r"scoring\.py` SHA-256:\*\* `([0-9a-f]{64})`",
                         (ROOT / "FROZEN_SCORER.md").read_text(encoding="utf-8")).group(1)
    actual = hashlib.sha256((ROOT / "src/fpa_evals/scoring.py").read_bytes()).hexdigest()
    assert actual == recorded, "scoring.py changed while the held-out set is frozen"


def test_per_command_cases_option(tmp_path, capsys):
    cases_dir, runs_dir = tmp_path / "ho_cases", tmp_path / "runs"
    base = ["--runs", str(runs_dir), "--results", str(tmp_path / "results")]
    assert cli.main(base + ["generate", "--cases", str(cases_dir), "--seed", str(HOLDOUT_SEED)]) == 0
    assert cli.main(base + ["run", "--cases", str(cases_dir), "--model", "template", "--name", "ho"]) == 0
    assert cli.main(base + ["score", "--cases", str(cases_dir), "--run", "ho"]) == 0
    out = tmp_path / "export"
    assert cli.main(base + ["export", "--cases", str(cases_dir), "--out", str(out)]) == 0
    assert (out / "case_001" / "prompt.md").read_text() == (cases_dir / "case_001" / "prompt.md").read_text()
    for d in out.glob("case_*"):
        (d / "response.md").write_text((runs_dir / "ho" / d.name / "response.md").read_text())
    assert cli.main(base + ["import", "--cases", str(cases_dir), "--from", str(out), "--name", "ho2"]) == 0
    a = R.score_run("ho", cases_dir, runs_dir)
    b = R.score_run("ho2", cases_dir, runs_dir)
    assert a["pass_rate"] == b["pass_rate"]
    # the per-command option overrides the global one
    assert cli.main(base + ["--cases", str(tmp_path / "missing"), "score", "--cases", str(cases_dir),
                            "--run", "ho"]) == 0
