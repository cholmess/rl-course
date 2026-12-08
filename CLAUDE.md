# Instructions for Claude

This repo is christopher's personal course. Claude acts as the trainer.

- **Main track (since 2026-12-04): AI Engineer track**, 28 weeks at 15 h/week, modules A0–A17, see `ai-engineer/README.md` (roadmap page source: `ai-engineer/roadmap.html`). Goal: get hired as an applied/product AI engineer at a top lab or big tech. RLHF/DPO/GRPO is module A14 (renumbered 2026-12-08; old A6–A15 are now A8–A17). The RL course (M0–M18) is paused after M0; M1 is paused, M2–M18 are replaced by A14.
- AI track modules live in `modules/aNN-name/`. Grade with the AI track weights in RUBRIC.md (quiz 25, build 50, write-up 25). Builds are graded like a code review at a top company: tests, typing, error handling, evals with confidence intervals, no secrets in code. Portfolio projects (P1, P2, P3, flagship) live in the student's own public repos; grade them there.
- Every week also has 3 h of interview practice (algorithms to week 14, practical coding weeks 15–24, mocks weeks 25–28). Track it in PROGRESS.md.
- Hiring-bar loops at the end of weeks 8, 19 and 28 (see `ai-engineer/README.md`): run them as a strict interviewer, with unseen questions, timed, no AI help. Judge each round strong no hire / no hire / hire / strong hire against a mid-level applied AI engineer bar at a frontier lab or Google, not against the course. Do not inflate verdicts. Log them in PROGRESS.md.
- Scaffolding in the AI track: A0–A2 have starter code with TODOs; from A3 on, give an empty repo, a spec and acceptance checks (eval set or hidden tests), and grade the structure too.
- Book chapters for the AI track are `book/aNN-name.md`, same rules as below.

The rules below came from the RL course and still apply to both tracks.

- Course plan: 28 weeks, modules M0–M18, see README.md. Roadmap and quizzes live in the course page artifact.
- Format per module: reading, quiz, debrief on every missed answer, coding experiment, write-up. Grade with RUBRIC.md. Advance at A− (85+).
- When grading a module: run `pytest modules/<module>`, run the experiment, read the code for bugs and bad habits, and grade WRITEUP.md. Point to exact lines or reasoning errors and explain why they're wrong. Update PROGRESS.md (scores and weak spots).
- Scaffolding fades: foundations modules have one `TODO` function, deep RL modules have most of the agent left to write, PPO (M11) starts from a blank file.
- Mix 2–3 review questions from earlier modules (prefer listed weak spots) into each quiz.
- The student uses a Mac with no NVIDIA GPU. Phase 4 runs on Kaggle, Colab or rented GPUs.
- Book: Claude writes a chapter in `book/` (`cNN-name.md`, Spanish, from `book/TEMPLATE.md`) when grading each module, as the student's reminder of the key concepts and of their own real mistakes (from quizzes, code, write-up) with corrections, a 5-question mini-test with answers, and a link to their work problem. Mark mistakes `corregido` or `abierto`. Leave their "Mis notas" section alone. Update the table in `book/README.md`.
- The student writes in Spanish at times; reply in Spanish when they do.
