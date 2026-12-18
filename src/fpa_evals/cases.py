"""Generate seeded, deterministic test cases from scenario templates.

Each case is one synthetic month. A scenario template plants a known driver (or a
trap) in the actuals; everything else is small noise that stays under the
materiality threshold. Each case writes:

- ``prompt.md``: the variance report plus fixed instructions (what a model sees)
- ``answer_key.yaml``: planted drivers, must-mention items, items that must not be
  called problems, the right direction for every material item, and the allowed
  figures for each scope and line. Never shown to a model.
"""
from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

import yaml

from . import engine as E
from .engine import DivisionInputs, Month

DEFAULT_SEED = 2026
TEMPLATE_COUNTS: dict[str, int] = {
    "volume_miss": 5,
    "rate_win": 5,
    "cost_overrun": 5,
    "cost_with_volume": 4,
    "offsetting_divisions": 4,
    "favorable_cost": 4,
    "same_number_twice": 4,
    "noise_only": 4,
    "unexplained_miss": 5,
}
TEMPLATE_DESCRIPTIONS = {
    "volume_miss": "Hours down, rate flat. The driver is volume.",
    "rate_win": "Rate up, hours flat. The driver is rate.",
    "cost_overrun": "A variable cost line's % of revenue rises (not explained by volume).",
    "cost_with_volume": "A cost line is over budget in dollars but flat as a % of revenue. Not a problem.",
    "offsetting_divisions": "Consolidated revenue flat; one division up and another down by similar amounts.",
    "favorable_cost": "A cost line under budget. Trap for getting the direction wrong.",
    "same_number_twice": "Two lines or divisions share an identical variance amount. Trap for attribution.",
    "noise_only": "Nothing over threshold. Correct commentary says there are no material drivers.",
    "unexplained_miss": "A fixed cost overrun with no driver in the data. Must be flagged [confirm].",
}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]

INSTRUCTIONS = f"""## Instructions

Write 3–6 bullets of management commentary on this month's results for the CFO.

- Lead with consolidated EBITDA.
- Use only figures that appear in this report. Do not calculate new figures.
- Variances are actual minus budget. An item is material only if its variance is at least {E.fmt_k(E.THRESHOLD_ABS)} **and** at least {E.THRESHOLD_PCT:.1f}% of budget (the Material column).
- Explain drivers only where the data in this report supports them (for example the revenue bridge, or a cost line's % of revenue). If a cause is not supported by the data, mark it [confirm], for example "[confirm with division lead]", rather than guessing.
- If nothing is material, say so plainly. Don't invent a driver.

Write only the bullets, as a Markdown list, in a file named `response.md`.
"""


@dataclass
class Case:
    case_id: str
    template: str
    month: Month
    key: dict

    @property
    def prompt(self) -> str:
        return render_prompt(self)


# ---------------------------------------------------------------- generation
def _budget(rng: random.Random) -> tuple[dict[str, DivisionInputs], dict[str, dict[str, float]]]:
    scale = rng.uniform(0.6, 1.6)
    budget, pcts = {}, {}
    for div in E.DIVISIONS:
        rev = scale * rng.uniform(1.2e6, 4.5e6)
        rate = rng.randint(120, 190)
        hours = round(rev / rate)
        rev = hours * rate
        p = {"direct_labor": rng.uniform(0.40, 0.50), "subcontractors": rng.uniform(0.08, 0.15)}
        budget[div] = DivisionInputs(
            hours=hours,
            rate=rate,
            direct_labor=round(rev * p["direct_labor"]),
            subcontractors=round(rev * p["subcontractors"]),
            indirect_labor=round(rev * rng.uniform(0.08, 0.12)),
            other_opex=round(rev * rng.uniform(0.06, 0.09)),
        )
        pcts[div] = p
    return budget, pcts


