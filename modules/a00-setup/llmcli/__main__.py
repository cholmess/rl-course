"""Command line: stream a reply, then print what it cost and how long it took.

    python -m llmcli "Explain TCP slow start in two sentences" --model claude-haiku-5-5 --n 3

Every call is appended to runs.jsonl (one JSON object per line) so you can analyze it later.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import anthropic

from .client import RefusalError, call_claude
from .metrics import summarize
from .pricing import PRICES

LOG = Path(__file__).resolve().parent.parent / "runs.jsonl"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prompt")
    ap.add_argument("--model", default="claude-haiku-5-5", choices=sorted(PRICES))
    ap.add_argument("--n", type=int, default=1, help="how many times to repeat the call")
    ap.add_argument("--max-tokens", type=int, default=4096)
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"], default=None)
    ap.add_argument("--quiet", action="store_true", help="don't print the reply text")
    args = ap.parse_args(argv)

    client = anthropic.Anthropic()  # credentials from `ant auth login` or ANTHROPIC_API_KEY
    records = []
    for i in range(args.n):
        if not args.quiet:
            print(f"\n--- call {i + 1}/{args.n} ---")
        try:
            _, rec = call_claude(
                client, args.model, args.prompt, args.max_tokens, args.effort,
                on_text=(lambda _t: None) if args.quiet else (lambda t: print(t, end="", flush=True)),
            )
        except RefusalError as e:
            print(f"\nrefused: {e}", file=sys.stderr)
            continue
        except anthropic.RateLimitError:
            print("\nrate limited even after the SDK's retries; slow down or try later", file=sys.stderr)
            return 2
        except anthropic.APIStatusError as e:
            print(f"\nAPI error {e.status_code}: {e.type}", file=sys.stderr)
            return 1
        records.append(rec)
        with LOG.open("a") as f:
            f.write(json.dumps({**rec.to_dict(), "prompt": args.prompt, "effort": args.effort}) + "\n")

    if not records:
        return 1
    s = summarize(records)
    print("\n")
    print(f"model {args.model}  calls {int(s['n'])}")
    print(f"TTFT     p50 {s['ttft_p50']:.2f}s  p95 {s['ttft_p95']:.2f}s")
    print(f"total    p50 {s['total_p50']:.2f}s  p95 {s['total_p95']:.2f}s")
    print(f"speed    {s['output_tokens_per_s']:.0f} output tokens/s (median)")
    print(f"cost     ${s['cost_mean']:.5f} per call, ${s['cost_total']:.5f} total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
