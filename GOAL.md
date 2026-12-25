# GOAL

## Initial prompt

"I want to follow https://cohere.com/blog/transcribe-2 in Python. Set up the Python project and
write the blog examples. Download the model from Hugging Face by cloning it directly into a `model/`
folder, and write that in the guide. Languages: 1. English, 2. Korean. Port the skills properly,
including the symlinks. Follow my nearby Python projects closely." (translated from Korean)

## Requirements

| # | Requirement | Answer |
| --- | --- | --- |
| 1 | Subject | Cohere Transcribe 2 speech recognition |
| 2 | Purpose | Reproduce the announcement and model card examples locally |
| 3 | Official docs | [Blog](https://cohere.com/blog/transcribe-2), [model card](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), [API](https://docs.cohere.com/docs/transcribe) |
| 4 | Cases | Quick start, batch and language detection, transcript modes, word timestamps, hosted API, long audio, model comparison; as scripts and executed notebooks |
| 5 | Models | Both `cohere-transcribe-2.0-nano` (default) and `cohere-transcribe-2.0`, Git LFS clones in `model/` |
| 6 | Python | 3.13 |
| 7 | Languages | English, Korean |
| 8 | Verification | Offline tests, then live runs on the English and Korean clips shipped with the model |

## What it is not

Not a benchmark of accuracy or speed, and not a production transcription service. Fine-tuning is out of
scope. Forced alignment of known text and vLLM serving are not part of `v0.1.0`; they are later
phases in [ROADMAP.md](ROADMAP.md).