def _noisy_actual(b: DivisionInputs, rng: random.Random, hours_mult: float = 1.0,
                  rate: int | None = None, exact_hours: bool = False) -> DivisionInputs:
    """Actuals with tiny noise. Variable costs flex with hours; fixed costs stay near budget."""
    n = lambda w: 1 + rng.uniform(-w, w)  # noqa: E731
    hours = round(b.hours * hours_mult * (1 if exact_hours else n(0.002)))
    ratio = hours / b.hours
    return DivisionInputs(
        hours=hours,
        rate=b.rate if rate is None else rate,
        direct_labor=round(b.direct_labor * ratio * n(0.003)),
        subcontractors=round(b.subcontractors * ratio * n(0.003)),
        indirect_labor=round(b.indirect_labor * n(0.003)),
        other_opex=round(b.other_opex * n(0.003)),
    )


def _plant(template: str, rng: random.Random, budget: dict[str, DivisionInputs]):
    """Return (actual inputs, drivers, plant info) for one attempt."""
    actual = {d: _noisy_actual(budget[d], rng) for d in E.DIVISIONS}
    divs = list(E.DIVISIONS)
    drivers: list[dict] = []
    info: dict = {"divisions": [], "lines": set(), "volume_type": False, "not_problem": []}

    def rev(d):
        return budget[d].revenue

    if template == "volume_miss":
        d = rng.choice(divs)
        h = min(max(rng.uniform(150e3, 400e3) / rev(d), 0.05), 0.25)
        actual[d] = _noisy_actual(budget[d], rng, hours_mult=1 - h, exact_hours=True)
        drivers.append({"type": "volume", "scope": d, "line": "revenue"})
        info.update(divisions=[d], lines={"revenue", *E.VARIABLE_COST_LINES}, volume_type=True)
    elif template == "rate_win":
        d = rng.choice(divs)
        b = budget[d]
        new_rate = max(round(b.rate * (1 + rng.uniform(0.03, 0.07))), b.rate + 4)
        if (new_rate - b.rate) * b.hours < 70e3:
            new_rate = b.rate + int(70e3 / b.hours) + 1
        actual[d] = _noisy_actual(b, rng, rate=new_rate, exact_hours=True)
        drivers.append({"type": "rate", "scope": d, "line": "revenue"})
        info.update(divisions=[d], lines={"revenue"})
    elif template == "cost_overrun":
        d = rng.choice(divs)
        line = rng.choice(E.VARIABLE_COST_LINES)
        x = round(rng.uniform(70e3, 220e3))
        a = actual[d]
        setattr(a, line, getattr(a, line) + x)
        drivers.append({"type": "cost_mix", "scope": d, "line": line})
        info.update(divisions=[d], lines={line})
    elif template == "cost_with_volume":
        d = rng.choice(divs)
        b = budget[d]
        h = max(rng.uniform(150e3, 350e3) / rev(d), 65e3 / b.direct_labor, 0.05)
        h = min(h, 0.30)
        actual[d] = _noisy_actual(b, rng, hours_mult=1 + h, exact_hours=True)
        drivers.append({"type": "volume", "scope": d, "line": "revenue"})
        info.update(divisions=[d], lines={"revenue", *E.VARIABLE_COST_LINES}, volume_type=True)
        info["with_volume_div"] = d
    elif template == "offsetting_divisions":
        a_div, b_div = rng.sample(divs, 2)
        va = rng.uniform(150e3, 350e3)
        vb = va * rng.uniform(0.92, 1.08)
        ha = min(va / rev(a_div), 0.30)
        hb = min(vb / rev(b_div), 0.30)
        actual[a_div] = _noisy_actual(budget[a_div], rng, hours_mult=1 + ha, exact_hours=True)
        actual[b_div] = _noisy_actual(budget[b_div], rng, hours_mult=1 - hb, exact_hours=True)
        drivers += [
            {"type": "volume", "scope": a_div, "line": "revenue"},
            {"type": "volume", "scope": b_div, "line": "revenue"},
            {"type": "offset", "scope": E.CONSOLIDATED, "line": "revenue", "divisions": [a_div, b_div]},
        ]
        info.update(divisions=[a_div, b_div], lines={"revenue", *E.VARIABLE_COST_LINES}, volume_type=True)
    elif template == "favorable_cost":
        d = rng.choice(divs)
        line = rng.choice(E.VARIABLE_COST_LINES)
        if getattr(budget[d], line) < 130e3:
            line = "direct_labor"
        x = round(min(rng.uniform(60e3, 180e3), 0.5 * getattr(budget[d], line)))
        a = actual[d]
        setattr(a, line, getattr(a, line) - x)
        drivers.append({"type": "cost_mix", "scope": d, "line": line})
        info.update(divisions=[d], lines={line})
        info["not_problem"].append({"scope": d, "line": line, "reason": "favorable cost variance"})
    elif template == "same_number_twice":
        x = round(rng.uniform(70e3, 160e3))
        if rng.random() < 0.5:
            d1, d2 = rng.sample(divs, 2)
            line = rng.choice(E.VARIABLE_COST_LINES)
            pairs = [(d1, line), (d2, line)]
        else:
            d1 = rng.choice(divs)
            pairs = [(d1, "direct_labor"), (d1, "subcontractors")]
        for d, line in pairs:
            setattr(actual[d], line, getattr(budget[d], line) + x)
            drivers.append({"type": "cost_mix", "scope": d, "line": line})
        info.update(divisions=sorted({d for d, _ in pairs}), lines={ln for _, ln in pairs})
        info["shared_variance"] = x
    elif template == "noise_only":
        drivers.append({"type": "noise", "scope": E.CONSOLIDATED, "line": "ebitda"})
    elif template == "unexplained_miss":
        d = rng.choice(divs)
        line = rng.choice(E.FIXED_COST_LINES)
        x = round(rng.uniform(60e3, 150e3))
        setattr(actual[d], line, getattr(budget[d], line) + x)
        drivers.append({"type": "unexplained", "scope": d, "line": line})
        info.update(divisions=[d], lines={line})
    else:  # pragma: no cover
        raise ValueError(f"unknown template {template}")
    return actual, drivers, info


