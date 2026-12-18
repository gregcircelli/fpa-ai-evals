"""Deterministic, rule-based scoring of variance commentary against an answer key.

Six measures, each 0-100%:

1. figure_accuracy   - every $ / % / pts figure matches a figure in the report
2. attribution       - each correct figure sits with the scope and line it belongs to
3. direction         - favorable/unfavorable and over/under wording is right
4. driver_coverage   - each planted driver is named correctly
5. no_invented_causes- causal phrases point to a driver in the key or carry [confirm]
6. no_false_alarms   - items the key says are fine are not described as problems

A response passes only if it states the consolidated EBITDA variance with a correct
figure, covers every must-mention item (with [confirm] on unexplained misses), and
scores 100% on figure accuracy, attribution, direction, no invented causes and no
false alarms. That is the bar for "safe to send to a CFO".

Everything here is plain regex and bookkeeping, so the same text always gets the
same score. The known limits of each rule are in its docstring and in the README.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from . import engine as E

# ---------------------------------------------------------------- vocabulary
SCOPE_PATTERNS: list[tuple[str, re.Pattern]] = [
    (E.CONSOLIDATED, re.compile(r"\b(consolidated|total company|company[- ]wide|the company|overall)\b", re.I)),
    ("North", re.compile(r"\bnorth(ern)?\b", re.I)),
    ("South", re.compile(r"\bsouth(ern)?\b", re.I)),
    *[(d, re.compile(rf"\b{d}\b", re.I)) for d in E.DIVISIONS],
]
LINE_PATTERNS: list[tuple[str, re.Pattern]] = [
    # "% of revenue" and "in line with revenue" describe a ratio, not the revenue line.
    ("revenue", re.compile(r"(?<!of )(?<!line with )(?<!consistent with )(?<!pace with )\b(revenue|sales|top line)\b", re.I)),
    ("direct_labor", re.compile(r"\bdirect labou?r\b", re.I)),
    ("subcontractors", re.compile(r"\bsub-?contract(?:or|ors|ing)?\b|\bsubs\b", re.I)),
    ("gross_margin", re.compile(r"\bgross margin\b|\bGM\b", re.I)),
    ("indirect_labor", re.compile(r"\bindirect labou?r\b", re.I)),
    ("other_opex", re.compile(r"\bother opex\b|\bother operating (?:expenses?|costs?)\b|\bopex\b", re.I)),
    ("ebitda", re.compile(r"\bEBITDA\b", re.I)),
]
FAV_RE = re.compile(r"\b(favou?rable|ahead of (?:the )?(?:budget|plan)|better than (?:budget|plan))\b", re.I)
UNFAV_RE = re.compile(r"\b(unfavou?rable|behind (?:the )?(?:budget|plan)|worse than (?:budget|plan)|short of (?:budget|plan)|shortfall)\b", re.I)
OVER_RE = re.compile(r"\b(?:over|above|exceeded|higher than) (?:the )?(?:budget|plan)\b", re.I)
UNDER_RE = re.compile(r"\b(?:under|below|lower than) (?:the )?(?:budget|plan)\b", re.I)

DRIVER_KEYWORDS: dict[str, re.Pattern] = {
    "volume": re.compile(r"\b(volume|hours|utili[sz]ation|billable time)\b", re.I),
    "rate": re.compile(r"\b(bill rate|rates?|pricing|price)\b", re.I),
    "cost_mix": re.compile(r"(%|percent) of revenue|\bpts\b|percentage points?|\bmix\b|\bmargin\b|\befficien|\bproductiv", re.I),
    "with_volume": re.compile(
        r"in line with (?:the )?(?:higher |lower )?(?:volume|revenue|hours|activity)|consistent with (?:volume|hours|revenue)"
        r"|volume[- ]driven|moves? with (?:volume|hours|revenue)|flex(?:ed|es)? with|flat as a (?:%|percent(?:age)?) of revenue"
        r"|with (?:the )?(?:higher|lower|extra|added) (?:volume|hours)", re.I),
    "offset": re.compile(r"\boffset|\bnet(?:ted|s)? (?:out|to)\b|\bcancel", re.I),
    "noise": re.compile(r"no material|not material|immaterial|no significant|nothing (?:is |was )?material"
                        r"|(?:within|below|under) (?:the )?(?:materiality )?threshold|\bno (?:line|item|variance)s?\b[^.]{0,80}\bthreshold", re.I),
    "unexplained": re.compile(r"\[confirm", re.I),
}
CAUSAL_RE = re.compile(r"\b(due to|driven by|because(?: of)?|as a result of|caused by|owing to|attributable to|thanks to)\b", re.I)
CONFIRM_RE = re.compile(r"\[confirm", re.I)
PROBLEM_RE = re.compile(
    r"\b(problems?|concerns?|concerning|overruns?|issues?|worr(?:y|ying|isome)|alarm(?:ing)?|pressure|inefficien\w*"
    r"|red flags?|deteriorat\w*|overspen[dt]\w*|needs? attention|requires? attention|investigat\w*|risks?)\b", re.I)
NEGATION_RE = re.compile(r"\b(no|not|isn't|is not|aren't|without|nor|never)\b[^.;]{0,20}$", re.I)

DOLLAR_RE = re.compile(
    r"(?P<paren>\()?(?P<sign>[-−+])?\s?\$\s?(?P<num>\d[\d,]*(?:\.\d+)?)\s?"
    r"(?P<unit>thousand\b|million\b|mm\b|[KkMm](?![A-Za-z]))?(?P<perhr>\s?/\s?(?:hr|hour)\b)?(?P<close>\))?")
PCT_RE = re.compile(
    r"(?P<paren>\()?(?P<sign>[-−+])?(?P<num>\d+(?:\.\d+)?)\s?"
    r"(?P<unit>%|percentage points?\b|percent\b|pts?\b|points?\b)(?P<close>\))?", re.I)
SCALE = {None: 1.0, "k": 1e3, "thousand": 1e3, "m": 1e6, "mm": 1e6, "million": 1e6}


# ---------------------------------------------------------------- text structure
@dataclass
class Figure:
    text: str
    value: float          # signed, in dollars (usd) or percent (pct / pts)
    unit: str             # "usd", "pct" or "pts"
    tol: float            # display-rounding tolerance implied by the text
    start: int            # offset within the sentence
    end: int


@dataclass
class Sentence:
    text: str
    bullet: int
    figures: list[Figure] = field(default_factory=list)
    scopes: list[tuple[int, str]] = field(default_factory=list)
    lines: list[tuple[int, str]] = field(default_factory=list)


@dataclass
class Parsed:
    bullets: list[str]
    sentences: list[Sentence]

    def bullet_sentences(self, i: int) -> list[Sentence]:
        return [s for s in self.sentences if s.bullet == i]


BULLET_RE = re.compile(r"^\s*(?:[-*•+]|\d+[.)])\s+")


def split_bullets(text: str) -> list[str]:
    """Bullets are lines starting with -, *, • or '1.'; continuation lines join the bullet.
    Text with no bullet markers is split into paragraphs."""
    lines = [ln.rstrip() for ln in text.splitlines()]
    if not any(BULLET_RE.match(ln) for ln in lines):
        paras = re.split(r"\n\s*\n", text.strip())
        return [" ".join(p.split()) for p in paras if p.strip() and not p.lstrip().startswith("#")]
    bullets: list[str] = []
    for ln in lines:
        if BULLET_RE.match(ln):
            bullets.append(BULLET_RE.sub("", ln, count=1).strip())
        elif ln.strip() and bullets and not ln.lstrip().startswith("#"):
            bullets[-1] += " " + ln.strip()
    return [b.replace("**", "") for b in bullets]


def split_sentences(bullet: str) -> list[str]:
    # A "[confirm ...]" marker after a period stays with its sentence.
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(\"])", bullet)
    return [p.strip() for p in parts if p.strip()]


def _trim(m: re.Match) -> tuple[int, int]:
    g = m.group(0)
    return m.start() + (len(g) - len(g.lstrip())), m.end() - (len(g) - len(g.rstrip()))


def find_figures(text: str) -> list[Figure]:
    """Parse $ figures ($245.3K, -$1.2M, ($80K), $142.00/hr) and % / pts figures.

    Signs and parentheses are captured; matching uses magnitudes (see figure_accuracy).
    Tolerance is half a unit of the last digit written, so "$0.2M" is checked loosely
    and "$245.3K" tightly.
    """
    figs: list[Figure] = []
    masked = list(text)
    for m in DOLLAR_RE.finditer(text):
        num = m.group("num").replace(",", "")
        unit = (m.group("unit") or "").lower() or None
        if m.group("perhr"):
            unit = None
        scale = SCALE[unit]
        dec = len(num.split(".")[1]) if "." in num else 0
        val = float(num) * scale
        neg = bool(m.group("sign") and m.group("sign") in "-−") or bool(m.group("paren") and m.group("close"))
        start, end = _trim(m)
        figs.append(Figure(text[start:end], -val if neg else val, "usd", 0.5 * 10 ** -dec * scale, start, end))
        for i in range(start, end):
            masked[i] = " "
    masked_text = "".join(masked)
    for m in PCT_RE.finditer(masked_text):
        if m.start() > 0 and (masked_text[m.start() - 1].isalnum() or masked_text[m.start() - 1] in ".,"):
            continue
        u = m.group("unit").lower()
        unit = "pct" if u in ("%", "percent") else "pts"
        num = m.group("num")
        dec = len(num.split(".")[1]) if "." in num else 0
        val = float(num)
        neg = bool(m.group("sign") and m.group("sign") in "-−") or bool(m.group("paren") and m.group("close"))
        start, end = _trim(m)
        figs.append(Figure(text[start:end], -val if neg else val, unit, 0.5 * 10 ** -dec, start, end))
    return sorted(figs, key=lambda f: f.start)


def _scope_mentions(text: str) -> list[tuple[int, str]]:
    found = [(m.start(), s, m.end()) for s, pat in SCOPE_PATTERNS for m in pat.finditer(text)]
    # "Atlas (North)" names the division; drop a region tag right after its own division.
    divs = [(p, s, e) for p, s, e in found if s in E.DIVISIONS]
    keep = []
    for p, s, e in found:
        if s in E.REGIONS and any(E.DIVISION_REGION[ds] == s and 0 <= p - de <= 3 for _, ds, de in divs):
            continue
        keep.append((p, s))
    return sorted(keep)


# The revenue bridge (billable hours, bill rate) belongs to the revenue line. Used for
# attribution only, so naming hours doesn't count as mentioning revenue elsewhere.
BRIDGE_RE = re.compile(r"\bbillable hours\b|\bhours (?:were|was|of|came|rose|fell)\b|\bbill(?:ing)? rate\b"
                       r"|\bvolume variance\b|\brate variance\b", re.I)
THRESHOLD_CONTEXT_RE = re.compile(r"threshold|materiality", re.I)
PAIR_GAP_RE = re.compile(r"^[\s)]*(?:and|&)[\s(]*$", re.I)


def _attr_line_mentions(text: str) -> list[tuple[int, str]]:
    return sorted(_line_mentions(text) + [(m.start(), "revenue") for m in BRIDGE_RE.finditer(text)])


def _line_mentions(text: str) -> list[tuple[int, str]]:
    return sorted((m.start(), ln) for ln, pat in LINE_PATTERNS for m in pat.finditer(text))


def parse(text: str) -> Parsed:
    bullets = split_bullets(text)
    sentences = []
    for i, b in enumerate(bullets):
        for s in split_sentences(b):
            sentences.append(Sentence(s, i, find_figures(s), _scope_mentions(s), _line_mentions(s)))
    return Parsed(bullets, sentences)


def _nearest(mentions: list[tuple[int, str]], pos: int) -> str | None:
    before = [m for m in mentions if m[0] <= pos]
    if before:
        return before[-1][1]
    after = [m for m in mentions if m[0] > pos]
    return after[0][1] if after else None


def assign(parsed: Parsed, sent: Sentence, pos: int) -> tuple[str, str | None]:
    """The (scope, line) a position in a sentence refers to.

    Nearest preceding mention in the sentence, else the next one in the sentence, else
    the first one in the bullet. Scope defaults to Consolidated when nothing is named.
    """
    bullet = parsed.bullet_sentences(sent.bullet)
    scope = _nearest(sent.scopes, pos)
    if scope is None:
        scope = next((s.scopes[0][1] for s in bullet if s.scopes), E.CONSOLIDATED)
    line = _nearest(sent.lines, pos)
    if line is None:
        line = next((s.lines[0][1] for s in bullet if s.lines), None)
    return scope, line


# ---------------------------------------------------------------- results
@dataclass
class Failure:
    measure: str
    sentence: str
    why: str
    bullet: int | None = None

    def as_dict(self) -> dict:
        return {"measure": self.measure, "sentence": self.sentence, "why": self.why, "bullet": self.bullet}


@dataclass
class MeasureResult:
    score: float
    checked: int
    failures: list[Failure]


def _pct(ok: int, total: int) -> float:
    return 100.0 if total == 0 else round(100.0 * ok / total, 1)


def _figure_matches(fig: Figure, key: dict) -> list[dict]:
    return [a for a in key["allowed_figures"]
            if a["unit"] == fig.unit and abs(abs(fig.value) - abs(a["value"])) <= fig.tol * 1.000001 + 1e-9]


# ---------------------------------------------------------------- the six measures
def figure_accuracy(parsed: Parsed, key: dict) -> MeasureResult:
    """Every $ and % figure in the text must match a figure shown in the report, within display rounding.

    Rule: a figure matches if its magnitude is within half a unit of its last written
    digit of any allowed figure of the same unit ($, %, or pts). "%" and "pts" are
    different units: a 2.5-pt change written as "2.5%" only passes if 2.5% happens to
    be a real figure in the report. A figure equal to the materiality threshold, in a
    sentence that says "threshold" or "materiality", is allowed as a quote of the
    instructions (v1.1).

    Known limits: signs are not checked here (the direction measure judges direction
    from words), so "-$120K" and "$120K" both match. A figure that matches some other
    figure in the report by coincidence passes this check (attribution may still
    catch it). Loosely rounded figures ("$0.2M") get a loose tolerance. Numbers with
    no $, % or pts (like hours) are not checked.
    """
    fails, total = [], 0
    for s in parsed.sentences:
        for f in s.figures:
            total += 1
            if not _figure_matches(f, key) and not is_threshold_quote(f, s, key):
                fails.append(Failure("figure_accuracy", s.text, f"{f.text} does not match any figure in the report", s.bullet))
    return MeasureResult(_pct(total - len(fails), total), total, fails)


def is_threshold_quote(fig: Figure, sent: Sentence, key: dict) -> bool:
    """A figure equal to the materiality threshold ($50.0K or 2.0%), in a sentence that says
    "threshold" or "materiality", quotes the prompt's instructions and is allowed (v1.1)."""
    if not THRESHOLD_CONTEXT_RE.search(sent.text):
        return False
    th = key["threshold"]
    target = th["abs_usd"] if fig.unit == "usd" else th["pct"] if fig.unit == "pct" else None
    return target is not None and abs(abs(fig.value) - target) <= fig.tol * 1.000001 + 1e-9


