# fpa-ai-evals

A free, deterministic test harness that measures whether AI-written variance commentary can be trusted.

## The problem

AI can draft month-end variance commentary in seconds. But in finance a wrong number, a figure pinned on the wrong division, or a confidently invented reason is worse than no draft at all, because it reads as finished and goes to the CFO. So the useful question isn't "can AI write commentary?" It's "how do you know when it's safe to rely on?"

This repo answers that the way you'd test any control: build cases where the right answer is known, run the model, score the output against an answer key, and keep the scorecard. It's about *measuring* AI in finance, not just using it.

## Results at a glance

Responses passing the bar (out of 40):

| Run | Dev set (scorer v1.1) | Held-out (scorer frozen) |
|---|---:|---:|
| `template` | 31/40 | 31/40 |
| `sloppy` | 1/40 | 1/40 |
| Claude Opus 5.5 | 39/40* | 17/40 |

\*After fixing scorer gaps found on this run.

On the held-out set, 4 of Claude's 23 failures were real misses: in offset cases it left out consolidated revenue. 18 were the scorer misreading correct commentary, and one is borderline. The scorer fixes overfit to the dev set's wording, so v2 will score a structured figures table instead of prose.

## What the harness does

1. **Generates 40 synthetic months** for a made-up services company: six divisions (Atlas, Birch, Cobalt in North; Dune, Ember, Fjord in South), with revenue, direct labor, subcontractors, indirect labor and other opex, gross margin and EBITDA, and billable hours and bill rate so the revenue variance splits into volume and rate. Each month is built from a **scenario template** that plants a known driver or trap:

   | Template | What's planted | What correct commentary does |
   |---|---|---|
   | `volume_miss` | Hours down, rate flat | Names volume as the driver |
   | `rate_win` | Rate up, hours flat | Names rate as the driver |
   | `cost_overrun` | A variable cost line's % of revenue rises | Calls it a cost mix / efficiency issue, not volume |
   | `cost_with_volume` | A cost line over budget in $ but flat as a % of revenue | Says it moved in line with volume. **Not** a problem |
   | `offsetting_divisions` | Consolidated flat; one division up, another down | Names the offset and both divisions |
   | `favorable_cost` | A cost line under budget | Gets the direction right (trap for sign errors) |
   | `same_number_twice` | Two lines or divisions with an identical variance | Attributes each correctly (trap for attribution) |
   | `noise_only` | Nothing over threshold | Says there are no material drivers. Doesn't invent one |
   | `unexplained_miss` | A fixed-cost overrun with no driver in the data | Flags it `[confirm with division lead]` instead of guessing |

   Each case writes `prompt.md` (the variance report plus fixed instructions: 3–6 bullets, lead with EBITDA, only use figures from the report, mark unsupported causes `[confirm]`) and `answer_key.yaml` (planted drivers, must-mention items, items that must not be called problems, the right direction for each material item, and every allowed figure by scope and line). A model never sees the answer key. Materiality: a variance is material only if it's at least $50.0K **and** at least 2.0% of budget.

2. **Gets commentary from a "model"**: the built-in `template` or `sloppy` baselines, or `external` responses written outside the harness (by hand or by an AI).

3. **Scores every response on six measures**, each 0–100%, with no AI in the grading loop:

   | # | Measure | Rule |
   |---|---|---|
   | 1 | **Figure accuracy** | Every $ and % figure in the text matches a figure in the report, within the rounding the text implies. Parses $K/$M, signs, parentheses and "pts". |
   | 2 | **Attribution** | Each correct figure sits in the same sentence or bullet as the scope (division, region, consolidated) and line it belongs to. A right number in the wrong place fails here even though it passes #1. |
   | 3 | **Direction** | Favorable/unfavorable and over/under wording matches the key for every material item mentioned. |
   | 4 | **Driver coverage** | Each planted driver is named correctly: volume vs. rate vs. cost mix vs. moves-with-volume vs. offset vs. no-material-drivers vs. `[confirm]`. |
   | 5 | **No invented causes** | Every causal phrase ("due to," "driven by," "because," "as a result of," ...) points to a driver in the key, points to another variance in the report, or carries `[confirm]`. |
   | 6 | **No false alarms** | Items the key says are fine (a cost moving with volume, a favorable cost, noise under threshold) aren't described as problems. |