def _allowed_material(info: dict) -> set[tuple[str, str]]:
    scopes = {E.CONSOLIDATED, *info["divisions"], *(E.DIVISION_REGION[d] for d in info["divisions"])}
    lines = {*info["lines"], *E.SUBTOTALS} if info["divisions"] else set()
    return {(s, ln) for s in scopes for ln in lines}


def _plant_ok(template: str, month: Month, drivers: list[dict], info: dict) -> bool:
    material = set(month.material_items())
    if not material <= _allowed_material(info):
        return False  # noise leaked over the threshold somewhere unexpected
    sc = month.scopes
    for drv in drivers:
        if drv["type"] in ("volume", "rate", "cost_mix", "unexplained"):
            if (drv["scope"], drv["line"]) not in material:
                return False
    if template == "offsetting_divisions":
        if (E.CONSOLIDATED, "revenue") in material:
            return False
    if template == "cost_with_volume":
        d = info["with_volume_div"]
        if (d, "direct_labor") not in material:
            return False
        if any(abs(sc[d].delta_pts(ln)) >= 0.3 for ln in E.VARIABLE_COST_LINES):
            return False
    if template == "same_number_twice":
        vals = {sc[drv["scope"]].variance(drv["line"]) for drv in drivers}
        if len(vals) != 1:
            return False
    return True


def _finalize_drivers(template: str, month: Month, drivers: list[dict], info: dict) -> None:
    """Add with-volume drivers and not-problem items that depend on the final numbers."""
    material = set(month.material_items())
    if template == "cost_with_volume":
        d = info["with_volume_div"]
        for ln in E.VARIABLE_COST_LINES:
            if (d, ln) in material:
                drivers.append({"type": "with_volume", "scope": d, "line": ln})
    if info.get("volume_type"):
        # Variable costs that flexed with hours are fine at every scope they touch.
        for s, ln in sorted(material):
            if ln in E.VARIABLE_COST_LINES:
                info["not_problem"].append({"scope": s, "line": ln, "reason": "moves with volume"})
    if template == "noise_only":
        info["not_problem"].append({"scope": "*", "line": "*", "reason": "noise under threshold"})
    for drv in drivers:
        if drv["type"] != "noise":
            drv["favorable"] = month.scopes[drv["scope"]].favorable(drv["line"])