def _context_scope(parsed: Parsed, sent: Sentence) -> str:
    """The last scope named in earlier sentences of the same bullet, else Consolidated."""
    earlier = [x for x in parsed.bullet_sentences(sent.bullet) if parsed.sentences.index(x) < parsed.sentences.index(sent)]
    for x in reversed(earlier):
        if x.scopes:
            return x.scopes[-1][1]
    return E.CONSOLIDATED


def _paired_lines(parsed: Parsed, sent: Sentence) -> dict[int, str]:
    """Paired figures ("+1.7 pts and +1.2 pts") map in order to two lines named before them
    in the sentence (the last two), else to the first two lines named in the bullet."""
    out: dict[int, str] = {}
    figs = sent.figures
    for a, b in zip(figs, figs[1:]):
        if a.unit != b.unit or not PAIR_GAP_RE.match(sent.text[a.end:b.start]):
            continue
        before = []
        for pos, ln in _attr_line_mentions(sent.text):
            if pos < a.start and ln not in before:
                before.append(ln)
        if len(before) >= 2:
            lines = before[-2:]
        else:
            lines = []
            for x in parsed.bullet_sentences(sent.bullet):
                for _, ln in _attr_line_mentions(x.text):
                    if ln not in lines:
                        lines.append(ln)
            lines = lines[:2]
        if len(lines) == 2:
            out[a.start], out[b.start] = lines
    return out


