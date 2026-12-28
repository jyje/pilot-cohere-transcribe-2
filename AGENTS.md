# AGENTS.md

Context for AI coding agents (Claude Code, Codex, Hermes, Copilot). This pilot follows the
`template-pilot-ai-python` conventions. Scope and progress live in [`PLAN.md`](PLAN.md); the intent
lives in [`GOAL.md`](GOAL.md). Read the `pilot-workflow` skill before you start.

## Purpose

Follow the [Cohere Transcribe 2 announcement](https://cohere.com/blog/transcribe-2) and its model
card: run `cohere-transcribe-2.0-nano` and `cohere-transcribe-2.0` locally on English and Korean speech,
and record what works. Phases are in [`ROADMAP.md`](ROADMAP.md).

## Structure

```
.claude/skills/            skills (real files); .agents is a symlink to .claude
  pilot-workflow/          how to work on this pilot, read it first
  python-lint/             ruff, ty, pytest before any Python change is done
  git-commit-helper/       commit message policy
  centered-readme/         README hero block style
docs/                      guides, English and Korean
model/                     Hugging Face model clones: contents gitignored, folder kept by .gitkeep
temp/                      gitignored private notes, never publish or commit
src/                       uv app, Python 3.13
  pilot_kit/               shared code: env, model path, samples, transcriber gateway, metrics
  case01_quickstart/       one clip at a time
  case02_batch_language/   batch, explicit language against auto detection
  case03_transcript_modes/ verbatim against clean
  case04_word_timestamps/  word timestamps
  case05_cohere_api/       hosted API, needs CO_API_KEY
  case06_long_audio/       audio over 35 s
  case07_compare_models/   both models, writes docs/results/
  case08_eval_manifest/    evaluate a JSON manifest of recordings
  case09_forced_align/     forced alignment of a known transcript
  notebooks/               executed verification notebooks
  tests/                   offline pytest suite
  doctor.py                environment and model diagnostics
```

## Commands (run in `src/`)

```bash
uv sync
uv run python doctor.py
uv run pytest
uv run ruff check --fix . && uv run ruff format . && uv run ty check .
uv run python -m case01_quickstart.main
uv run python -m case01_quickstart.main --model 2b --audio path/to/file.wav --language ko
uv run python -m case07_compare_models.main --write
```

## Conventions

- Source code, comments, `AGENTS.md`, `GOAL.md` and `PLAN.md` are English. The README and each
  `docs/` page have a Korean twin: English (default) first, then Korean (`-ko`).
- Reach the model only through the `Transcriber` protocol in `pilot_kit/transcriber.py`, so tests
  can use fakes. Load from `model/` with `local_files_only=True`.
- Support both models in every change.
- After running notebooks, drop stderr outputs and check that no local path is left in them.
- Never commit weights, `.env`, or personal recordings.
- Case 05 uploads audio to Cohere. Run it only when the user asks and provides a key.
- State what was not verified. Do not present the sample clips as a benchmark.
- Commits follow `.claude/skills/git-commit-helper/SKILL.md`. Never commit or push without explicit
  approval, and never put session IDs, session URLs, or co-author trailers in a commit.