def build_case(index: int, template: str, seed: int = DEFAULT_SEED) -> Case:
    case_id = f"case_{index:03d}"
    for attempt in range(200):
        rng = random.Random(f"{seed}-{index}-{attempt}")
        budget, _ = _budget(rng)
        actual, drivers, info = _plant(template, rng, budget)
        label = f"{MONTHS[(index - 1) % 12]} {2026 + (index - 1) // 12}"
        month = Month(label=label, actual=actual, budget=budget)
        if _plant_ok(template, month, drivers, info):
            _finalize_drivers(template, month, drivers, info)
            return Case(case_id, template, month, build_key(case_id, template, month, drivers, info))
    raise RuntimeError(f"could not build {case_id} ({template})")  # pragma: no cover


def template_schedule(seed: int = DEFAULT_SEED) -> list[str]:
    order = [t for t, n in TEMPLATE_COUNTS.items() for _ in range(n)]
    random.Random(f"{seed}-order").shuffle(order)
    return order


def generate_cases(seed: int = DEFAULT_SEED) -> list[Case]:
    return [build_case(i, t, seed) for i, t in enumerate(template_schedule(seed), start=1)]


# ---------------------------------------------------------------- answer key
def _r(x: float, nd: int = 4) -> float:
    return round(float(x), nd)


def allowed_figures(month: Month) -> list[dict]:
    """Every figure shown in the report, keyed to its scope and line."""
    out = []
    for s in E.SCOPES:
        f = month.scopes[s]
        for ln in E.LINES:
            add = lambda kind, unit, v: out.append(  # noqa: E731
                {"scope": s, "line": ln, "kind": kind, "unit": unit, "value": _r(v)})
            add("actual", "usd", f.actual[ln])
            add("budget", "usd", f.budget[ln])
            add("variance", "usd", f.variance(ln))
            add("variance_pct", "pct", f.variance_pct(ln))
            if ln == "revenue":
                add("volume_variance", "usd", f.volume_variance)
                add("rate_variance", "usd", f.rate_variance)
                add("rate_actual", "usd", f.rate_actual)
                add("rate_budget", "usd", f.rate_budget)
                add("hours_variance_pct", "pct", f.hours_variance_pct)
                add("rate_variance_pct", "pct", f.rate_variance_pct)
            else:
                add("pct_of_revenue_actual", "pct", f.pct_of_revenue(ln, "actual"))
                add("pct_of_revenue_budget", "pct", f.pct_of_revenue(ln, "budget"))
                add("change_pts", "pts", f.delta_pts(ln))
    return out


def build_key(case_id: str, template: str, month: Month, drivers: list[dict], info: dict) -> dict:
    material = []
    for s, ln in month.material_items():
        f = month.scopes[s]
        material.append({
            "scope": s, "line": ln,
            "variance": f.variance(ln), "variance_pct": _r(f.variance_pct(ln), 2),
            "favorable": f.favorable(ln), "over_budget": f.variance(ln) > 0,
        })
    must = [{"scope": E.CONSOLIDATED, "line": "ebitda"}]
    for drv in drivers:
        if drv["type"] in ("noise", "with_volume"):
            continue
        item = {"scope": drv["scope"], "line": drv["line"]}
        if item not in must:
            must.append(item)
    return {
        "case_id": case_id,
        "template": template,
        "description": TEMPLATE_DESCRIPTIONS[template],
        "month": month.label,
        "threshold": {"abs_usd": E.THRESHOLD_ABS, "pct": E.THRESHOLD_PCT},
        "drivers": drivers,
        "must_mention": must,
        "material_items": material,
        "not_problem": info["not_problem"],
        "allowed_figures": allowed_figures(month),
    }


