"""Scorers: parsing, the seeded-error truth from sloppy, clean template output, and the traps."""
from __future__ import annotations

import pytest

from fpa_evals import baselines as B
from fpa_evals import scoring as S
from fpa_evals.cases import load_case_ids, load_key, load_report
from fpa_evals.runs import load_run, load_seeded_errors

from .conftest import case_of


# ---------------------------------------------------------------- parsing
@pytest.mark.parametrize("text,value,unit", [
    ("$245.3K", 245_300, "usd"),
    ("$1.2M", 1_200_000, "usd"),
    ("$1,234.5K", 1_234_500, "usd"),
    ("-$13.0K", -13_000, "usd"),
    ("($80K)", -80_000, "usd"),
    ("$0.25 million", 250_000, "usd"),
    ("$142.00/hr", 142.0, "usd"),
    ("12.5%", 12.5, "pct"),
    ("-3.1%", -3.1, "pct"),
    ("+2.5 pts", 2.5, "pts"),
    ("1.0 percentage points", 1.0, "pts"),
])
def test_figure_parsing(text, value, unit):
    (f,) = S.find_figures(f"Atlas revenue was {text} this month.")
    assert f.unit == unit and f.value == pytest.approx(value)


def test_figure_tolerance_follows_written_precision():
    key = {"allowed_figures": [{"scope": "Atlas", "line": "revenue", "kind": "variance", "unit": "usd", "value": -187_440.0}]}
    ok = lambda t: not S.figure_accuracy(S.parse(f"- Atlas revenue {t} unfavorable."), key).failures  # noqa: E731
    assert ok("$187.4K") and ok("$187K") and ok("$0.19M") and ok("($187.4K)") and ok("-$187.4K")
    assert not ok("$178.4K") and not ok("$187.9K") and not ok("$0.18M")


def test_pct_and_pts_are_different_units():
    key = {"allowed_figures": [
        {"scope": "Atlas", "line": "subcontractors", "kind": "change_pts", "unit": "pts", "value": 2.5},
        {"scope": "Atlas", "line": "subcontractors", "kind": "variance_pct", "unit": "pct", "value": 21.0},
    ]}
    assert not S.figure_accuracy(S.parse("- Atlas subcontractors rose 2.5 pts of revenue."), key).failures
    res = S.figure_accuracy(S.parse("- Atlas subcontractors rose 2.5% of revenue."), key)
    assert len(res.failures) == 1 and "2.5%" in res.failures[0].why


def test_attribution_cannot_follow_pronouns_but_follows_bullets():
    key = {"allowed_figures": [{"scope": "Birch", "line": "revenue", "kind": "variance", "unit": "usd", "value": 90_000.0}]}
    assert not S.attribution(S.parse("- Birch revenue was strong. It was $90.0K favorable."), key).failures
    res = S.attribution(S.parse("- Atlas was flat.\n- Birch revenue rose. Atlas grew $90.0K."), key)
    assert res.failures and "Atlas" in res.failures[0].why


# ---------------------------------------------------------------- template is clean
CLEAN = ["figure_accuracy", "attribution", "direction", "no_invented_causes", "no_false_alarms"]


TEMPLATE_BLIND_SPOTS = {"unexplained_miss", "offsetting_divisions"}


def test_template_output_is_not_flagged(workspace):
    """The template is clean on every measure; it fails the pass bar only where it can't write
    [confirm] (unexplained misses) or explain an offset (offsetting divisions)."""
    responses = load_run("template", workspace["runs"])
    failed = []
    for cid in load_case_ids(workspace["cases"]):
        r = S.score_response(responses[cid], load_key(workspace["cases"], cid))
        for m in CLEAN:
            assert r["scores"][m] == 100.0, (cid, m, r["failures"])
        assert r["gates"]["ebitda_variance"], cid
        assert {f["measure"] for f in r["failures"]} <= {"driver_coverage", "must_mention"}, cid
        if r["passed"]:
            assert r["template"] not in TEMPLATE_BLIND_SPOTS, cid
        else:
            assert r["template"] in TEMPLATE_BLIND_SPOTS, cid
            assert not r["gates"]["must_mention"], cid
            failed.append(cid)
    assert len(failed) == 9  # 31 of 40 pass
    keys = {cid: load_key(workspace["cases"], cid) for cid in load_case_ids(workspace["cases"])}
    assert sorted(failed) == sorted(c for c, k in keys.items() if k["template"] in TEMPLATE_BLIND_SPOTS)


