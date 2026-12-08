# AI Engineer track

A 28-week plan to become an applied AI engineer who could get hired at a frontier lab or big tech company (Anthropic, Google, OpenAI and similar) on the **applied and product side**: building, evaluating and shipping systems on top of foundation models. RLHF, DPO and GRPO are part of it, as one hands-on phase, instead of a separate RL course.

The roadmap page lives in [`roadmap.html`](roadmap.html) (also published as a private course page). This file is the same plan in text.

| | |
|---|---|
| Length | 28 weeks (about 6.5 months) |
| Time | 15 h per week |
| Modules | 18 graded modules, A0–A17 |
| Portfolio | 3 public projects + 1 deployed flagship |
| Bar to advance | A− (85+) per module, same [rubric](../RUBRIC.md#ai-engineer-track) idea as the RL course |
| Hiring bar | 3 mock interview loops (weeks 8, 19, 28) judged hire / no hire |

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
| Interview gym | 3 | Coding practice every week, system design from week 17 |
| Ship in public | 2 | README, demo, short post or thread about what you built and measured |
| Review | 1 | Your book chapter and weak spots |

## Modules

### Phase 1 · Engineering base (weeks 1–4)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A0 | Setup and diagnostic | 1 | Diagnostic on Python, git, HTTP, SQL, algorithms and LLM basics. First API project: a CLI that calls Claude with streaming and logs tokens, latency and cost per call. |
| A1 | Production Python | 2–3 | Typed FastAPI service around an LLM call: Pydantic models, async, retries with backoff, timeouts, pytest with mocked LLM calls, Docker, GitHub Actions CI. |
| A2 | LLMs for engineers | 4 | Tokens, context windows, effort, structured outputs, tool-use protocol, prompt caching, batching, model choice. Experiment: one task on three model sizes, plot the quality / cost / latency trade-off, and measure how much outputs vary across repeated calls and effort levels (current models reject `temperature`). |

### Phase 2 · Build LLM systems and agents (weeks 5–14)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A3 | Prompting and evals from day one | 5–6 | Label 100 examples for an extraction or classification task. Iterate prompts against that eval, report accuracy with confidence intervals (your Bernoulli-variance weak spot, now useful), and calibrate an LLM judge against your own labels (agreement, Cohen's κ). |
| A4 | RAG and retrieval | 7–8 | **Project P1**: question answering over a real public corpus you care about. pgvector, BM25 + dense hybrid, reranking, citations. Retrieval evals (recall@k, MRR) and answer evals (faithfulness). Ablate chunk size, hybrid vs dense, reranker on/off. |
| A5 | Tool use, agents and a raw MCP server | 9–10 | Write the tool-calling loop from scratch first, then compare with an SDK. Workflows vs agents. **Project P2**: an agent that does a real multi-step task through an MCP server **you write on the bare protocol**: JSON-RPC 2.0 over stdio and HTTP, no MCP SDK, in front of Postgres, with scoped auth (read-only vs write tokens, per-table permissions) and tests for every refusal. Break-it experiment: rewrite the tool descriptions badly and measure the drop. |
| A6 | Durable agents and human approval | 11 | Turn P2's loop into an explicit state machine (LangGraph or Temporal, or your own on Postgres; no `while True`) that checkpoints every step and resumes from the exact node after a killed process or a 3-day pause. Add an approval gate: risky actions pause, a request goes to Slack or email, and the run resumes days later with a full audit trail (who approved what, when, with which inputs). Test: kill it mid-run 20 times and show it never repeats or skips a side effect. |
| A7 | Memory and multi-agent | 12 | Three-tier memory for P2: a working scratchpad, compressed episodic summaries and semantic vector recall, with TTL eviction. Measure what memory buys: task success and cost per task at different context budgets (more context is not free). Then split one P2 workflow into researcher, coder and reviewer agents that hand off strictly typed Pydantic objects, never raw text, with validation failures counted. Is it better than one agent? Measure, don't assume. |
| A8 | Agent evals and a trajectory CI gate | 13–14 | 50-task eval set for P2: task success, tool-call accuracy, turns and cost per task. Read transcripts, build a failure taxonomy, fix the top two failure modes, and show before/after with confidence intervals. Then a GitHub Action that replays ~100 golden trajectories on every PR and blocks the merge when tool-call sequences deviate or success drops beyond its noise band. |

### Phase 3 · Production (weeks 15–19)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A9 | Deploy, observe, optimize: the routing gateway | 15–16 | Deploy P1 to the cloud (Cloud Run or AWS) with Postgres and secrets done right. Put a gateway in front of every model call: route easy requests to a small model and hard ones to a frontier model (decided by a classifier you evaluate), semantic caching, circuit breakers and fallbacks, rate limits, and OpenTelemetry spans on every hop. Load test, then show p95 latency and $/1k requests before and after, with quality held on your eval. |
| A10 | Safety, security and sandboxing | 17 | Red-team P2 with 30+ attacks: direct and indirect prompt injection, data exfiltration through tools, unsafe actions. Measure attack success rate, add defenses (scoped tools from A5, approval gate from A6, guardrails), measure again, and what the defenses cost in false positives. Build a sandbox for agent-written code (gVisor or E2B): no network egress, hard CPU, memory and time limits, AST validation before it runs. Try to escape it yourself. |
| A11 | Flagship sprint | 18–19 | One product you would show a hiring manager, ideally solving a real problem from your job. Deployed URL, evals in CI, observability dashboard, a README readable in 5 minutes, a 2-minute demo video, a one-page design doc. Graded like a code review at a top company. |

### Phase 4 · Models and post-training (weeks 20–24) — RLHF and DPO live here

| ID | Module | Weeks | Build |
|---|---|---|---|
| A12 | PyTorch and transformers for engineers | 20 | Training loop done right (your M0 weak spot: `zero_grad`, `backward`, `step`), attention, a tiny GPT trained on your Mac (MPS). Debug habits: overfit one batch first, watch the loss curves. |
| A13 | Fine-tuning: SFT and LoRA | 21 | When to fine-tune vs prompt vs RAG. LoRA SFT of a small open model (≈0.5–1.5B) on Colab or Kaggle for the A3 task. Compare with prompting a frontier model on your eval: quality, latency, cost. |
| A14 | Preference tuning: reward models, RLHF, DPO, GRPO | 22–23 | RL for engineers in one go: policy gradient with a baseline (you met baselines in M1), Bradley–Terry reward models, RLHF with PPO and the KL penalty, reward hacking, the DPO derivation, GRPO and RL from verifiable rewards. **Project P3**: DPO on your A13 model with preference pairs judged by your A3 judge. Win rate vs SFT, β ablation, check for length bias. Stretch: GRPO with a verifiable reward (math answers or valid JSON) using TRL. Publish the model and a model card on Hugging Face. |
| A15 | Inference and serving | 24 | Serve your P3 model with vLLM on a rented GPU for a few hours. Tokens/s and p95 latency vs batch size and quantization. Cost per 1M tokens self-hosted vs API, and when each wins. Plug it into your A9 gateway as one more route. |

### Phase 5 · Get hired (weeks 25–28)

| ID | Module | Weeks | Build |
|---|---|---|---|
| A16 | AI system design | 25–26 | Classic system design basics (caching, queues, databases, sharding, capacity estimates) plus AI cases: a customer-support agent, enterprise RAG over 10M documents, an eval platform, an LLM gateway, a durable agent platform with approvals. Six written designs graded, two mock interviews with Claude. |
| A17 | Portfolio and interview loop | 27–28 | Polish the flagship, write a teardown of each project with diagrams and real numbers, resume, behavioral stories (STAR), "why this company" answers. Timed mock coding interviews, and a mock applied-AI case: a customer scenario where you design the pilot and the eval suite. Application plan with target roles. |

### What changed on 2026-12-08

Eight "AI agent engineer" projects were folded in where they fit instead of being built separately:

| Project | Where it lives now |
|---|---|
| Durable state-machine agent | A6 (new) |
| Raw MCP server with scoped auth | A5 (MCP server now without SDK, over Postgres) |
| 3-tier memory engine | A7 (new) |
| Typed multi-agent | A7 (new) |
| Human-in-the-loop approval gate | A6 (new) |
| Sandboxed code executor | A10 (was A8) |
| Trajectory eval CI gate | A8 (was A6) |
| Cost-aware routing gateway | A9 (was A7) |

That added about 4 weeks of work. Two weeks were absorbed by making A6 and A7 one week each and by giving the gateway and sandbox to existing modules; the plan grows from **26 to 28 weeks**. Modules after A5 were renumbered (old A6 → A8, A7 → A9, A8 → A10, A9 → A11, A10 → A12, A11 → A13, A12 → A14, A13 → A15, A14 → A16, A15 → A17).

## Interview gym (3 h every week)

- **Weeks 1–14**: data structures and algorithms by pattern (arrays and hashing, two pointers, sliding window, stacks, binary search, trees, graphs, heaps, dynamic programming). NeetCode 150 is the list. Google still tests this.
- **Weeks 15–24**: half algorithms, half practical coding: implement an LRU cache, a rate limiter, a log parser, a small key-value store with tests, in 45–60 minutes.
- **Weeks 25–28**: timed mocks only.

Log every problem in PROGRESS.md: pattern, time, and whether you solved it without help. Counting problems is not the goal; these targets are:

| By week | Target |
|---|---|
| 4 | Easy problems in under 15 min, with the time and space complexity said out loud |
| 8 | ~50 problems; mediums in under 35 min, solved unaided at least 70% of the time |
| 14 | ~100 problems; mediums in under 25 min, 80% unaided; first hards attempted |
| 24 | ~130 problems, plus 10 practical coding tasks finished with tests in under 60 min |
| 28 | Two mediums in one 45-min interview while explaining your thinking |

## Hiring-bar loops

Module grades say whether you mastered a module. These three loops say whether you would get hired. Claude runs them as a real interviewer would: unseen questions, a timer, no AI help, no notes. Each round gets the verdict an interviewer writes, **strong no hire / no hire / hire / strong hire**, against the bar for a mid-level applied AI engineer at a frontier lab or Google, with written feedback on what moved the verdict.

| Loop | When | Rounds | What it decides |
|---|---|---|---|
| 1 · Baseline | End of week 8 | Algorithms (45 min) · practical LLM coding from a blank file (60 min) · deep-dive on P1 (30 min) | Nothing is at stake. It shows the distance to the bar and sets the gym focus for weeks 9–19. |
| 2 · Mid | End of week 19 | Algorithms · practical LLM coding · AI system design (45 min) · flagship deep-dive · behavioral (30 min) | Any round below "hire" gets a targeted plan in the gym and review hours of weeks 20–24. |
| 3 · Full loop | Week 28 | Two algorithms rounds · practical LLM coding · AI system design · applied-AI customer case (design a pilot and its eval suite) · flagship deep-dive · behavioral | "Hire" on every round: apply to top labs now. Otherwise: four more weeks aimed at the rounds that missed, while you apply to other companies for real interview practice. |

The loops use the gym and review hours of their week, so the week stays at 15 h.

## Starter code fades fast

Real jobs don't come with TODOs, so the scaffolding goes early:

- **A0–A2**: starter code with `TODO`s and tests, like the RL course.
- **A3 onward**: an empty repo, a spec and acceptance checks (an eval set, or hidden tests Claude runs when grading). You choose the structure, and the structure is graded.
- **A12**: the tiny GPT starts from a blank file.

## Portfolio at the end

| Project | Built in | Shows |
|---|---|---|
| P1 · RAG with evals, deployed behind your gateway | A4, A9 | Retrieval, evals, production, cost and latency work |
| P2 · Durable agent: raw MCP server, approvals, memory, multi-agent, trajectory CI gate, sandbox and red-team report | A5–A8, A10 | Agents that survive failures, protocol-level tooling, evals, safety |
| P3 · Small model post-trained with SFT + DPO (+ GRPO), on Hugging Face | A13–A15 | Fine-tuning, RLHF/DPO, serving |
| Flagship · one deployed product | A11, A17 | Product judgment, end to end |

Each project is its **own public repo** (easier for recruiters to read than a folder in a course repo). Module work, quizzes and write-ups stay in this repo under `modules/aNN-name/`.

## Main resources

- Chip Huyen, *AI Engineering* (O'Reilly, 2025): the main textbook for phases 2–3.
- Anthropic and Google model docs: prompting, tool use, prompt caching, evals; Anthropic's "Building effective agents" essay.
- Hamel Husain and Shreya Shankar's writing on evals and error analysis.
- Andrej Karpathy, *Neural Networks: Zero to Hero* (A12).
- Papers for A14: InstructGPT (Ouyang et al. 2022), DPO (Rafailov et al. 2023), DeepSeekMath / GRPO (Shao et al. 2024). Hugging Face TRL docs for the code.
- vLLM / PagedAttention (Kwon et al. 2023) for A15.
- Martin Kleppmann, *Designing Data-Intensive Applications*, and Alex Xu, *System Design Interview*, for A16.
- For phase 2 agents: the MCP specification (JSON-RPC message format, lifecycle, authorization), LangGraph persistence or Temporal docs, gVisor and E2B docs.

Each module gets its own reading guide on the course page with verified links when it opens.

## Hardware and money

- Phases 1–3 run on your Mac. They are API-based, so budget for API credits; evals are the biggest cost, and A2 teaches you to measure it.
- Phase 4: SFT and DPO of a ≤1.5B model with LoRA fit on free Colab or Kaggle GPUs. A15 needs a few hours on a rented GPU.

## What happens to the RL course

- **M0** (A−) counts: setup, rubric and your diagnostic results carry over. Your open weak spots (E[X²] vs (E[X])², NumPy axes, the PyTorch loop) come back as review questions in A3 and A12.
- **M1 bandits** is paused, not deleted. The baseline idea from the gradient bandit returns in A14, and contextual bandits can come back later as an elective if your work problem needs them.
- **M2–M18** are replaced by A14, which covers the part of RL that matters for applied LLM work.
