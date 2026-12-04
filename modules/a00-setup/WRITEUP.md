# A0 write-up

## 1. Predictions (commit this section before running anything)

Commit hash of this section: `________`

For the default experiment (6 prompts × 3 reps per model):

| | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| Median time to first token (s) | | | |
| Median total time for `long-essay` (s) | | | |
| Average cost per call ($) | | | |
| Output tokens / s | | | |

1. Which prompt type (short, medium, long) will dominate the cost, and why?
2. Opus 5.5 always thinks (adaptive thinking, default effort `medium`). How will that show up in its output tokens and TTFT compared with what the visible answer length suggests?
3. Roughly how much would 1 million calls of `medium-explain` cost on each model?

## 2. Results

Paste the summary table printed by `run_experiment.py`, and one per-prompt-type table you build from `results.csv` (mean output tokens and mean cost per call, by model and kind).

## 3. Questions

1. Compare each prediction with the result. Where were you furthest off, and what did you misunderstand?
2. Explain your `percentile` implementation on the example `[1, 2, 3, 4]` at p = 95, step by step. Why do we report p95 and not the maximum? Why not the mean?
3. With 3 repetitions per prompt, how much would you trust a p95? What would you change to make it trustworthy, and what would that cost?
4. Look at Opus 5.5's output tokens on `short-fact` versus the length of its visible answer. What explains the gap, and what does it mean for cost estimates?
5. You're asked to pick a model for a feature that classifies 2 million support tickets a month and needs an answer within 2 seconds. Using only your numbers, which model would you start with, what would it cost per month, and what would you need to measure before you'd commit? (Quality isn't measured yet; say how you'd measure it. That's A3.)
6. (Stretch) Effort `low` vs `medium` vs `high` on Opus 5.5: what changed most, cost or latency?