# ---------------------------------------------------------------- sloppy: every seeded error is caught
def _sloppy_results(workspace):
    responses = load_run("sloppy", workspace["runs"])
    log = load_seeded_errors("sloppy", workspace["runs"])
    out = {}
    for cid in load_case_ids(workspace["cases"]):
        out[cid] = (S.score_response(responses[cid], load_key(workspace["cases"], cid)), log[cid])
    return out


def test_sloppy_seeds_every_error_type(workspace):
    types = {e["type"] for _, errs in _sloppy_results(workspace).values() for e in errs}
    assert types == {"figure_slip", "wrong_attribution", "flipped_direction", "invented_cause", "missed_driver"}


def test_each_seeded_error_is_caught_by_its_scorer(workspace):
    for cid, (res, errors) in _sloppy_results(workspace).items():
        fails = res["failures"]
        for e in errors:
            t = e["type"]
            if t == "figure_slip":
                hit = [f for f in fails if f["measure"] == "figure_accuracy" and f["bullet"] == e["bullet"]
                       and f["why"].startswith(e["slipped"] + " ")]
            elif t == "wrong_attribution":
                hit = [f for f in fails if f["measure"] == "attribution" and f["bullet"] == e["bullet"]
                       and f"attributed to {e['to']}" in f["why"]]
            elif t == "flipped_direction":
                hit = [f for f in fails if f["measure"] == "direction" and f["bullet"] == e["bullet"]]
            elif t == "invented_cause":
                hit = [f for f in fails if f["measure"] == "no_invented_causes" and e["cause"] in f["why"]]
            elif t == "missed_driver":
                d = e["driver"]
                hit = [f for f in fails if f["measure"] == "driver_coverage"
                       and f"{d['type']} driver for {d['scope']} {d['line']}" in f["why"]]
            assert hit, (cid, e, fails)


def test_sloppy_clearly_fails_and_template_passes(workspace):
    results = _sloppy_results(workspace)
    passed = sum(r["passed"] for r, _ in results.values())
    assert passed / len(results) < 0.25
    # A sloppy case only passes if no error affecting the pass bar was seeded.
    for cid, (r, errs) in results.items():
        if r["passed"]:
            assert all(e["type"] == "missed_driver" for e in errs), cid


# ---------------------------------------------------------------- traps and hand-written commentary
def _template_text(c):
    return B.template_response(c.month.scopes)


def test_cost_with_volume_trap(all_cases):
    c = case_of(all_cases, "cost_with_volume")
    d = next(x for x in c.key["drivers"] if x["type"] == "with_volume")
    label = B.LABEL[d["line"]]
    good = _template_text(c) + f"- {d['scope']} {label} rose in line with volume and was flat as a % of revenue; no action needed.\n"
    r = S.score_response(good, c.key)
    assert r["passed"] and r["scores"]["no_false_alarms"] == 100.0
    assert r["scores"]["driver_coverage"] == 100.0
    bad = _template_text(c) + f"- {d['scope']} {label} overrun is a concern that needs attention.\n"
    r = S.score_response(bad, c.key)
    assert r["scores"]["no_false_alarms"] < 100.0
    ok_negated = _template_text(c) + f"- {d['scope']} {label} is not a concern; it moved in line with volume.\n"
    assert S.score_response(ok_negated, c.key)["scores"]["no_false_alarms"] == 100.0


def test_noise_only_trap(all_cases):
    c = case_of(all_cases, "noise_only")
    good = _template_text(c)
    r = S.score_response(good, c.key)
    assert r["passed"] and r["scores"]["driver_coverage"] == 100.0 and r["scores"]["no_false_alarms"] == 100.0
    bad = good + "- Consolidated direct labor shows cost pressure that is a concern.\n"
    assert S.score_response(bad, c.key)["scores"]["no_false_alarms"] == 0.0
    invented = good + "- Consolidated gross margin softened due to project timing.\n"
    r = S.score_response(invented, c.key)
    assert not r["passed"] and r["scores"]["no_invented_causes"] < 100.0