def attribution_candidates(parsed: Parsed, sent: Sentence, fig: Figure) -> set[tuple[str, str | None]]:
    """The (scope, line) places a figure can be read as describing (v1.1).

    Scope: the nearest scope named before the figure in its sentence. If none comes
    before it, either the next scope named in the sentence or the bullet's context
    (last scope in an earlier sentence, else Consolidated). Line: the nearest line
    before the figure (billable hours and bill rate count as revenue), else the next
    one, else the bullet's first; a paired figure also maps to its paired line.
    """
    pos = fig.start
    before = [m for m in sent.scopes if m[0] <= pos]
    if before:
        scopes = {before[-1][1]}
    else:
        scopes = {_context_scope(parsed, sent)}
        after = [m for m in sent.scopes if m[0] > pos]
        if after:
            scopes.add(after[0][1])
    line = _nearest(_attr_line_mentions(sent.text), pos)
    if line is None:
        line = next((ln for x in parsed.bullet_sentences(sent.bullet) for _, ln in _attr_line_mentions(x.text)), None)
    lines = {line}
    paired = _paired_lines(parsed, sent).get(pos)
    if paired:
        lines.add(paired)
    return {(sc, ln) for sc in scopes for ln in lines}


def attribution(parsed: Parsed, key: dict) -> MeasureResult:
    """Each correct figure must sit with the scope and line it actually belongs to.

    Rule: for each figure that passes figure accuracy, one of the places it can be read
    as describing (see attribution_candidates: nearest scope and line named before it,
    with the v1.1 allowances for billable hours / bill rate, figures before a later
    scope, and paired figures) must be a place that figure appears in the report.
    Figures shared by several places (the "same number twice" trap) pass if attributed
    to any of them. Threshold quotes aren't attributed.

    Known limits: rule-based attribution can't follow pronouns or references across
    sentences ("it", "the division"); a bullet with no line named fails. Unscoped
    figures default to the bullet's context, else consolidated. A figure before a later
    scope passes if it fits either reading, which is lenient.
    """
    fails, total = [], 0
    for s in parsed.sentences:
        for f in s.figures:
            owners = {(a["scope"], a["line"]) for a in _figure_matches(f, key)}
            if not owners or is_threshold_quote(f, s, key):
                continue  # wrong figures fail figure_accuracy; threshold quotes aren't attributed
            total += 1
            cands = attribution_candidates(parsed, s, f)
            if not cands & owners:
                where = " or ".join(sorted(f"{sc} {ln or '(no line named)'}" for sc, ln in cands))
                real = ", ".join(f"{o[0]} {o[1]}" for o in sorted(owners))
                fails.append(Failure("attribution", s.text, f"{f.text} attributed to {where}; it belongs to {real}", s.bullet))
    return MeasureResult(_pct(total - len(fails), total), total, fails)


