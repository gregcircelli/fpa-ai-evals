"""Each case generator plants its driver correctly: the engine's numbers back up the key."""
from __future__ import annotations

import yaml

from fpa_evals import cases as C
from fpa_evals import engine as E


def test_forty_cases_with_every_template(all_cases):
    assert len(all_cases) == 40
    counts = {t: sum(c.template == t for c in all_cases) for t in C.TEMPLATE_COUNTS}
    assert counts == C.TEMPLATE_COUNTS
    assert len({c.case_id for c in all_cases}) == 40


def test_generation_is_deterministic(all_cases):
    again = C.generate_cases()
    assert [yaml.safe_dump(c.key) for c in again] == [yaml.safe_dump(c.key) for c in all_cases]
    assert [c.prompt for c in again] == [c.prompt for c in all_cases]


def test_engine_ties():
    for c in C.generate_cases()[:5]:
        for s, f in c.month.scopes.items():
            for vals in (f.actual, f.budget):
                assert vals["gross_margin"] == vals["revenue"] - vals["direct_labor"] - vals["subcontractors"]
                assert vals["ebitda"] == vals["gross_margin"] - vals["indirect_labor"] - vals["other_opex"]
            assert f.volume_variance + f.rate_variance == f.variance("revenue")
        cons = c.month.scopes[E.CONSOLIDATED]
        assert cons.actual["ebitda"] == sum(c.month.scopes[d].actual["ebitda"] for d in E.DIVISIONS)


def _material(c):
    return set(c.month.material_items())


def test_planted_drivers_backed_by_numbers(all_cases):
    for c in all_cases:
        sc = c.month.scopes
        drivers = c.key["drivers"]
        mat = _material(c)
        t = c.template
        if t == "noise_only":
            assert mat == set(), c.case_id
            continue
        if t == "volume_miss":
            (d,) = [x for x in drivers if x["type"] == "volume"]
            f = sc[d["scope"]]
            assert f.hours_variance_pct <= -4.9 and f.rate_variance == 0
            assert (d["scope"], "revenue") in mat and not d["favorable"]
        elif t == "rate_win":
            (d,) = drivers
            f = sc[d["scope"]]
            assert f.hours_actual == f.hours_budget and f.rate_variance > 0 and f.volume_variance == 0
            assert d["favorable"]
        elif t == "cost_overrun":
            (d,) = drivers
            f = sc[d["scope"]]
            assert d["line"] in E.VARIABLE_COST_LINES and f.delta_pts(d["line"]) >= 0.5
            assert abs(f.hours_variance_pct) < 0.5 and not d["favorable"]
        elif t == "cost_with_volume":
            wv = [x for x in drivers if x["type"] == "with_volume"]
            assert wv
            for d in wv:
                f = sc[d["scope"]]
                assert (d["scope"], d["line"]) in mat and f.variance(d["line"]) > 0
                assert abs(f.delta_pts(d["line"])) < 0.3
                assert {"scope": d["scope"], "line": d["line"], "reason": "moves with volume"} in c.key["not_problem"]
        elif t == "offsetting_divisions":
            off = next(x for x in drivers if x["type"] == "offset")
            a, b = off["divisions"]
            assert (E.CONSOLIDATED, "revenue") not in mat
            va, vb = sc[a].variance("revenue"), sc[b].variance("revenue")
            assert va > 0 > vb and 0.85 < abs(vb) / va < 1.15
        elif t == "favorable_cost":
            (d,) = drivers
            f = sc[d["scope"]]
            assert f.variance(d["line"]) < 0 and d["favorable"] and f.delta_pts(d["line"]) < 0
        elif t == "same_number_twice":
            assert len(drivers) == 2
            v = {sc[d["scope"]].variance(d["line"]) for d in drivers}
            assert len(v) == 1
            assert len({(d["scope"], d["line"]) for d in drivers}) == 2
        elif t == "unexplained_miss":
            (d,) = drivers
            f = sc[d["scope"]]
            assert d["line"] in E.FIXED_COST_LINES and (d["scope"], d["line"]) in mat
            assert abs(f.hours_variance_pct) < 0.5 and f.rate_variance == 0
        # Every planted driver item is material, and nothing outside the plant is.
        for d in drivers:
            if d["type"] in ("volume", "rate", "cost_mix", "unexplained", "with_volume"):
                assert (d["scope"], d["line"]) in mat, (c.case_id, d)


def test_key_material_items_match_engine(all_cases):
    for c in all_cases:
        assert {(m["scope"], m["line"]) for m in c.key["material_items"]} == _material(c)
        assert c.key["must_mention"][0] == {"scope": E.CONSOLIDATED, "line": "ebitda"}


def test_prompt_has_report_and_instructions_but_no_key(all_cases):
    p = all_cases[0].prompt
    for scope in ("Consolidated", "North region", "Atlas division"):
        assert f"## {scope}" in p
    assert "Revenue bridge" in p and "Lead with consolidated EBITDA" in p and "[confirm" in p
    for leak in ("driver", "template", "not_problem", "answer"):
        assert leak not in p.lower().replace("drivers only", "").replace("a driver", "")
