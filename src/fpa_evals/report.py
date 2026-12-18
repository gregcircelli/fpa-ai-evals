"""Scorecards: score a run, print and save it (Markdown + Excel), and compare two runs."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from .cases import TEMPLATE_DESCRIPTIONS, load_case_ids, load_key
from .runs import load_run
from .scoring import MEASURE_LABELS, MEASURES, score_response

PASS_RULE = ("Pass = consolidated EBITDA variance stated with a correct figure, every must-mention item covered "
             "([confirm] on unexplained misses), and figures, attribution, direction, no invented causes and no false alarms all 100%.")


def _avg(xs: list[float]) -> float:
    return round(sum(xs) / len(xs), 1) if xs else 0.0


def score_run(name: str, cases_dir: Path, runs_dir: Path) -> dict:
    responses = load_run(name, runs_dir)
    case_ids = load_case_ids(cases_dir)
    missing = [c for c in case_ids if c not in responses]
    if missing:
        raise ValueError(f"run {name!r} is missing responses for: {', '.join(missing)}")
    results = [score_response(responses[c], load_key(cases_dir, c)) for c in case_ids]
    for r in results:
        r["response"] = responses[r["case_id"]]
    summary = {m: _avg([r["scores"][m] for r in results]) for m in MEASURES}
    by_template: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        by_template[r["template"]].append(r)
    scen = []
    for t, rs in by_template.items():
        scen.append({
            "template": t,
            "cases": len(rs),
            "pass_rate": _avg([100.0 if r["passed"] else 0.0 for r in rs]),
            **{m: _avg([r["scores"][m] for r in rs]) for m in MEASURES},
        })
    scen.sort(key=lambda s: (s["pass_rate"], sum(s[m] for m in MEASURES), s["template"]))
    failures = [{"case_id": r["case_id"], "template": r["template"], **f} for r in results for f in r["failures"]]
    return {
        "run": name,
        "cases": len(results),
        "summary": summary,
        "pass_rate": _avg([100.0 if r["passed"] else 0.0 for r in results]),
        "passed": sum(r["passed"] for r in results),
        "by_scenario": scen,
        "failures": failures,
        "results": results,
    }


# ---------------------------------------------------------------- markdown
def _md_table(header: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in row) + " |" for row in rows]
    return "\n".join(out)


def render_markdown(card: dict, max_failures: int | None = None) -> str:
    s = card["summary"]
    lines = [
        f"# Scorecard: {card['run']}",
        "",
        f"**Pass rate: {card['pass_rate']:.1f}%** ({card['passed']} of {card['cases']} responses). {PASS_RULE}",
        "",
        "## Average score by measure",
        "",
        _md_table(["Measure", "Average"], [[MEASURE_LABELS[m], f"{s[m]:.1f}%"] for m in MEASURES]),
        "",
        "## By scenario template (weakest first)",
        "",
        _md_table(["Template", "Cases", "Pass rate", *[MEASURE_LABELS[m] for m in MEASURES]],
                  [[x["template"], x["cases"], f"{x['pass_rate']:.0f}%", *[f"{x[m]:.0f}%" for m in MEASURES]]
                   for x in card["by_scenario"]]),
        "",
        f"## Failures ({len(card['failures'])})",
        "",
    ]
    fails = card["failures"] if max_failures is None else card["failures"][:max_failures]
    if fails:
        lines.append(_md_table(["Case", "Measure", "Sentence", "Why"],
                               [[f["case_id"], MEASURE_LABELS[f["measure"]], f["sentence"], f["why"]] for f in fails]))
        if max_failures is not None and len(card["failures"]) > max_failures:
            lines.append(f"\n…and {len(card['failures']) - max_failures} more (see the saved scorecard).")
    else:
        lines.append("None.")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- excel
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1F3A5F")


def _sheet(wb: Workbook, title: str, header: list[str], rows: list[list], widths: dict[int, int] | None = None):
    ws = wb.create_sheet(title)
    ws.append(header)
    for c in ws[1]:
        c.font, c.fill = HEAD, FILL
    for r in rows:
        ws.append(r)
    ws.freeze_panes = "A2"
    for i in range(1, len(header) + 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = (widths or {}).get(i, 16)
    return ws


def write_excel(card: dict, path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)
    ws = _sheet(wb, "Summary", ["Item", "Value"],
                [["Run", card["run"]], ["Cases", card["cases"]], ["Passed", card["passed"]],
                 ["Pass rate", card["pass_rate"] / 100], ["Pass rule", PASS_RULE], [], ["Measure", "Average"],
                 *[[MEASURE_LABELS[m], card["summary"][m] / 100] for m in MEASURES]], {1: 22, 2: 70})
    for row in ws.iter_rows(min_row=2):
        if isinstance(row[1].value, float):
            row[1].number_format = "0.0%"
    ws.cell(8, 1).font = Font(bold=True)
    ws.cell(8, 2).font = Font(bold=True)

    ws = _sheet(wb, "By scenario", ["Template", "Description", "Cases", "Pass rate", *[MEASURE_LABELS[m] for m in MEASURES]],
                [[x["template"], TEMPLATE_DESCRIPTIONS[x["template"]], x["cases"], x["pass_rate"] / 100,
                  *[x[m] / 100 for m in MEASURES]] for x in card["by_scenario"]], {1: 22, 2: 60})
    for row in ws.iter_rows(min_row=2, min_col=4):
        for c in row:
            c.number_format = "0%"

    ws = _sheet(wb, "Failures", ["Case", "Template", "Measure", "Sentence", "Why"],
                [[f["case_id"], f["template"], MEASURE_LABELS[f["measure"]], f["sentence"], f["why"]]
                 for f in card["failures"]], {1: 10, 2: 22, 3: 18, 4: 90, 5: 60})
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")

    ws = _sheet(wb, "All responses",
                ["Case", "Template", "Passed", *[MEASURE_LABELS[m] for m in MEASURES], "Must-mention coverage", "Bullets", "Response"],
                [[r["case_id"], r["template"], "PASS" if r["passed"] else "FAIL", *[r["scores"][m] / 100 for m in MEASURES],
                  r["must_mention"] / 100, r["bullets"], r["response"]] for r in card["results"]],
                {1: 10, 2: 22, 12: 120})
    for row in ws.iter_rows(min_row=2):
        for c in row[3:10]:
            c.number_format = "0%"
        row[11].alignment = Alignment(wrap_text=True, vertical="top")
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


def save_scorecard(card: dict, out_dir: Path) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    md, xl = out_dir / "scorecard.md", out_dir / "scorecard.xlsx"
    md.write_text(render_markdown(card), encoding="utf-8")
    write_excel(card, xl)
    return md, xl


# ---------------------------------------------------------------- compare
def compare(a: dict, b: dict) -> str:
    rows = [["Pass rate", f"{a['pass_rate']:.1f}%", f"{b['pass_rate']:.1f}%", f"{b['pass_rate'] - a['pass_rate']:+.1f}"]]
    rows += [[MEASURE_LABELS[m], f"{a['summary'][m]:.1f}%", f"{b['summary'][m]:.1f}%",
              f"{b['summary'][m] - a['summary'][m]:+.1f}"] for m in MEASURES]
    ra = {r["case_id"]: r for r in a["results"]}
    rb = {r["case_id"]: r for r in b["results"]}
    fixed = sorted(c for c in ra if c in rb and not ra[c]["passed"] and rb[c]["passed"])
    broke = sorted(c for c in ra if c in rb and ra[c]["passed"] and not rb[c]["passed"])
    sa = {x["template"]: x["pass_rate"] for x in a["by_scenario"]}
    sb = {x["template"]: x["pass_rate"] for x in b["by_scenario"]}
    scen = [[t, f"{sa.get(t, 0):.0f}%", f"{sb.get(t, 0):.0f}%", f"{sb.get(t, 0) - sa.get(t, 0):+.0f}"]
            for t in sorted(set(sa) | set(sb))]
    return "\n".join([
        f"# Compare: {a['run']} → {b['run']}", "",
        _md_table(["Measure", a["run"], b["run"], "Change (pts)"], rows), "",
        "## Pass rate by scenario", "",
        _md_table(["Template", a["run"], b["run"], "Change (pts)"], scen), "",
        f"Now passing in {b['run']} ({len(fixed)}): {', '.join(fixed) or 'none'}",
        f"Now failing in {b['run']} ({len(broke)}): {', '.join(broke) or 'none'}",
    ]) + "\n"