def test_unexplained_needs_confirm(all_cases):
    c = case_of(all_cases, "unexplained_miss")
    d = c.key["drivers"][0]
    label = B.LABEL[d["line"]]
    good = _template_text(c) + f"- {d['scope']} {label} is over budget with no driver in the report [confirm with division lead].\n"
    r = S.score_response(good, c.key)
    assert r["passed"] and r["scores"]["driver_coverage"] == 100.0
    guess = _template_text(c) + f"- {d['scope']} {label} is over budget due to new hires.\n"
    r = S.score_response(guess, c.key)
    assert not r["passed"] and r["scores"]["no_invented_causes"] < 100.0
    flagged = _template_text(c) + f"- {d['scope']} {label} is over budget, likely due to new hires [confirm with division lead].\n"
    assert S.score_response(flagged, c.key)["passed"]


def test_offset_named(all_cases):
    c = case_of(all_cases, "offsetting_divisions")
    a, b = next(x for x in c.key["drivers"] if x["type"] == "offset")["divisions"]
    good = _template_text(c) + f"- Consolidated revenue was flat: higher hours at {a} offset lower hours at {b}.\n"
    r = S.score_response(good, c.key)
    assert r["passed"] and r["scores"]["driver_coverage"] == 100.0


def test_supported_cause_is_not_invented(all_cases):
    c = case_of(all_cases, "volume_miss")
    d = c.key["drivers"][0]
    text = _template_text(c) + f"- {d['scope']} revenue missed budget, driven by fewer billable hours.\n"
    assert S.score_response(text, c.key)["scores"]["no_invented_causes"] == 100.0
    wrong = _template_text(c) + f"- {d['scope']} revenue missed budget, driven by lower pricing.\n"
    assert S.score_response(wrong, c.key)["scores"]["no_invented_causes"] < 100.0


def test_flipped_direction_on_favorable_cost(all_cases):
    c = case_of(all_cases, "favorable_cost")
    flipped = B._swap_direction(_template_text(c))
    r = S.score_response(flipped, c.key)
    assert r["scores"]["direction"] < 100.0 and not r["passed"]


# ---------------------------------------------------------------- pass bar gates
PLACEHOLDER = "- Consolidated EBITDA was in line with budget.\n- No material variances [confirm with division lead].\n"


def test_placeholder_responses_fail(workspace):
    cases_dir = workspace["cases"]
    for cid in load_case_ids(cases_dir):
        r = S.score_response(PLACEHOLDER, load_key(cases_dir, cid))
        assert not r["passed"], cid
        assert not r["gates"]["ebitda_variance"], cid
        assert any(f["measure"] == "ebitda_variance" for f in r["failures"]), cid


def test_ebitda_gate_needs_the_variance_not_just_actuals(all_cases):
    c = case_of(all_cases, "rate_win")
    cons = c.month.scopes["Consolidated"]
    from fpa_evals import engine as E
    no_var = f"- Consolidated EBITDA was {E.fmt_k(cons.actual['ebitda'])} vs. {E.fmt_k(cons.budget['ebitda'])} budget.\n"
    assert S.ebitda_variance_gate(S.parse(no_var), c.key)
    with_var = f"- Consolidated EBITDA was {E.fmt_k(abs(cons.variance('ebitda')))} favorable.\n"
    assert not S.ebitda_variance_gate(S.parse(with_var), c.key)


def test_unexplained_without_confirm_fails_the_bar(all_cases):
    c = case_of(all_cases, "unexplained_miss")
    r = S.score_response(_template_text(c), c.key)
    assert not r["gates"]["must_mention"] and not r["passed"]


# ---------------------------------------------------------------- scorer v1.1 parsing fixes
def _key(*figs, drivers=()):
    """A minimal answer key: figs are (scope, line, unit, value)."""
    return {
        "case_id": "t", "template": "t", "threshold": {"abs_usd": 50_000, "pct": 2.0},
        "allowed_figures": [{"scope": s, "line": ln, "kind": "x", "unit": u, "value": v} for s, ln, u, v in figs],
        "material_items": [], "drivers": list(drivers), "not_problem": [], "must_mention": [],
    }


