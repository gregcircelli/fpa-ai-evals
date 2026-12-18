"""Export/import, scorecards, compare and reproducibility. Everything runs in temp folders."""
from __future__ import annotations

import shutil

import pytest
from openpyxl import load_workbook

from fpa_evals import cli
from fpa_evals import report as R
from fpa_evals import runs


def test_export_writes_no_answer_keys(workspace, tmp_path):
    out = tmp_path / "export"
    written = runs.export_prompts(workspace["cases"], out)
    assert len(written) == 40
    files = {p.name for p in out.rglob("*") if p.is_file()}
    assert files == {"prompt.md", "README.txt"}
    assert not list(out.rglob("answer_key*")) and not list(out.rglob("report.yaml"))


def test_export_refuses_a_folder_inside_the_repo(tmp_path):
    repo = tmp_path / "repo"
    (repo / "src" / "fpa_evals").mkdir(parents=True)
    (repo / "pyproject.toml").write_text("")
    from fpa_evals import cases as C
    C.write_cases(C.generate_cases()[:2], repo / "cases")
    with pytest.raises(ValueError, match="inside the harness repo"):
        runs.export_prompts(repo / "cases", repo / "exports" / "run1")


def _dummy_responses(workspace, tmp_path, source_run="template"):
    out = tmp_path / "answers"
    runs.export_prompts(workspace["cases"], out)
    for p in (workspace["runs"] / source_run).glob("case_*/response.md"):
        shutil.copyfile(p, out / p.parent.name / "response.md")
    return out


def test_export_import_score_end_to_end(workspace, tmp_path):
    src = _dummy_responses(workspace, tmp_path)
    runs_dir = tmp_path / "runs"
    shutil.copytree(workspace["runs"], runs_dir)
    runs.import_responses(src, "dummy", workspace["cases"], runs_dir)
    imported = R.score_run("dummy", workspace["cases"], runs_dir)
    template = R.score_run("template", workspace["cases"], runs_dir)
    assert imported["summary"] == template["summary"] and imported["pass_rate"] == template["pass_rate"] == 77.5


def test_import_rejects_missing_and_extra(workspace, tmp_path):
    src = _dummy_responses(workspace, tmp_path)
    (src / "case_003" / "response.md").unlink()
    shutil.rmtree(src / "case_004")
    (src / "case_999").mkdir()
    (src / "notes").mkdir()
    with pytest.raises(runs.RunImportError) as exc:
        runs.import_responses(src, "bad", workspace["cases"], tmp_path / "runs")
    msg = str(exc.value)
    assert "missing case folders: case_004" in msg
    assert "case folders without response.md: case_003" in msg
    assert "extra folders that are not cases: case_999, notes" in msg
    assert not (tmp_path / "runs" / "bad").exists()


def test_import_rejects_reserved_name(workspace, tmp_path):
    src = _dummy_responses(workspace, tmp_path)
    with pytest.raises(runs.RunImportError, match="reserved"):
        runs.import_responses(src, "template", workspace["cases"], tmp_path / "runs")


def test_scores_are_reproducible(workspace, tmp_path):
    a = R.score_run("sloppy", workspace["cases"], workspace["runs"])
    b = R.score_run("sloppy", workspace["cases"], workspace["runs"])
    assert a == b
    assert R.render_markdown(a) == R.render_markdown(b)
    # Re-running the sloppy baseline from scratch gives the same scorecard.
    runs_dir = tmp_path / "runs"
    runs.run_baseline("sloppy", workspace["cases"], runs_dir)
    assert R.score_run("sloppy", workspace["cases"], runs_dir) == a


def test_scorecard_files(workspace, tmp_path):
    card = R.score_run("sloppy", workspace["cases"], workspace["runs"])
    md, xl = R.save_scorecard(card, tmp_path / "results" / "sloppy")
    text = md.read_text()
    assert "# Scorecard: sloppy" in text and "By scenario template" in text and "Failures" in text
    wb = load_workbook(xl)
    assert wb.sheetnames == ["Summary", "By scenario", "Failures", "All responses"]
    assert wb["Failures"].max_row == len(card["failures"]) + 1
    assert wb["All responses"].max_row == 41


def test_compare_and_cli(workspace, tmp_path, capsys):
    base = ["--cases", str(workspace["cases"]), "--runs", str(workspace["runs"]), "--results", str(tmp_path / "res")]
    assert cli.main(base + ["compare", "template", "sloppy"]) == 0
    out = capsys.readouterr().out
    assert "Compare: template → sloppy" in out and "Now failing in sloppy" in out
    assert cli.main(base + ["score", "--run", "template"]) == 0
    assert (tmp_path / "res" / "template" / "scorecard.xlsx").exists()
    assert cli.main(base + ["import", "--from", str(tmp_path / "nope"), "--name", "x"]) == 2