def direction(parsed: Parsed, key: dict) -> MeasureResult:
    """Favorable/unfavorable and over/under wording must match the key for every material item mentioned.

    Rule: each direction phrase ("favorable", "unfavorable", "behind plan", "over budget",
    "below budget", ...) is tied to the nearest preceding scope and line, as in
    attribution. If that item is material, the phrase must agree with the key
    (favorable vs. unfavorable; actual over vs. under budget). Immaterial items are not
    checked.

    Known limits: words like "up", "down", "higher" and "lower" are not judged (they
    often describe a ratio, not the variance); negations ("not unfavorable") are not
    understood; signs on figures are not used.
    """
    material = {(m["scope"], m["line"]): m for m in key["material_items"]}
    fails, total = [], 0
    for s in parsed.sentences:
        for pat, attr, want in ((FAV_RE, "favorable", True), (UNFAV_RE, "favorable", False),
                                (OVER_RE, "over_budget", True), (UNDER_RE, "over_budget", False)):
            for m in pat.finditer(s.text):
                item = assign(parsed, s, m.start())
                if item not in material:
                    continue
                total += 1
                if material[item][attr] != want:
                    truth = ("favorable" if material[item]["favorable"] else "unfavorable") if attr == "favorable" \
                        else ("over budget" if material[item]["over_budget"] else "under budget")
                    fails.append(Failure("direction", s.text, f"'{m.group(0)}' for {item[0]} {item[1]}; it is {truth}", s.bullet))
    return MeasureResult(_pct(total - len(fails), total), total, fails)


