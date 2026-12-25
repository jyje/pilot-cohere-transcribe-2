---
name: pilot-workflow
description: Plan, run, verify, and document the Cohere Transcribe 2 pilot using the Python pilot template conventions. Use when starting, continuing, verifying, documenting, or releasing work in this repo.
---

# Pilot workflow

Adapted from `jyje/template-pilot-ai-python`. Read `AGENTS.md`, `GOAL.md`, and `PLAN.md` first.

1. Plan in `PLAN.md`. One checklist item is one meaningful piece of work and one commit, with the
   commit title after it. Tick an item only after it ran.
2. Work in the Python 3.13 uv project in `src/`: shared code in `pilot_kit/`, one folder per case
   (`caseNN_<name>/main.py`), notebooks in `notebooks/`, tests in `tests/`. Keep `ROADMAP.md`,
   `ROADMAP-ko.md` and `PLAN.md` in step.
3. Both models live in `model/<name>/` as a Git LFS clone from Hugging Face (`docs/02-model.md`).
   Never commit it and never download a second copy into the Hugging Face cache.
4. Verify in three tiers: offline tests and the `python-lint` checks; `doctor.py`; each case against
   the local model, comparing with `tests/samples.json` from the model repository. Run the hosted API
   case only with the user's key and permission. Say plainly what was not verified.
5. Write English first and update the Korean twins in the same change. Use `centered-readme` for
   both README headers.
6. Keep keys in the ignored `.env`. Never print, log, or commit them.
7. Use `git-commit-helper` when a commit is requested, and wait for approval before commit or push.
