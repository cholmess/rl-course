# A0: Setup and diagnostic

**Week 1 · about 9 hours of module work** (plus 3 h interview gym, 2 h shipping, 1 h review)

Everything in this track ends with a number you measured. This week you build the tool you'll use to measure: a small client that streams a reply from Claude and records **tokens, time to first token, total time and cost** for every call. Then you use it to answer a question every AI engineer gets asked: *which model should we use, and what will it cost?*

## 1. Read (about 2.5 hours)

The **A0 reading** is on the course page ("Readings"). It covers what an API call is, tokens, the cost formula, thinking and effort, streaming and latency, percentiles, variance, errors, secrets and testing against fakes. Do the "Check yourself" boxes on paper.

## 2. Diagnostic (about 1 hour)

Take the **A0 diagnostic** on the course page: Python, git, HTTP, SQL, algorithms, LLM basics and statistics, plus review questions from your RL weak spots. It is not graded for advancement. It decides which refreshers you get first and where your interview gym starts. Answer "Don't know" rather than guess.

## 3. Set up (about 30 minutes)

You already have `uv` and the course venv from M0. Install the new dependency and sign in to the Claude API:

```bash
cd ~/rl-course && git pull
source .venv/bin/activate
uv pip install -r requirements.txt
ant auth login          # browser sign-in to a Claude Console account; or set ANTHROPIC_API_KEY
```

`ant auth login` stores a profile the SDK finds on its own, so there is no key to paste anywhere. If you use an API key instead, put it in your shell profile or a `.env` file that is **never committed** (`.env` is in `.gitignore`). The Console account is separate from claude.ai and has its own billing: add a few dollars of credit and set a low monthly spend limit.

## 4. Build (about 4 hours)

```
modules/a00-setup/
  llmcli/pricing.py   prices per model + cost_usd()          ← TODO
  llmcli/metrics.py   CallRecord, percentile(), summarize()  ← TODO
  llmcli/client.py    timed_stream() + call_claude()         ← TODO in timed_stream
  llmcli/__main__.py  the command line (provided)
  run_experiment.py   the experiment (provided)
  tests/              25 tests, all with fakes: no network, no cost
```

| Function | What you write |
|---|---|
| `cost_usd` | Price lookup and the cost formula. Unknown model → a clear error, never a silent $0. |
| `percentile` | Linear-interpolation percentile, no numpy. You'll explain it in the write-up. |
| `summarize` | p50/p95 of TTFT and total time, median output speed, mean and total cost. |
| `timed_stream` | Open the stream, time the first chunk, collect the text, read the final usage, price it, handle a refusal. |

Steps:

1. **Predict first.** Fill in the predictions table in `WRITEUP.md` and **commit it before you run anything** (`git commit -m "A0 predictions"`). The commit time is the proof. In M0 the predictions were written after the run; that won't score this time.
2. Implement the TODOs. Run `pytest modules/a00-setup` until all 25 pass. None of them call the API.
3. Try the CLI:
   ```bash
   cd modules/a00-setup
   python -m llmcli "Explain TCP slow start in two sentences" --n 3
   python -m llmcli "Explain TCP slow start in two sentences" --model claude-opus-5-5 --n 3
   ```
4. Run the experiment (about 5–10 minutes, well under $1):
   ```bash
   python modules/a00-setup/run_experiment.py            # --reps 1 while debugging
   ```
   It calls 6 prompts × 3 models × 3 repetitions and saves `results.csv`.
5. **Stretch** (optional, counts as extra credit in the write-up): `--models claude-opus-5-5 --efforts low medium high`. Does effort change cost more than it changes latency?

## 5. Write up (about 1 hour)

Finish `WRITEUP.md`. Use the numbers in `results.csv`, not impressions.

## 6. Submit

Commit `llmcli/`, `results.csv` and `WRITEUP.md`, push, and say in the project thread that A0 is ready. Grading: quiz 25 % (the diagnostic counts here only for completion), build 50 %, write-up 25 %. See [RUBRIC.md](../../RUBRIC.md#ai-engineer-track).

What I'll look at in your code, the way a reviewer at a top company would: types, error messages that say what went wrong, no secrets in code, no `except Exception: pass`, tests still green, and whether a stranger could run it from this README.

## Interview gym this week (3 h)

Start NeetCode 150 at **Arrays & Hashing**. Do 6–8 easy problems, timed. Log each one in `PROGRESS.md` (problem, pattern, minutes, solved unaided yes/no). Week-4 target: easy problems in under 15 minutes, with the time and space complexity said out loud.