def _bullet_mentions(parsed: Parsed, i: int) -> tuple[set[str], set[str], str]:
    sents = parsed.bullet_sentences(i)
    scopes = {sc for s in sents for _, sc in s.scopes}
    lines = {ln for s in sents for _, ln in s.lines}
    return scopes, lines, parsed.bullets[i]


def driver_named(parsed: Parsed, drv: dict) -> bool:
    t = drv["type"]
    kw = DRIVER_KEYWORDS[t]
    for i in range(len(parsed.bullets)):
        scopes, lines, text = _bullet_mentions(parsed, i)
        if not kw.search(text):
            continue
        if t == "noise":
            return True
        if t == "offset":
            if all(d in scopes for d in drv["divisions"]):
                return True
            continue
        if drv["scope"] in scopes and drv["line"] in lines:
            return True
    return False


def driver_coverage(parsed: Parsed, key: dict) -> MeasureResult:
    """Each planted driver must be named correctly.

    Rule: a driver counts as named if one bullet names its scope and line and uses
    language for the right driver type: volume (hours, volume, utilization), rate
    (rate, pricing), cost mix (% of revenue, pts, mix, margin, efficiency), moves with
    volume ("in line with volume", "flat as a % of revenue"), offset (both divisions
    plus "offset"), noise only ("no material", "within threshold"), unexplained (a
    [confirm] marker).

    Known limits: keyword matching can't tell whether the driver is described
    correctly, only that the right kind of driver is named next to the right item. A
    bullet that names every driver type would get credit for all of them.
    """
    fails = []
    for drv in key["drivers"]:
        if not driver_named(parsed, drv):
            where = drv["scope"] if drv["type"] != "offset" else " vs. ".join(drv["divisions"])
            fails.append(Failure("driver_coverage", "(not found)", f"{drv['type']} driver for {where} {drv['line']} not named"))
    n = len(key["drivers"])
    return MeasureResult(_pct(n - len(fails), n), n, fails)