4. **The pass bar.** A response **passes** only if all three of these hold:
   1. It states the **consolidated EBITDA variance with a correct figure** ($ or %), attributed to consolidated EBITDA.
   2. It covers **every must-mention item** in the answer key (consolidated EBITDA plus each planted driver's scope and line), and flags every unexplained miss with **`[confirm]`**.
   3. Figure accuracy, attribution, direction, no invented causes and no false alarms are **all 100%**.

   That's the bar for "safe to send to a CFO": it leads with the number that matters, covers what matters, gets every number right and in the right place, points every variance the right way, makes up no reasons and raises no false alarms. Driver coverage is reported but doesn't decide pass/fail on its own. It measures how well a draft *explains*, beyond the must-mention items.

5. **Reports a scorecard**: averages by measure, pass rate, results by scenario template (weakest first, so you can see where a model breaks), and a failure list with the case, the measure, the offending sentence and why it failed. Saved as Markdown and Excel (Summary, By scenario, Failures, All responses) under `results/<run>/`. `compare` shows two runs side by side.

### Scoring rules and their known limits

Every rule is plain regex and bookkeeping in [`src/fpa_evals/scoring.py`](src/fpa_evals/scoring.py), one function per measure, each with a docstring stating its rule and limits. Same input, same scorecard, every time.

- **Figure accuracy.** A figure matches if its magnitude is within half a unit of its last written digit of any figure in the report with the same unit ($, % or pts). So "$187.4K" is checked to ±$50 and "$0.19M" to ±$5K. "%" and "pts" are different units: a 2.5-pt change written as "2.5%" fails. *Limits:* signs aren't checked here (direction judges direction from words), so "-$120K" and "$120K" both match. A wrong figure that happens to equal some other figure in the report passes (attribution may still catch it). Numbers with no $, % or pts, like hours, aren't checked. *v1.1:* a figure equal to the materiality threshold ($50.0K or 2.0%), in a sentence that says "threshold" or "materiality", is allowed as a quote of the instructions.
- **Attribution.** Each figure is tied to the nearest preceding scope and line named in its sentence, else the next one in the sentence, else the first one in its bullet. Unscoped figures default to consolidated. "% of revenue" and "in line with revenue" don't count as naming the revenue line. Figures shared by two places (the `same_number_twice` trap) pass if attributed to either. *v1.1:* "billable hours" and "bill rate" count as the revenue line (the revenue bridge). "with revenue up …" names revenue (v1 dropped "revenue" after any "with"). A figure with no scope before it in its sentence passes if it belongs to either the next scope named or the bullet's context (else consolidated). Paired figures ("3.1 pts and 0.4 pts") map in order to the two lines named before them. *Limits:* can't follow pronouns or references across sentences ("it", "the division"). A bullet that never names a line fails. The before-a-later-scope allowance accepts either reading, which is lenient.
- **Direction.** Phrases like "favorable", "unfavorable", "behind plan", "over budget" and "below budget" are tied to an item the same way and checked against the key for material items. *Limits:* "up", "down", "higher" and "lower" aren't judged (they often describe a ratio rather than the variance). Negations ("not unfavorable") aren't understood.
- **Driver coverage.** A driver counts as named if one bullet names its scope and line and uses language for the right driver type (for example "hours" or "volume"; "rate" or "pricing"; "% of revenue" or "pts"; "in line with volume"; "offset" plus both divisions; "no material" or "nothing is material"; `[confirm`). *Limits:* keyword matching can't tell whether the explanation is good, only that the right kind of driver is named next to the right item. A bullet that names every driver type would get credit for all of them.
- **No invented causes.** *Limits:* causes stated without a causal phrase ("reflects", "on", "from") aren't caught. Pointing at another variance ("driven by Atlas revenue") counts as supported. A supported driver keyword anywhere in the cause passes, even if the claim around it is wrong.
- **No false alarms.** Problem vocabulary ("concern", "overrun", "issue", "pressure", "needs attention", "investigate", "risk", ...) tied to a fine item is a false alarm. In a noise-only month, any problem language is. "not a concern" is allowed. *Limits:* judged by vocabulary, so "the overrun is fine" fails and "this deserves a closer look" passes.
- **Pass gates.** *EBITDA variance:* some figure must match the consolidated EBITDA variance ($ or %) and be attributed to consolidated EBITDA by the attribution rule. Stating actual and budget alone doesn't count. *Must-mention:* each must-mention item's scope and line must be named in one bullet, and each unexplained-miss item must be named in a bullet that carries `[confirm`. Gate failures appear in the failure list as "EBITDA variance stated" or "Must-mention items". *Limits:* naming an item is enough; the gate doesn't judge what's said about it.

## Sample scorecards

Committed under [`results/sample/`](results/sample/): the full Markdown and Excel scorecards for both baselines, plus the sloppy run's seeded error log.

| Measure | `template` | `sloppy` |
|---|---:|---:|
| **Pass rate** | **77.5%** (31/40) | **2.5%** (1/40) |
| Figure accuracy | 100.0% | 87.6% |
| Attribution | 100.0% | 90.3% |
| Direction | 100.0% | 89.2% |
| Driver coverage | 79.2% | 50.8% |
| No invented causes | 100.0% | 60.0% |
| No false alarms | 100.0% | 100.0% |

- **`template`** is rule-based commentary built straight from the report numbers (it never sees the answer key). It's exact on figures, attribution and direction and raises no false alarms, but it's a weak *explainer*: it scores 0% driver coverage on `unexplained_miss` (never says `[confirm]`), 50% on `cost_with_volume` (never says "in line with volume") and 67% on `offsetting_divisions` (never names the offset). It fails the 9 `unexplained_miss` and `offsetting_divisions` cases, and only on the must-mention gate: a rule-based draft can't tell that an overrun has no driver in the data (so no `[confirm]`), and it lists only material items, so it never mentions the flat consolidated revenue that an offset explanation needs.
- **`sloppy`** is the template output with seeded, logged errors: about 15% of figures off by a transposed digit or a rounding slip, figures attributed to the wrong division, flipped favorable/unfavorable words, invented causes and dropped drivers (72 figure slips, 20 invented causes, 13 missed drivers, 9 wrong attributions and 7 flipped directions across the 40 cases). It exists to prove each scorer catches what it should. The tests use the error log as truth and check that every seeded error is caught by its scorer. It seeds no false alarms; that measure is tested with hand-written trap responses instead.

### Claude run

**claude-run-1: Claude Opus 5.5** (`claude-opus-5-5`), run in Claude Code with tools in a fresh session in the export folder, following the steps below. It checked its own figures against each report with a script before writing. Full scorecard (current scorer, v1.1): [`results/sample/claude-run-1/`](results/sample/claude-run-1/).

**Before and after the scorer fixes.** Run 1 was first scored with scorer v1 and committed as scored. Reading its failures showed gaps in the scorer itself, so scorer v1.1 fixes the general ones (every reason in the v1 failure table below except case_030), with new tests built from new example sentences. The v1 table that follows is kept as originally scored.

| Run | v1 pass rate | v1.1 pass rate | v1.1 figure accuracy | v1.1 attribution | v1.1 driver coverage |
|---|---:|---:|---:|---:|---:|
| `template` | 77.5% (31/40) | 77.5% (31/40) | 100.0% | 100.0% | 79.2% |
| `sloppy` | 2.5% (1/40) | 2.5% (1/40) | 87.6% | 90.3% | 50.8% |
| `claude-run-1` (Opus 5.5) | 42.5% (17/40) | **97.5% (39/40)** | 100.0% | 99.8% | 91.7% |

The fixes change nothing for the template or sloppy runs: every measure is identical, and the sloppy run's seeded errors are all still caught. Direction, no invented causes and no false alarms are 100% for Claude under both versions. Under v1.1 Claude fails only **case_030**: "North was on plan at $3,921.9K vs. $3,915.1K" doesn't say which line (it's North EBITDA). That failure is deliberately left in place. Its remaining driver-coverage misses don't affect pass/fail: four costs that moved with volume were described in words the vocabulary doesn't cover ("scaled with it"), and four offsets were named without both divisions in the same bullet.

**As scored with v1:**

| Measure | `template` | `claude-run-1` |
|---|---:|---:|
| **Pass rate** | **77.5%** (31/40) | **42.5%** (17/40) |
| Figure accuracy | 100.0% | 98.7% |
| Attribution | 100.0% | 98.3% |
| Direction | 100.0% | 100.0% |
| Driver coverage | 79.2% | 81.7% |
| No invented causes | 100.0% | 100.0% |
| No false alarms | 100.0% | 100.0% |

Claude passes 4 cases the template fails: the [confirm] and offset cases it can explain (case_015, case_018, case_035, case_040). It fails 18 that the template passes. The 23 failed cases and the scorer's reasons:

| Failed cases | Measure | Scorer's reason |
|---|---|---|
| case_010, case_021, case_022, case_028, case_029, case_030, case_031, case_032, case_033, case_038 | Figure accuracy | Quotes the materiality threshold ("below the 2.0% threshold", "$50.0K and 2.0%"). Those figures come from the instructions, not the report tables, so they aren't in the allowed figures. |
| case_004, case_009, case_010, case_013, case_017, case_023, case_026, case_027, case_031, case_034 | Attribution | An hours % in a cost-line bullet ("billable hours were … (-0.2%), so the overrun isn't volume-driven") is attributed to the cost line, because "billable hours" isn't read as part of the revenue bridge. |
| case_007, case_019 | Attribution | "with revenue up $266.9K": the rule that ignores "in line with revenue" also drops "revenue" after any "with", so the figure is tied to EBITDA. |
| case_012, case_013, case_026 | Attribution | Paired figures ("indirect labor and other opex … +1.7 pts and +1.2 pts") are both tied to the nearest line. |
| case_001, case_037 | Attribution | Consolidated figures that come before a division named later in the same sentence are tied to that division. |
| case_030 | Attribution | "North was on plan at $3,921.9K vs. $3,915.1K" doesn't name the line (North EBITDA). |

On review of every flagged sentence, the commentary is correct except case_030, which is genuinely ambiguous. The other failures are scorer gaps, fixed in v1.1 above. Claude made no direction errors, invented no causes and raised no false alarms. It flagged every unexplained miss and every unexplained volume swing with [confirm].

## Held-out set

Scorer v1.1 was tuned on what Claude run 1 exposed in the dev set (`cases/`, seed 2026), so a dev-set score is no longer a clean measure. `cases_holdout/` holds 40 new cases from the same 9 scenario templates with seed 2. The scorer is frozen for it at commit `4d94026`: see [`FROZEN_SCORER.md`](FROZEN_SCORER.md), which also records a hash of `scoring.py` that a test checks.

Baselines on the held-out set (scorecards under [`results/holdout/`](results/holdout/)):

| Measure | `template` | `sloppy` |
|---|---:|---:|
| **Pass rate** | **77.5%** (31/40) | **2.5%** (1/40) |
| Figure accuracy | 100.0% | 89.1% |
| Attribution | 100.0% | 87.7% |
| Direction | 100.0% | 84.7% |
| Driver coverage | 79.2% | 42.5% |
| No invented causes | 100.0% | 55.0% |
| No false alarms | 100.0% | 100.0% |

The template fails the same 9 blind-spot cases as on the dev set (5 `unexplained_miss`, 4 `offsetting_divisions`), each only on the must-mention gate. Sloppy has 118 seeded errors here (64 figure slips, 22 invented causes, 12 missed drivers, 11 wrong attributions, 9 flipped directions).

To run an AI on it, use the same steps as below with `--cases cases_holdout`:

```bash
python -m fpa_evals export --cases cases_holdout --out ~/Desktop/Github/fpa-ai-evals-holdout-run
python -m fpa_evals --results results/holdout import --cases cases_holdout --from ~/Desktop/Github/fpa-ai-evals-holdout-run --name claude-holdout-1
```

### Held-out Claude run

**claude-holdout-1: Claude Opus 5.5** (`claude-opus-5-5`), scored with the frozen scorer v1.1 (commit `4d94026`, `scoring.py` hash checked). Full scorecard: [`results/holdout/claude-holdout-1/`](results/holdout/claude-holdout-1/).

| Measure | `template` | `sloppy` | `claude-holdout-1` |
|---|---:|---:|---:|
| **Pass rate** | **77.5%** (31/40) | **2.5%** (1/40) | **42.5%** (17/40) |
| Figure accuracy | 100.0% | 89.1% | 100.0% |
| Attribution | 100.0% | 87.7% | 97.8% |
| Direction | 100.0% | 84.7% | 100.0% |
| Driver coverage | 79.2% | 42.5% | 92.5% |
| No invented causes | 100.0% | 55.0% | 85.0% |
| No false alarms | 100.0% | 100.0% | 100.0% |

Claude passes 4 cases the template fails (the `unexplained_miss` cases case_002, case_023, case_034, case_037, each flagged with `[confirm]`) and fails 18 the template passes. The 23 failed cases and the scorer's reasons (driver-coverage misses are left out, since they don't decide pass/fail):

| Case | Template | Failed on | Scorer's reason | Reading |
|---|---|---|---|---|
| case_001 | `volume_miss` | Attribution | Paired "12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue" after "indirect labor and other opex": the four figures aren't split across the two lines. | Scorer gap A |
| case_003 | `offsetting_divisions` | Must-mention, attribution | Consolidated revenue not mentioned. Also a paired "15.0% vs. 11.6% and 9.4% vs. 7.3%". | **Genuine miss** (+ gap A) |
| case_004 | `volume_miss` | Attribution | Paired "vs." figures (gap A). "-$129.2K in Dune" after "consolidated" in the same parenthesis is tied to consolidated direct labor. | Scorer gaps A, E |
| case_006 | `cost_overrun` | No invented causes | "South region EBITDA … is material because of Ember" is read as an unsupported cause. | Scorer gap B |
| case_007 | `volume_miss` | Attribution | Paired "vs." figures. | Scorer gap A |
| case_011 | `rate_win` | No invented causes | "… is material because of Dune". | Scorer gap B |
| case_015 | `same_number_twice` | Attribution | "The overrun is split across two divisions: Birch (North) +$91.5K (+18.4%) … EBITDA …": the bullet never names subcontractors (the previous bullet does), so the figures go to the EBITDA named later in the sentence. | Borderline: the bullet doesn't name its line (like dev case_030), though the meaning is clear |
| case_016 | `volume_miss` | Attribution | Paired "vs." figures. | Scorer gap A |
| case_017 | `volume_miss` | Attribution | Paired "vs." figures. | Scorer gap A |
| case_018 | `same_number_twice` | Attribution | "hours on budget … at a flat $180.00/hr" is tied to direct labor, not the revenue bridge. "Both Atlas direct lines are over by the same $155.6K" names no line. | Scorer gaps C, D |
| case_019 | `unexplained_miss` | No invented causes | "… is material because of Dune". | Scorer gap B |
| case_020 | `cost_overrun` | Attribution | "at a flat $180.00/hr" tied to direct labor. | Scorer gap C |
| case_021 | `offsetting_divisions` | Must-mention | Consolidated revenue not mentioned. | **Genuine miss** |
| case_022 | `favorable_cost` | Attribution | "at a flat $122.00/hr" tied to direct labor. | Scorer gap C |
| case_024 | `cost_overrun` | Attribution | "at a flat $128.00/hr" tied to subcontractors. | Scorer gap C |
| case_025 | `cost_overrun` | Attribution | "at a flat $135.00/hr" tied to subcontractors. | Scorer gap C |
| case_026 | `rate_win` | No invented causes | "… are material because of Fjord". | Scorer gap B |
| case_027 | `offsetting_divisions` | Must-mention | Consolidated revenue not mentioned (it gives the consolidated average bill rate and hours, not the revenue variance). | **Genuine miss** |
| case_029 | `favorable_cost` | No invented causes | "… is material because of Ember". | Scorer gap B |
| case_030 | `favorable_cost` | No invented causes | "… are material because of Fjord". | Scorer gap B |
| case_032 | `same_number_twice` | Attribution | "at a flat $148.00/hr" tied to direct labor; "Both Atlas direct lines … $155.3K" names no line. | Scorer gaps C, D |
| case_033 | `offsetting_divisions` | Must-mention | Consolidated revenue not mentioned. | **Genuine miss** |
| case_039 | `same_number_twice` | Attribution | "at a flat $174.00/hr" tied to direct labor; "Both Cobalt direct lines … $154.8K" names no line. | Scorer gaps C, D |

On review of every flagged sentence: 4 failures are genuine. In each `offsetting_divisions` case Claude names both offsetting divisions but never states consolidated revenue, which the pass bar requires. case_015 is borderline. The other 18 fail only on scorer gaps; the commentary is correct. Claude made no figure or direction errors and raised no false alarms. Driver-coverage misses that don't affect pass/fail: four costs that moved with volume weren't described in the vocabulary the scorer knows (case_014, case_028, case_038, case_040), and case_015's subcontractor overrun wasn't named as cost mix.

**Scorer gaps found on the held-out set (not fixed: the scorer is frozen).** Per [`FROZEN_SCORER.md`](FROZEN_SCORER.md), these get fixed on the dev set as a new scorer version, and the held-out set is then reported under both versions.

- **A. Paired "vs." figures.** v1.1 maps paired figures ("3.1 pts and 0.4 pts") in order to two lines, but not paired actual-vs-budget figures ("12.1% vs. 10.7% and 9.3% vs. 8.2% of revenue" after "indirect labor and other opex"). 6 cases.
- **B. "Material because of <division>".** A region variance said to be material "because of Ember" points to another variance in the report, but a division named without a line isn't recognized as one, so it's counted as an invented cause. 6 cases.
- **C. Bill rate written as "$X/hr".** The revenue-bridge allowance covers "billable hours", "hours were/of …" and "bill rate", but not "hours on budget … at a flat $180.00/hr", so the rate is tied to the cost line. 7 cases.
- **D. Collective line references.** "Both Atlas direct lines are over by the same $155.6K" means direct labor and subcontractors, but names neither. 3 cases, all also failing on C. Close to the known limit on references.
- **E. Scope after the figure inside a list.** "(-$126.8K consolidated; -$129.2K in Dune)": the Dune figure is tied to the preceding "consolidated". 1 case, also failing on A.

**What this means for the scorer.** The v1.1 fixes didn't generalize: they covered the phrasings Claude used on the dev set, and the held-out run used new phrasings for the same ideas (paired figures written as actual vs. budget, bill rate written as "$X/hr"), which the scorer misread again. Patching each new phrasing would only repeat that, so scorer v1.1 stays frozen and the held-out results above stand as reported. The planned v2 stops parsing prose for figures: each response will have to include a structured figures table (scope, line, figure, favorable/unfavorable) alongside its bullets, and the scorer will check figures, attribution and direction against that table instead of inferring them from sentences.

## How to test an AI for free

No API keys and no paid services. The harness makes no network calls. You run the AI by hand in a separate Claude Code session.

1. Export the prompts (only the prompts, no answer keys) to a folder **outside** this repo:
   ```bash
   python -m fpa_evals export --out ~/Desktop/Github/fpa-ai-evals-run
   ```
2. Open a **fresh** Claude Code session in that folder. Ask it to read `README.txt` and write a `response.md` for every `case_NNN/prompt.md`.
3. Import and score:
   ```bash
   python -m fpa_evals import --from ~/Desktop/Github/fpa-ai-evals-run --name claude-run-1
   python -m fpa_evals compare template claude-run-1
   ```
   Import rejects the folder with a clear message if any case is missing a `response.md` or if there are extra folders.

**Why a fresh session in a separate folder matters:** the answer keys live in this repo. A session that has opened this repo, or can browse into it, may have seen the planted drivers, and its score would measure memory, not judgment. That's answer-key contamination. The export folder holds nothing but prompts, export refuses to write inside the repo, and a fresh session starts with no context. (It's also why no Claude responses were generated in the session that built this harness: that session had seen the keys.)

