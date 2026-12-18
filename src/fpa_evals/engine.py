"""A small, self-contained variance engine for a made-up multi-division services company.

Six divisions in two regions. Each division has billable hours and an integer bill
rate, so revenue = hours x rate exactly and the revenue variance splits cleanly into
volume and rate. Cost lines: direct labor and subcontractors (variable, budgeted as a
% of revenue) and indirect labor and other opex (fixed dollars). Subtotals: gross
margin (revenue - direct labor - subcontractors) and EBITDA (gross margin - indirect
labor - other opex).

Sign convention everywhere: variance = actual - budget. For revenue and subtotals a
positive variance is favorable; for cost lines a positive variance is unfavorable.
All money is held in whole dollars.
"""
from __future__ import annotations

from dataclasses import dataclass, field

REGIONS: dict[str, list[str]] = {
    "North": ["Atlas", "Birch", "Cobalt"],
    "South": ["Dune", "Ember", "Fjord"],
}
DIVISIONS: list[str] = [d for ds in REGIONS.values() for d in ds]
DIVISION_REGION: dict[str, str] = {d: r for r, ds in REGIONS.items() for d in ds}
CONSOLIDATED = "Consolidated"
SCOPES: list[str] = [CONSOLIDATED, *REGIONS.keys(), *DIVISIONS]

LINES: list[str] = [
    "revenue",
    "direct_labor",
    "subcontractors",
    "gross_margin",
    "indirect_labor",
    "other_opex",
    "ebitda",
]
COST_LINES = ["direct_labor", "subcontractors", "indirect_labor", "other_opex"]
VARIABLE_COST_LINES = ["direct_labor", "subcontractors"]
FIXED_COST_LINES = ["indirect_labor", "other_opex"]
SUBTOTALS = ["gross_margin", "ebitda"]
LINE_LABELS = {
    "revenue": "Revenue",
    "direct_labor": "Direct labor",
    "subcontractors": "Subcontractors",
    "gross_margin": "Gross margin",
    "indirect_labor": "Indirect labor",
    "other_opex": "Other opex",
    "ebitda": "EBITDA",
}

# Materiality: an item is material only if BOTH tests are met.
THRESHOLD_ABS = 50_000
THRESHOLD_PCT = 2.0


@dataclass
class DivisionInputs:
    """Raw inputs for one division for one month (actual or budget)."""

    hours: int
    rate: int  # whole dollars per billable hour
    direct_labor: int
    subcontractors: int
    indirect_labor: int
    other_opex: int

    @property
    def revenue(self) -> int:
        return self.hours * self.rate


@dataclass
class ScopeFigures:
    """Actual and budget line values plus revenue bridge for one scope."""

    actual: dict[str, int]
    budget: dict[str, int]
    hours_actual: int
    hours_budget: int
    volume_variance: int
    rate_variance: int

    def variance(self, line: str) -> int:
        return self.actual[line] - self.budget[line]

    def variance_pct(self, line: str) -> float:
        b = self.budget[line]
        return 0.0 if b == 0 else (self.actual[line] - b) / abs(b) * 100.0

    def pct_of_revenue(self, line: str, which: str) -> float:
        vals = self.actual if which == "actual" else self.budget
        return vals[line] / vals["revenue"] * 100.0

    def delta_pts(self, line: str) -> float:
        return self.pct_of_revenue(line, "actual") - self.pct_of_revenue(line, "budget")

    @property
    def rate_actual(self) -> float:
        return self.actual["revenue"] / self.hours_actual

    @property
    def rate_budget(self) -> float:
        return self.budget["revenue"] / self.hours_budget

    @property
    def hours_variance_pct(self) -> float:
        return (self.hours_actual - self.hours_budget) / self.hours_budget * 100.0

    @property
    def rate_variance_pct(self) -> float:
        return (self.rate_actual - self.rate_budget) / self.rate_budget * 100.0

    def favorable(self, line: str) -> bool:
        v = self.variance(line)
        return v < 0 if line in COST_LINES else v > 0

    def is_material(self, line: str) -> bool:
        """Material if the variance as displayed ($K to 1 dp, % to 1 dp) meets both thresholds."""
        shown_k = round(abs(self.variance(line)) / 1000.0, 1)
        shown_pct = round(abs(self.variance_pct(line)), 1)
        return shown_k * 1000 >= THRESHOLD_ABS and shown_pct >= THRESHOLD_PCT


def _line_values(d: DivisionInputs) -> dict[str, int]:
    rev = d.revenue
    gm = rev - d.direct_labor - d.subcontractors
    return {
        "revenue": rev,
        "direct_labor": d.direct_labor,
        "subcontractors": d.subcontractors,
        "gross_margin": gm,
        "indirect_labor": d.indirect_labor,
        "other_opex": d.other_opex,
        "ebitda": gm - d.indirect_labor - d.other_opex,
    }


@dataclass
class Month:
    """One month of actual and budget inputs by division, with the full report built from them."""

    label: str
    actual: dict[str, DivisionInputs]
    budget: dict[str, DivisionInputs]
    scopes: dict[str, ScopeFigures] = field(init=False)

    def __post_init__(self) -> None:
        self.scopes = {}
        for div in DIVISIONS:
            a, b = self.actual[div], self.budget[div]
            self.scopes[div] = ScopeFigures(
                actual=_line_values(a),
                budget=_line_values(b),
                hours_actual=a.hours,
                hours_budget=b.hours,
                volume_variance=(a.hours - b.hours) * b.rate,
                rate_variance=(a.rate - b.rate) * a.hours,
            )
        for region, divs in REGIONS.items():
            self.scopes[region] = _sum_scopes([self.scopes[d] for d in divs])
        self.scopes[CONSOLIDATED] = _sum_scopes([self.scopes[d] for d in DIVISIONS])

    def material_items(self) -> list[tuple[str, str]]:
        return [(s, ln) for s in SCOPES for ln in LINES if self.scopes[s].is_material(ln)]


def _sum_scopes(parts: list[ScopeFigures]) -> ScopeFigures:
    return ScopeFigures(
        actual={ln: sum(p.actual[ln] for p in parts) for ln in LINES},
        budget={ln: sum(p.budget[ln] for p in parts) for ln in LINES},
        hours_actual=sum(p.hours_actual for p in parts),
        hours_budget=sum(p.hours_budget for p in parts),
        volume_variance=sum(p.volume_variance for p in parts),
        rate_variance=sum(p.rate_variance for p in parts),
    )


# ---------------------------------------------------------------- display formatting
def fmt_k(dollars: float, signed: bool = False) -> str:
    """Format whole dollars as $K with one decimal, e.g. 245_340 -> '$245.3K'."""
    k = _nz(dollars / 1000.0)
    body = f"${abs(k):,.1f}K"
    if signed:
        return ("+" if k >= 0 else "-") + body
    return ("-" if k < 0 else "") + body


def _nz(x: float, nd: int = 1) -> float:
    """Avoid displaying negative zero."""
    r = round(x, nd)
    return 0.0 if r == 0 else r


def fmt_pct(p: float, signed: bool = False) -> str:
    p = _nz(p)
    return f"{p:+.1f}%" if signed else f"{p:.1f}%"


def fmt_pts(p: float) -> str:
    return f"{_nz(p):+.1f} pts"


def fmt_rate(r: float) -> str:
    return f"${r:,.2f}/hr"