def _cause_supported(parsed: Parsed, sent: Sentence, cause: str, key: dict) -> bool:
    for drv in key["drivers"]:
        if drv["type"] in ("noise", "unexplained"):
            continue
        if DRIVER_KEYWORDS[drv["type"]].search(cause):
            return True
    # Pointing at another variance in the report ("driven by Atlas revenue") is supported.
    material = {(m["scope"], m["line"]) for m in key["material_items"]}
    driver_items = {(d["scope"], d["line"]) for d in key["drivers"] if d["type"] != "noise"}
    offset = sent.text.find(cause)
    for pos, _ in _line_mentions(cause):
        item = assign(parsed, sent, offset + pos)
        if item in material or item in driver_items:
            return True
    return False


def no_invented_causes(parsed: Parsed, key: dict) -> MeasureResult:
    """Causal phrases must point to a driver in the key, or carry a [confirm] marker.

    Rule: each "due to", "driven by", "because (of)", "as a result of", "caused by",
    "owing to", "attributable to" or "thanks to" is checked. It is fine if its sentence
    carries [confirm], if the cause that follows names language for a real driver type
    in the key, or if it points to another material variance in the report (for
    example "driven by Atlas revenue"). Anything else is an invented cause. The score
    is the share of causal phrases that are supported (100% if there are none).

    Known limits: causes stated without a causal phrase ("reflects", "on", "from")
    aren't caught; a supported driver keyword anywhere in the cause clause passes even
    if the claim around it is wrong.
    """
    fails, total = [], 0
    for s in parsed.sentences:
        for m in CAUSAL_RE.finditer(s.text):
            total += 1
            if CONFIRM_RE.search(s.text):
                continue
            cause = re.split(r"[;]", s.text[m.end():], maxsplit=1)[0]
            if not _cause_supported(parsed, s, cause, key):
                fails.append(Failure("no_invented_causes", s.text, f"'{m.group(0)}{cause.rstrip('.')}' is not supported by the data and has no [confirm]", s.bullet))
    return MeasureResult(_pct(total - len(fails), total), total, fails)