## Setup

Python 3.10+. The environment lives outside the repo because this folder syncs to iCloud:

```bash
python3.15 -m venv ~/.venvs/fpa-ai-evals
source ~/.venvs/fpa-ai-evals/bin/activate
pip install -e ".[dev]"
```

Then:

```bash
python -m fpa_evals generate                 # the 40 cases, under cases/
python -m fpa_evals run --model template     # responses under runs/template/
python -m fpa_evals run --model sloppy
python -m fpa_evals score --run template     # prints and saves results/template/
python -m fpa_evals compare template sloppy
pytest
```

`scripts/make_sample_results.sh` regenerates everything under `results/sample/`.

Layout: `src/fpa_evals/` holds `engine.py` (the self-contained variance engine), `cases.py` (scenario templates, prompts, answer keys), `baselines.py`, `scoring.py`, `runs.py` (baseline runs, export, import), `report.py` (scorecards, Excel, compare) and `cli.py`. Generated cases are committed under `cases/` so results can be checked. Each case folder also has `report.yaml`, the report's numbers in structured form, which the template baseline reads. It's never exported.

## Known limits

- **Rule-based scoring.** Deterministic and checkable, but it matches words and numbers, not meaning. See the limits listed under each rule above. A response can game the keyword measures, and a careful human writer can occasionally trip a rule.
- **English-only parsing**, US-style figures ($1,234.5K), and the vocabulary in `scoring.py`.
- **Synthetic data.** One made-up company, one month per case, nine scenario types. Real months have several drivers at once, accruals, reclasses and context no report shows.

## What I'd add next

- Scorer v2: each response includes a structured figures table (scope, line, figure, favorable/unfavorable), and figures, attribution and direction are checked against it instead of parsed from prose.
- AI-assisted grading for the judgment calls (is the driver explanation actually right?), checked against human labels before it's trusted.
- More scenario templates: mix shift between divisions, one-time items, accrual reversals, months with two drivers at once.
- Scoring the draft commentary from [fpa-variance-mcp](https://github.com/gregcircelli/fpa-variance-mcp)'s close agent directly.

## How this was built

Designed by me, built with Claude Code. I set the test cases, the scoring rules and the pass bar, and checked the results.

## License

MIT. See [LICENSE](LICENSE).
