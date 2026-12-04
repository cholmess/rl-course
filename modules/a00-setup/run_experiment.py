"""A0 experiment: what does a call cost, and how long does it take, on three model sizes?

Runs 6 prompts x 3 models x --reps repetitions (default 3, so 54 calls),
writes every call to results.csv and prints a summary per model and per prompt type.
Expected spend with the defaults: well under $1. Use --reps 1 while debugging.

    python modules/a00-setup/run_experiment.py
    python modules/a00-setup/run_experiment.py --models claude-opus-5-5 --efforts low medium high
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import anthropic

sys.path.insert(0, str(Path(__file__).resolve().parent))
from llmcli.client import RefusalError, call_claude  # noqa: E402
from llmcli.metrics import summarize  # noqa: E402

HERE = Path(__file__).resolve().parent

# Two short answers, two medium, two long. The kind of output you ask for drives most of the cost.
PROMPTS: dict[str, tuple[str, str]] = {
    "short-fact": ("short", "What is the capital of Australia? Answer in one word."),
    "short-classify": ("short", "Is this review positive or negative? 'The battery died after two days.' Answer with one word."),
    "medium-explain": ("medium", "Explain what a p95 latency is to a product manager, in one paragraph."),
    "medium-code": ("medium", "Write a Python function that returns the n-th Fibonacci number iteratively, with a docstring."),
    "long-essay": ("long", "Write a 600-word explainer on how HTTP retries with exponential backoff and jitter work."),
    "long-plan": ("long", "Write a detailed two-week study plan for learning SQL, day by day."),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"])
    ap.add_argument("--efforts", nargs="+", default=[None], help="e.g. low medium high (default: the model's default)")
    ap.add_argument("--reps", type=int, default=3)
    args = ap.parse_args()

    client = anthropic.Anthropic()
    rows, by_model = [], {}
    for model in args.models:
        for effort in args.efforts:
            key = model if effort is None else f"{model} @ {effort}"
            for name, (kind, prompt) in PROMPTS.items():
                for rep in range(args.reps):
                    try:
                        _, rec = call_claude(client, model, prompt, max_tokens=8000, effort=effort)
                    except RefusalError:
                        print(f"refused: {key} {name}", file=sys.stderr)
                        continue
                    by_model.setdefault(key, []).append(rec)
                    rows.append({"config": key, "prompt": name, "kind": kind, "rep": rep, **rec.to_dict()})
                    print(f"{key:28s} {name:15s} rep {rep}  {rec.output_tokens:5d} out tok  {rec.total_s:6.2f}s  ${rec.cost_usd:.5f}")

    out = HERE / "results.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    print(f"\nSaved {len(rows)} calls to {out}\n")
    print(f"{'config':28s} {'n':>3s} {'TTFT p50':>9s} {'TTFT p95':>9s} {'total p50':>10s} {'total p95':>10s} {'tok/s':>6s} {'$/call':>9s}")
    for key, recs in by_model.items():
        s = summarize(recs)
        print(f"{key:28s} {int(s['n']):3d} {s['ttft_p50']:9.2f} {s['ttft_p95']:9.2f} {s['total_p50']:10.2f} {s['total_p95']:10.2f} {s['output_tokens_per_s']:6.0f} {s['cost_mean']:9.5f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