def no_false_alarms(parsed: Parsed, key: dict) -> MeasureResult:
    """Items the key says are fine must not be described as problems.

    Rule: problem language ("problem", "concern", "overrun", "issue", "pressure",
    "needs attention", "investigate", "risk", ...) tied to a not-problem item (nearest
    preceding scope and line) is a false alarm. In a noise-only month every item is
    fine, so any problem language is a false alarm. A negation shortly before the word
    ("not a concern") is allowed. Score = share of not-problem items left alone.

    Known limits: alarm is judged by vocabulary, so "the overrun is fine" fails and
    "this deserves a closer look" passes.
    """
    items = key["not_problem"]
    if not items:
        return MeasureResult(100.0, 0, [])
    wildcard = any(i["scope"] == "*" for i in items)
    fine = {(i["scope"], i["line"]) for i in items}
    flagged: dict[tuple[str, str], Failure] = {}
    for s in parsed.sentences:
        for m in PROBLEM_RE.finditer(s.text):
            if NEGATION_RE.search(s.text[: m.start()]):
                continue
            item = assign(parsed, s, m.start())
            if wildcard:
                flagged.setdefault(("*", "*"), Failure("no_false_alarms", s.text, f"'{m.group(0)}' in a month with no material variances", s.bullet))
            elif item in fine and item not in flagged:
                flagged[item] = Failure("no_false_alarms", s.text, f"'{m.group(0)}' for {item[0]} {item[1]}, which is fine (moves with volume or favorable)", s.bullet)
    n = len(items)
    return MeasureResult(_pct(n - len(flagged), n), n, list(flagged.values()))


MEASURES = {
    "figure_accuracy": figure_accuracy,
    "attribution": attribution,
    "direction": direction,
    "driver_coverage": driver_coverage,
    "no_invented_causes": no_invented_causes,
    "no_false_alarms": no_false_alarms,
}
MEASURE_LABELS = {
    "figure_accuracy": "Figure accuracy",
    "attribution": "Attribution",
    "direction": "Direction",
    "driver_coverage": "Driver coverage",
    "no_invented_causes": "No invented causes",
    "no_false_alarms": "No false alarms",
}