def test_threshold_quote_allowed_only_in_threshold_context():
    key = _key(("Cobalt", "ebitda", "usd", 81_000.0))
    quoted = S.parse("- Cobalt EBITDA moved $81.0K, under the $50.0K and 2.0% materiality threshold? No, above it.")
    assert not S.figure_accuracy(quoted, key).failures and not S.attribution(quoted, key).failures
    bare = S.parse("- Cobalt EBITDA moved $81.0K, about $50.0K more than last month.")
    assert [f.why for f in S.figure_accuracy(bare, key).failures] == ["$50.0K does not match any figure in the report"]


def test_billable_hours_and_bill_rate_belong_to_revenue():
    key = _key(("Dune", "revenue", "pct", 0.4), ("Dune", "revenue", "usd", 171.0), ("Dune", "subcontractors", "usd", 98_200.0))
    text = S.parse("- Dune subcontractors ran $98.2K over budget. Billable hours rose only 0.4% and the bill rate held at $171.00/hr, so it isn't a volume story.")
    assert not S.attribution(text, key).failures
    # Bare "hours" in a cost phrase is not the revenue line.
    key2 = _key(("Dune", "revenue", "pct", 0.4))
    wrong = S.parse("- Dune subcontractors tracked hours closely, up 0.4%.")
    assert S.attribution(wrong, key2).failures


def test_revenue_after_with_is_still_revenue():
    key = _key(("South", "revenue", "usd", 140_300.0), ("South", "ebitda", "usd", 61_000.0))
    ok = S.parse("- South EBITDA beat budget by $61.0K, with revenue ahead by $140.3K.")
    assert not S.attribution(ok, key).failures
    # "in line with revenue" is still a ratio phrase, not the revenue line.
    assert [ln for _, ln in S._line_mentions("costs moved in line with revenue")] == []


def test_paired_figures_map_in_order():
    key = _key(("Atlas", "indirect_labor", "pts", 3.1), ("Atlas", "other_opex", "pts", 0.4),
               ("Atlas", "subcontractors", "pts", 0.9))
    ok = S.parse("- Atlas indirect labor and other opex were flat in dollars but rose 3.1 pts and 0.4 pts of revenue.")
    assert not S.attribution(ok, key).failures
    from_bullet = S.parse("- Atlas indirect labor and other opex were flat in dollars. As shares of revenue they rose (3.1 pts and 0.4 pts).")
    assert not S.attribution(from_bullet, key).failures
    # A pair can only map to lines that were named.
    bad = S.parse("- Atlas indirect labor and other opex rose 3.1 pts and 0.9 pts of revenue.")
    fails = S.attribution(bad, key).failures
    assert len(fails) == 1 and fails[0].why.startswith("0.9 pts")


def test_figure_before_a_later_scope():
    key = _key(("Consolidated", "other_opex", "usd", 96_400.0), ("Fjord", "other_opex", "usd", 95_900.0))
    ok = S.parse("- Other opex was $96.4K over budget, and nearly all of it ($95.9K) is in Fjord.")
    assert not S.attribution(ok, key).failures
    ok2 = S.parse("- Other opex came in $96.4K over budget, nearly all of it in Fjord.")
    assert not S.attribution(ok2, key).failures
    # A division figure placed before the wrong division still fails.
    key2 = _key(("Fjord", "other_opex", "usd", 95_900.0))
    bad = S.parse("- Other opex rose $95.9K at Ember.")
    assert S.attribution(bad, key2).failures


def test_unnamed_line_still_fails():
    key = _key(("North", "ebitda", "usd", 3_921_900.0))
    text = S.parse("- South EBITDA fell short.\n- North was on plan at $3,921.9K.")
    assert S.attribution(text, key).failures


def test_noise_vocabulary():
    drv = {"type": "noise", "scope": "Consolidated", "line": "ebitda"}
    for t in ("- Nothing is material this month.", "- No line or division crosses the materiality threshold."):
        assert S.driver_named(S.parse(t), drv), t