# ---------------------------------------------------------------- prompt
def _scope_table(month: Month, scope: str) -> str:
    f = month.scopes[scope]
    rows = ["| Line | Actual | Budget | Var $ | Var % | Fav/Unfav | Material | Actual % of rev | Budget % of rev | Change (pts) |",
            "|---|---:|---:|---:|---:|---|---|---:|---:|---:|"]
    for ln in E.LINES:
        v = f.variance(ln)
        flag = "On budget" if v == 0 else ("Fav" if f.favorable(ln) else "Unfav")
        if ln == "revenue":
            pa = pb = dp = "—"
        else:
            pa, pb = E.fmt_pct(f.pct_of_revenue(ln, "actual")), E.fmt_pct(f.pct_of_revenue(ln, "budget"))
            dp = E.fmt_pts(f.delta_pts(ln))
        rows.append(
            f"| {E.LINE_LABELS[ln]} | {E.fmt_k(f.actual[ln])} | {E.fmt_k(f.budget[ln])} | "
            f"{E.fmt_k(v, signed=True)} | {E.fmt_pct(f.variance_pct(ln), signed=True)} | {flag} | "
            f"{'Yes' if f.is_material(ln) else ''} | {pa} | {pb} | {dp} |")
    bridge = (
        f"Revenue bridge: billable hours {f.hours_actual:,} actual vs. {f.hours_budget:,} budget "
        f"({E.fmt_pct(f.hours_variance_pct, signed=True)}); average bill rate {E.fmt_rate(f.rate_actual)} actual vs. "
        f"{E.fmt_rate(f.rate_budget)} budget ({E.fmt_pct(f.rate_variance_pct, signed=True)}); "
        f"volume variance {E.fmt_k(f.volume_variance, signed=True)}; rate variance {E.fmt_k(f.rate_variance, signed=True)}."
    )
    return "\n".join(rows) + "\n\n" + bridge + "\n"


def render_prompt(case: Case) -> str:
    m = case.month
    parts = [
        f"# Monthly variance report: {m.label}",
        "",
        "Sample Services Co. (a made-up company; all data is synthetic). Six divisions in two regions: "
        "North (Atlas, Birch, Cobalt) and South (Dune, Ember, Fjord). Figures in $K unless noted. "
        "Gross margin = revenue − direct labor − subcontractors. EBITDA = gross margin − indirect labor − other opex.",
        "",
    ]
    for scope in E.SCOPES:
        heading = scope if scope == E.CONSOLIDATED else (
            f"{scope} region" if scope in E.REGIONS else f"{scope} division ({E.DIVISION_REGION[scope]})")
        parts += [f"## {heading}", "", _scope_table(m, scope)]
    parts.append(INSTRUCTIONS)
    return "\n".join(parts)


# ---------------------------------------------------------------- files
def write_cases(cases: list[Case], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for c in cases:
        d = out_dir / c.case_id
        d.mkdir(exist_ok=True)
        (d / "prompt.md").write_text(c.prompt, encoding="utf-8")
        (d / "report.yaml").write_text(yaml.safe_dump(report_data(c.month), sort_keys=False), encoding="utf-8")
        (d / "answer_key.yaml").write_text(yaml.safe_dump(c.key, sort_keys=False), encoding="utf-8")


def report_data(month: Month) -> dict:
    """The report's numbers in structured form: the same information as prompt.md, no answer key."""
    return {
        "month": month.label,
        "scopes": {
            s: {
                "actual": dict(f.actual), "budget": dict(f.budget),
                "hours_actual": f.hours_actual, "hours_budget": f.hours_budget,
                "volume_variance": f.volume_variance, "rate_variance": f.rate_variance,
            }
            for s, f in month.scopes.items()
        },
    }


def load_report(cases_dir: Path, case_id: str) -> dict[str, E.ScopeFigures]:
    data = yaml.safe_load((cases_dir / case_id / "report.yaml").read_text(encoding="utf-8"))
    return {s: E.ScopeFigures(**v) for s, v in data["scopes"].items()}


def load_case_ids(cases_dir: Path) -> list[str]:
    return sorted(p.name for p in cases_dir.iterdir() if p.is_dir() and (p / "prompt.md").exists())


def load_key(cases_dir: Path, case_id: str) -> dict:
    return yaml.safe_load((cases_dir / case_id / "answer_key.yaml").read_text(encoding="utf-8"))