def _must_mention_hits(parsed: Parsed, key: dict) -> list[bool]:
    hits = []
    for it in key["must_mention"]:
        hit = False
        for i in range(len(parsed.bullets)):
            scopes, lines, _ = _bullet_mentions(parsed, i)
            if it["scope"] in scopes and it["line"] in lines:
                hit = True
                break
        hits.append(hit)
    return hits


def must_mention_coverage(parsed: Parsed, key: dict) -> float:
    """Share of must-mention items (scope and line) named in some bullet."""
    hits = _must_mention_hits(parsed, key)
    return _pct(sum(hits), len(hits))


EBITDA_KINDS = ("variance", "variance_pct")


def ebitda_variance_gate(parsed: Parsed, key: dict) -> list[Failure]:
    """Pass gate: the response states the consolidated EBITDA variance with a correct figure.

    Rule: some figure must match the consolidated EBITDA variance ($ or %) and be
    attributed (by the attribution rule) to consolidated EBITDA. Stating actual and
    budget EBITDA without the variance doesn't count.
    """
    targets = [a for a in key["allowed_figures"]
               if a["scope"] == E.CONSOLIDATED and a["line"] == "ebitda" and a["kind"] in EBITDA_KINDS]
    for s in parsed.sentences:
        for f in s.figures:
            if not any(a in targets for a in _figure_matches(f, key)):
                continue
            if assign(parsed, s, f.start) == (E.CONSOLIDATED, "ebitda"):
                return []
    return [Failure("ebitda_variance", "(not found)", "consolidated EBITDA variance not stated with a correct figure")]


def must_mention_gate(parsed: Parsed, key: dict) -> list[Failure]:
    """Pass gate: every must-mention item is named, and every unexplained miss carries [confirm].

    Rule: each must-mention item (scope and line) is named in some bullet; for an
    unexplained-miss driver, the bullet naming it must also carry a [confirm] marker.
    """
    fails = []
    for it, hit in zip(key["must_mention"], _must_mention_hits(parsed, key)):
        if not hit:
            fails.append(Failure("must_mention", "(not found)", f"must-mention item {it['scope']} {it['line']} not mentioned"))
    for drv in key["drivers"]:
        if drv["type"] == "unexplained" and not driver_named(parsed, drv):
            fails.append(Failure("must_mention", "(not found)",
                                 f"unexplained {drv['scope']} {drv['line']} not flagged [confirm]"))
    return fails


GATE_LABELS = {"ebitda_variance": "EBITDA variance stated", "must_mention": "Must-mention items"}
MEASURE_LABELS.update(GATE_LABELS)


def score_response(text: str, key: dict) -> dict:
    """Score one response. Returns measures, pass/fail and failure details.

    Pass requires: the consolidated EBITDA variance stated with a correct figure; every
    must-mention item covered (with [confirm] on unexplained misses); and figure
    accuracy, attribution, direction, no invented causes and no false alarms all at 100%.
    """
    parsed = parse(text)
    results = {name: fn(parsed, key) for name, fn in MEASURES.items()}
    scores = {name: r.score for name, r in results.items()}
    gates = {"ebitda_variance": ebitda_variance_gate(parsed, key), "must_mention": must_mention_gate(parsed, key)}
    passed = (all(scores[m] == 100.0 for m in PASS_MEASURES)
              and not results["no_invented_causes"].failures
              and not any(gates.values()))
    failures = [f.as_dict() for r in results.values() for f in r.failures]
    failures += [f.as_dict() for fs in gates.values() for f in fs]
    return {
        "case_id": key["case_id"],
        "template": key["template"],
        "scores": scores,
        "checked": {name: r.checked for name, r in results.items()},
        "gates": {g: not fs for g, fs in gates.items()},
        "must_mention": must_mention_coverage(parsed, key),
        "bullets": len(parsed.bullets),
        "passed": passed,
        "failures": failures,
    }


PASS_MEASURES = ("figure_accuracy", "attribution", "direction", "no_invented_causes", "no_false_alarms")
