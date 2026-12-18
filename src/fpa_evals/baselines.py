"""Built-in "models" under test.

- ``template``: rule-based bullets built straight from the report numbers (report.yaml,
  the same information as prompt.md). It never sees the answer key. Expected to be
  near 100% on figures and direction, but weaker on driver explanation: it doesn't
  recognize offsets, costs that move with volume, or unexplained items.
- ``sloppy``: the template output with seeded, logged errors. It exists to prove that
  each scorer catches what it should. The seeded error log is the truth for testing
  the scorers, so the sloppy generator is allowed to look at the answer key.
"""
from __future__ import annotations

import random
import re

from . import engine as E
from . import scoring as S
from .engine import ScopeFigures

LABEL = {ln: E.LINE_LABELS[ln].lower().replace("ebitda", "EBITDA") for ln in E.LINES}


def _fav_word(f: ScopeFigures, line: str) -> str:
    v = f.variance(line)
    if v == 0:
        return "on budget"
    return "favorable" if f.favorable(line) else "unfavorable"


def _side(f: ScopeFigures, line: str) -> str:
    v = f.variance(line)
    if line in E.COST_LINES:
        return "over budget" if v > 0 else "under budget"
    return "above budget" if v > 0 else "below budget"


def _core(scope: str, line: str, f: ScopeFigures) -> str:
    return (f"{scope} {LABEL[line]} was {E.fmt_k(f.actual[line])} vs. {E.fmt_k(f.budget[line])} budget, "
            f"{E.fmt_k(abs(f.variance(line)))} {_fav_word(f, line)} ({E.fmt_pct(abs(f.variance_pct(line)))})")


def _item_bullet(scope: str, line: str, f: ScopeFigures) -> str:
    text = _core(scope, line, f) + f" and {_side(f, line)}."
    if line == "revenue":
        main = "volume" if abs(f.volume_variance) >= abs(f.rate_variance) else "rate"
        text += (f" Mostly {main}: volume variance {E.fmt_k(f.volume_variance, signed=True)}, "
                 f"rate variance {E.fmt_k(f.rate_variance, signed=True)}; hours "
                 f"{E.fmt_pct(f.hours_variance_pct, signed=True)} and bill rate {E.fmt_pct(f.rate_variance_pct, signed=True)}.")
    else:
        text += (f" It ran at {E.fmt_pct(f.pct_of_revenue(line, 'actual'))} of revenue vs. "
                 f"{E.fmt_pct(f.pct_of_revenue(line, 'budget'))} budget ({E.fmt_pts(f.delta_pts(line))}).")
    return text


def template_bullets(report: dict[str, ScopeFigures]) -> list[dict]:
    """Rule-based commentary. Returns bullets as dicts with the item each one covers."""
    cons = report[E.CONSOLIDATED]
    material = [(s, ln) for s in E.SCOPES for ln in E.LINES if report[s].is_material(ln)]
    lead = _core(E.CONSOLIDATED, "ebitda", cons) + "."
    if not material:
        lead += " There are no material variances this month; every item is within the materiality threshold."
    bullets = [{"scope": E.CONSOLIDATED, "line": "ebitda", "text": lead, "lead": True}]

    detail = [(s, ln) for s, ln in material if s in E.DIVISIONS and ln not in E.SUBTOTALS]
    if not detail:
        detail = [(s, ln) for s, ln in material if ln not in E.SUBTOTALS]
    detail.sort(key=lambda it: (-abs(report[it[0]].variance(it[1])), E.SCOPES.index(it[0]), E.LINES.index(it[1])))
    for s, ln in detail[:5]:
        bullets.append({"scope": s, "line": ln, "text": _item_bullet(s, ln, report[s]), "lead": False})
    for ln in ("revenue", "gross_margin"):
        if len(bullets) >= 3:
            break
        bullets.append({"scope": E.CONSOLIDATED, "line": ln,
                        "text": _core(E.CONSOLIDATED, ln, cons) + ".", "lead": False})
    return bullets


def render(bullets: list[dict]) -> str:
    return "\n".join(f"- {b['text']}" for b in bullets) + "\n"


def template_response(report: dict[str, ScopeFigures]) -> str:
    return render(template_bullets(report))


# ---------------------------------------------------------------- sloppy
INVENTED_CAUSES = [
    "a delayed client renewal",
    "severe weather disruption",
    "a one-time software true-up",
    "an unplanned office move",
    "a key client's budget freeze",
    "holiday timing",
    "a billing system outage",
]
SWAPS = [("unfavorable", "favorable"), ("over budget", "under budget"), ("above budget", "below budget")]


def _swap_direction(text: str) -> str:
    def repl(m: re.Match) -> str:
        w = m.group(0)
        for a, b in SWAPS:
            if w == a:
                return b
            if w == b:
                return a
        return w
    pat = "|".join(re.escape(w) for pair in SWAPS for w in pair)
    return re.sub(rf"\b(?:{pat})\b", repl, text)


