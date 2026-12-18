"""Command line: python -m fpa_evals <command>.

    generate                      create the 40 cases under cases/
    run --model template|sloppy   write a baseline's responses under runs/<model>/
    score --run NAME [--out DIR]  print and save a scorecard (default results/<run>/)
    compare RUN_A RUN_B           side-by-side changes between two runs
    export --out DIR              write prompts only (no answer keys) outside the repo
    import --from DIR --name NAME read response.md files into runs/NAME/ and score them

generate, run, score, export and import also take their own --cases DIR, e.g. to work on the
held-out set: python -m fpa_evals score --cases cases_holdout --run holdout-template
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import cases as C
from . import report as R
from . import runs


def _paths(args) -> tuple[Path, Path, Path]:
    cases = getattr(args, "cmd_cases", None) or args.cases
    return Path(cases), Path(args.runs), Path(args.results)


def _cases_option(parser: argparse.ArgumentParser) -> None:
    """Per-command --cases; overrides the global one when given."""
    parser.add_argument("--cases", dest="cmd_cases", default=None,
                        help="cases folder for this command (e.g. cases_holdout)")


def _score_and_save(name: str, args, out: str | None) -> dict:
    cases_dir, runs_dir, results_dir = _paths(args)
    card = R.score_run(name, cases_dir, runs_dir)
    md, xl = R.save_scorecard(card, Path(out) if out else results_dir / name)
    print(R.render_markdown(card, max_failures=args.max_failures))
    print(f"Saved {md} and {xl}")
    return card


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="fpa_evals", description="FP&A AI evals harness")
    p.add_argument("--cases", default="cases", help="cases folder (default: cases)")
    p.add_argument("--runs", default="runs", help="runs folder (default: runs)")
    p.add_argument("--results", default="results", help="results folder (default: results)")
    sub = p.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generate", help="create the test cases")
    g.add_argument("--seed", type=int, default=C.DEFAULT_SEED)
    _cases_option(g)

    r = sub.add_parser("run", help="run a built-in baseline")
    r.add_argument("--model", required=True, choices=runs.BASELINES)
    r.add_argument("--name", help="run name (default: the model name)")
    _cases_option(r)

    s = sub.add_parser("score", help="score a run and save its scorecard")
    s.add_argument("--run", required=True)
    s.add_argument("--out", help="output folder (default: results/<run>)")
    s.add_argument("--max-failures", type=int, default=25, help="failures to print (all are saved)")
    _cases_option(s)

    c = sub.add_parser("compare", help="compare two runs")
    c.add_argument("run_a")
    c.add_argument("run_b")

    e = sub.add_parser("export", help="export prompts only, outside the repo")
    e.add_argument("--out", required=True)
    _cases_option(e)

    i = sub.add_parser("import", help="import and score external responses")
    i.add_argument("--from", dest="src", required=True)
    i.add_argument("--name", required=True)
    i.add_argument("--max-failures", type=int, default=25)
    _cases_option(i)

    args = p.parse_args(argv)
    cases_dir, runs_dir, _ = _paths(args)
    try:
        if args.cmd == "generate":
            all_cases = C.generate_cases(args.seed)
            C.write_cases(all_cases, cases_dir)
            counts = {t: sum(1 for x in all_cases if x.template == t) for t in C.TEMPLATE_COUNTS}
            print(f"Wrote {len(all_cases)} cases to {cases_dir}/ (seed {args.seed})")
            for t, n in counts.items():
                print(f"  {t:<22} {n}")
        elif args.cmd == "run":
            out = runs.run_baseline(args.model, cases_dir, runs_dir, args.name)
            print(f"Wrote {len(runs.load_run(out.name, runs_dir))} responses to {out}/")
        elif args.cmd == "score":
            _score_and_save(args.run, args, args.out)
        elif args.cmd == "compare":
            a = R.score_run(args.run_a, cases_dir, runs_dir)
            b = R.score_run(args.run_b, cases_dir, runs_dir)
            print(R.compare(a, b))
        elif args.cmd == "export":
            written = runs.export_prompts(cases_dir, Path(args.out))
            print(f"Exported {len(written)} prompts (no answer keys) to {Path(args.out).expanduser().resolve()}/")
        elif args.cmd == "import":
            out = runs.import_responses(Path(args.src), args.name, cases_dir, runs_dir)
            print(f"Imported {len(runs.load_run(args.name, runs_dir))} responses to {out}/\n")
            _score_and_save(args.name, args, None)
    except (ValueError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
