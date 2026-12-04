# AI Engineer track

A 26-week plan to become an applied AI engineer who could get hired at a frontier lab or big tech company (Anthropic, Google, OpenAI and similar) on the **applied and product side**: building, evaluating and shipping systems on top of foundation models. RLHF, DPO and GRPO are part of it, as one hands-on phase, instead of a separate RL course.

The roadmap page lives in [`roadmap.html`](roadmap.html) (also published as a private course page). This file is the same plan in text.

| | |
|---|---|
| Length | 26 weeks (about 6 months) |
| Time | 15 h per week |
| Modules | 16 graded modules, A0–A15 |
| Portfolio | 3 public projects + 1 deployed flagship |
| Bar to advance | A− (85+) per module, same [rubric](../RUBRIC.md#ai-engineer-track) idea as the RL course |
| Hiring bar | 3 mock interview loops (weeks 8, 17, 26) judged hire / no hire |

## Why this shape

This plan is built from what current job postings ask for, checked in December 2026:

- **Anthropic, Applied AI Engineer**: "production experience with LLMs, including advanced prompt engineering, agent development and frameworks, evaluation frameworks, transcript analysis, MCP, and deployment at scale", plus strong Python or TypeScript and the ability to build "customized pilots, prototypes, and evaluation suites" for customers. ([posting](https://job-boards.greenhouse.io/anthropic/jobs/5057647008))
- **Google, Senior Software Engineer, AI/ML GenAI (Workspace)**: Python or C++, testing and launching software, software design, ML infrastructure (deployment, evaluation, optimization, debugging), GenAI techniques, and data structures and algorithms. Interviews are in person. ([posting](https://www.google.com/about/careers/applications/jobs/results/103043843149963974-senior-software-engineer-aiml-genai-google-workspace))
- **Market-wide**: an analysis of 1,000+ "AI Engineer" postings found about 70% are LLM-system roles (RAG, agents, evaluation, production deployment), 96% are production-focused, and the most frequent GenAI skills are RAG, prompt engineering, LLM integration, agents and then fine-tuning. Infra baseline: AWS/GCP, Docker, CI/CD. Frameworks matter less than architecture. ([analysis](https://alexeyondata.substack.com/p/what-1000-job-descriptions-reveal))

So the weight goes: **build and evaluate LLM systems > ship them to production > interview skills (coding, system design) > train and post-train models**. The post-training phase is what makes you stand out from the average applicant, and it is where the RLHF/DPO work goes.

## Your week (15 h)

| Block | Hours | What |
|---|---|---|
| Module | 9 | Read (≈2 h), quiz (≈1 h), build (≈5 h), write-up (≈1 h) |
| Interview gym | 3 | Coding practice every week, system design from week 15 |
| Ship in public | 2 | README, demo, short post or thread about what you built and measured |
| Review | 1 | Your book chapter and weak spots |

## Modules

### Phase 1 · Engineering base (weeks 1–4)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A0 | Setup and diagnostic | 1 | Diagnostic on Python, git, HTTP, SQL, algorithms and LLM basics. First API project: a CLI that calls Claude with streaming and logs tokens, latency and cost per call. |
| A1 | Production Python | 2–3 | Typed FastAPI service around an LLM call: Pydantic models, async, retries with backoff, timeouts, pytest with mocked LLM calls, Docker, GitHub Actions CI. |
| A2 | LLMs for engineers | 4 | Tokens, context windows, sampling, structured outputs, tool-use protocol, prompt caching, batching, model choice. Experiment: one task on three model sizes, plot the quality / cost / latency trade-off, and measure how much outputs vary across repeated calls and effort levels (current models reject `temperature`). |

### Phase 2 · Build LLM systems (weeks 5–12)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A3 | Prompting and evals from day one | 5–6 | Label 100 examples for an extraction or classification task. Iterate prompts against that eval, report accuracy with confidence intervals (your Bernoulli-variance weak spot, now useful), and calibrate an LLM judge against your own labels (agreement, Cohen's κ). |
| A4 | RAG and retrieval | 7–8 | **Project P1**: question answering over a real public corpus you care about. pgvector, BM25 + dense hybrid, reranking, citations. Retrieval evals (recall@k, MRR) and answer evals (faithfulness). Ablate chunk size, hybrid vs dense, reranker on/off. |
| A5 | Tool use, agents and MCP | 9–10 | Write the tool-calling loop from scratch first, then compare with an SDK. Workflows vs agents. **Project P2**: an agent that does a real multi-step task through an MCP server you write. Break-it experiment: rewrite the tool descriptions badly and measure the drop. |
| A6 | Agent evals and transcript analysis | 11–12 | 50-task eval set for P2: task success, tool-call accuracy, turns and cost per task. Read transcripts, build a failure taxonomy, fix the top two failure modes, and show before/after with confidence intervals. Eval suite runs in CI. |

### Phase 3 · Production (weeks 13–17)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A7 | Deploy, observe, optimize | 13–14 | Deploy P1 to the cloud (Cloud Run or AWS) with Postgres and secrets done right. Tracing (OpenTelemetry or Langfuse), a cost and latency dashboard, rate limits and fallbacks. Load test, then cut p95 latency and $/1k requests with streaming, prompt caching and routing to a smaller model. |
| A8 | Safety, security and reliability | 15 | Red-team P2 with 30+ attacks: direct and indirect prompt injection, data exfiltration through tools, unsafe actions. Measure attack success rate, add defenses (tool permissions, human-in-the-loop, guardrails), measure again, and measure what the defenses cost in false positives. |
| A9 | Flagship sprint | 16–17 | One product you would show a hiring manager, ideally solving a real problem from your job. Deployed URL, evals in CI, observability dashboard, a README readable in 5 minutes, a 2-minute demo video, a one-page design doc. Graded like a code review at a top company. |

### Phase 4 · Models and post-training (weeks 18–22) — RLHF and DPO live here

| ID | Module | Weeks | Build |
|---|---|---|---|
| A10 | PyTorch and transformers for engineers | 18 | Training loop done right (your M0 weak spot: `zero_grad`, `backward`, `step`), attention, a tiny GPT trained on your Mac (MPS). Debug habits: overfit one batch first, watch the loss curves. |
| A11 | Fine-tuning: SFT and LoRA | 19 | When to fine-tune vs prompt vs RAG. LoRA SFT of a small open model (≈0.5–1.5B) on Colab or Kaggle for the A3 task. Compare with prompting a frontier model on your eval: quality, latency, cost. |
| A12 | Preference tuning: reward models, RLHF, DPO, GRPO | 20–21 | RL for engineers in one go: policy gradient with a baseline (you met baselines in M1), Bradley–Terry reward models, RLHF with PPO and the KL penalty, reward hacking, the DPO derivation, GRPO and RL from verifiable rewards. **Project P3**: DPO on your A11 model with preference pairs judged by your A3 judge. Win rate vs SFT, β ablation, check for length bias. Stretch: GRPO with a verifiable reward (math answers or valid JSON) using TRL. Publish the model and a model card on Hugging Face. |
| A13 | Inference and serving | 22 | Serve your P3 model with vLLM on a rented GPU for a few hours. Tokens/s and p95 latency vs batch size and quantization. Cost per 1M tokens self-hosted vs API, and when each wins. |

### Phase 5 · Get hired (weeks 23–26)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A14 | AI system design | 23–24 | Classic system design basics (caching, queues, databases, sharding, capacity estimates) plus AI cases: a customer-support agent, enterprise RAG over 10M documents, an eval platform, an LLM gateway. Six written designs graded, two mock interviews with Claude. |
| A15 | Portfolio and interview loop | 25–26 | Polish the flagship, two posts with real numbers, resume, behavioral stories (STAR), "why this company" answers. Timed mock coding interviews, and a mock applied-AI case: a customer scenario where you design the pilot and the eval suite. Application plan with target roles. |

## Interview gym (3 h every week)

- **Weeks 1–14**: data structures and algorithms by pattern (arrays and hashing, two pointers, sliding window, stacks, binary search, trees, graphs, heaps, dynamic programming). NeetCode 150 is the list. Google still tests this.
- **Weeks 15–22**: half algorithms, half practical coding: implement an LRU cache, a rate limiter, a log parser, a small key-value store with tests, in 45–60 minutes.
- **Weeks 23–26**: timed mocks only.

Log every problem in PROGRESS.md: pattern, time, and whether you solved it without help. Counting problems is not the goal; these targets are:

| By week | Target |
|---|---|
| 4 | Easy problems in under 15 min, with the time and space complexity said out loud |
| 8 | ~50 problems; mediums in under 35 min, solved unaided at least 70% of the time |
| 14 | ~100 problems; mediums in under 25 min, 80% unaided; first hards attempted |
| 22 | ~130 problems, plus 10 practical coding tasks finished with tests in under 60 min |
| 26 | Two mediums in one 45-min interview while explaining your thinking |

## Hiring-bar loops

Module grades say whether you mastered a module. These three loops say whether you would get hired. Claude runs them as a real interviewer would: unseen questions, a timer, no AI help, no notes. Each round gets the verdict an interviewer writes, **strong no hire / no hire / hire / strong hire**, against the bar for a mid-level applied AI engineer at a frontier lab or Google, with written feedback on what moved the verdict.

| Loop | When | Rounds | What it decides |
|---|---|---|---|
| 1 · Baseline | End of week 8 | Algorithms (45 min) · practical LLM coding from a blank file (60 min) · deep-dive on P1 (30 min) | Nothing is at stake. It shows the distance to the bar and sets the gym focus for weeks 9–17. |
| 2 · Mid | End of week 17 | Algorithms · practical LLM coding · AI system design (45 min) · flagship deep-dive · behavioral (30 min) | Any round below "hire" gets a targeted plan in the gym and review hours of weeks 18–22. |
| 3 · Full loop | Week 26 | Two algorithms rounds · practical LLM coding · AI system design · applied-AI customer case (design a pilot and its eval suite) · flagship deep-dive · behavioral | "Hire" on every round: apply to top labs now. Otherwise: four more weeks aimed at the rounds that missed, while you apply to other companies for real interview practice. |

The loops use the gym and review hours of their week, so the week stays at 15 h.

## Starter code fades fast

Real jobs don't come with TODOs, so the scaffolding goes early:

- **A0–A2**: starter code with `TODO`s and tests, like the RL course.
- **A3 onward**: an empty repo, a spec and acceptance checks (an eval set, or hidden tests Claude runs when grading). You choose the structure, and the structure is graded.
- **A10**: the tiny GPT starts from a blank file.

## Portfolio at the end

| Project | Built in | Shows |
|---|---|---|
| P1 · RAG with evals, deployed | A4, A7 | Retrieval, evals, production, cost and latency work |
| P2 · Agent + your own MCP server, eval suite and red-team report | A5, A6, A8 | Agents, transcript analysis, safety |
| P3 · Small model post-trained with SFT + DPO (+ GRPO), on Hugging Face | A11–A13 | Fine-tuning, RLHF/DPO, serving |
| Flagship · one deployed product | A9, A15 | Product judgment, end to end |

Each project is its **own public repo** (easier for recruiters to read than a folder in a course repo). Module work, quizzes and write-ups stay in this repo under `modules/aNN-name/`.

## Main resources

- Chip Huyen, *AI Engineering* (O'Reilly, 2025): the main textbook for phases 2–3.
- Anthropic and Google model docs: prompting, tool use, prompt caching, evals; Anthropic's "Building effective agents" essay; the MCP specification.
- Hamel Husain and Shreya Shankar's writing on evals and error analysis.
- Andrej Karpathy, *Neural Networks: Zero to Hero* (A10).
- Papers for A12: InstructGPT (Ouyang et al. 2022), DPO (Rafailov et al. 2023), DeepSeekMath / GRPO (Shao et al. 2024). Hugging Face TRL docs for the code.
- vLLM / PagedAttention (Kwon et al. 2023) for A13.
- Martin Kleppmann, *Designing Data-Intensive Applications*, and Alex Xu, *System Design Interview*, for A14.

Each module gets its own reading guide on the course page with verified links when it opens.

## Hardware and money

- Phases 1–3 run on your Mac. They are API-based, so budget for API credits; evals are the biggest cost, and A2 teaches you to measure it.
- Phase 4: SFT and DPO of a ≤1.5B model with LoRA fit on free Colab or Kaggle GPUs. A13 needs a few hours on a rented GPU.

## What happens to the RL course

- **M0** (A−) counts: setup, rubric and your diagnostic results carry over. Your open weak spots (E[X²] vs (E[X])², NumPy axes, the PyTorch loop) come back as review questions in A3 and A10.
- **M1 bandits** is paused, not deleted. The baseline idea from the gradient bandit returns in A12, and contextual bandits can come back later as an elective if your work problem needs them.
- **M2–M18** are replaced by A12, which covers the part of RL that matters for applied LLM work.