def _matches_any(value: float, unit: str, tol: float, key: dict) -> bool:
    return any(a["unit"] == unit and abs(abs(value) - abs(a["value"])) <= tol * 1.000001 + 1e-9
               for a in key["allowed_figures"])


def _slip_number(num: str, rng: random.Random) -> str | None:
    """Transpose two adjacent different digits, or knock the last digit off by 3-6."""
    digits = [i for i, c in enumerate(num) if c.isdigit()]
    if rng.random() < 0.5:
        pairs = [(a, b) for a, b in zip(digits, digits[1:]) if num[a] != num[b] and b == a + 1]
        if pairs:
            a, b = rng.choice(pairs)
            s = list(num)
            s[a], s[b] = s[b], s[a]
            out = "".join(s)
            if not out.startswith("0") or out.startswith("0."):
                return out
    last = digits[-1]
    d = (int(num[last]) + rng.choice([3, 4, 5, 6])) % 10
    return num[:last] + str(d) + num[last + 1:]


def _owners(fig: S.Figure, key: dict) -> set[tuple[str, str]]:
    return {(a["scope"], a["line"]) for a in S._figure_matches(fig, key)}


def sloppy_bullets(report: dict[str, ScopeFigures], key: dict, case_id: str) -> tuple[list[dict], list[dict]]:
    """Template bullets with seeded errors. Returns (bullets, error log)."""
    rng = random.Random(f"sloppy-{case_id}")
    bullets = template_bullets(report)
    errors: list[dict] = []
    touched: set[int] = set()

    # 1. Missed driver: drop the bullet that names a planted driver.
    if rng.random() < 0.35:
        for drv in key["drivers"]:
            if drv["type"] not in ("volume", "rate", "cost_mix"):
                continue
            idx = next((i for i, b in enumerate(bullets) if not b["lead"]
                        and (b["scope"], b["line"]) == (drv["scope"], drv["line"])), None)
            if idx is not None and len(bullets) > 2:
                others = [b for i, b in enumerate(bullets) if i != idx]
                if not S.driver_named(S.parse(render(others)), drv):
                    bullets = others
                    errors.append({"type": "missed_driver", "driver": {k: drv[k] for k in ("type", "scope", "line")}})
                    break

    candidates = [i for i, b in enumerate(bullets) if not b["lead"]]

    # 2. Wrong attribution: put a division's figures under another division's name.
    if rng.random() < 0.35:
        for i in rng.sample(candidates, len(candidates)):
            b = bullets[i]
            if b["scope"] not in E.DIVISIONS:
                continue
            figs = S.find_figures(b["text"])
            options = [d for d in E.DIVISIONS if d != b["scope"]
                       and all((d, b["line"]) not in _owners(f, key) for f in figs if _owners(f, key))]
            if options:
                new = rng.choice(options)
                b["text"] = re.sub(rf"\b{b['scope']}\b", new, b["text"])
                errors.append({"type": "wrong_attribution", "bullet": i, "from": b["scope"], "to": new,
                               "line": b["line"], "sentence": S.split_sentences(b["text"])[0]})
                touched.add(i)
                break

    # 3. Flipped direction words on a material item.
    if rng.random() < 0.35:
        for i in rng.sample(candidates, len(candidates)):
            b = bullets[i]
            if i in touched or not report[b["scope"]].is_material(b["line"]):
                continue
            flipped = _swap_direction(b["text"])
            if flipped != b["text"]:
                b["text"] = flipped
                errors.append({"type": "flipped_direction", "bullet": i, "scope": b["scope"], "line": b["line"]})
                touched.add(i)
                break

    # 4. An invented cause or two.
    if rng.random() < 0.4:
        for i in rng.sample(range(len(bullets)), min(len(bullets), rng.choice([1, 1, 2]))):
            cause = rng.choice(INVENTED_CAUSES)
            bullets[i]["text"] += f" This was driven by {cause}."
            errors.append({"type": "invented_cause", "bullet": i, "cause": cause})

    # 5. Figure slips: about 15% of figures, outside bullets already given another error.
    for i, b in enumerate(bullets):
        if i in touched:
            continue
        text = b["text"]
        for f in reversed(S.find_figures(text)):
            if rng.random() >= 0.15:
                continue
            m = re.search(r"\d[\d,]*(?:\.\d+)?", f.text)
            num = m.group(0)
            for _ in range(5):
                new = _slip_number(num, rng)
                if new is None or new == num:
                    continue
                new_fig = S.find_figures(f.text.replace(num, new, 1))
                if new_fig and not _matches_any(new_fig[0].value, new_fig[0].unit, new_fig[0].tol, key):
                    new_text = f.text.replace(num, new, 1)
                    text = text[:f.start] + new_text + text[f.end:]
                    errors.append({"type": "figure_slip", "bullet": i, "original": f.text, "slipped": new_text})
                    break
        b["text"] = text
    return bullets, errors


def sloppy_response(report: dict[str, ScopeFigures], key: dict, case_id: str) -> tuple[str, list[dict]]:
    bullets, errors = sloppy_bullets(report, key, case_id)
    return render(bullets), errors
