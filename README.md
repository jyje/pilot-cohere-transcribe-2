<div align="center">

# jyje/pilot-cohere-transcribe-2

<img width="120" src="https://raw.githubusercontent.com/marwin1991/profile-technology-icons/refs/heads/main/icons/python.png" alt="Python" title="Python"/>

🚀 Run Cohere Transcribe 2 locally on English and Korean speech

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org)
[![Model](https://img.shields.io/badge/Model-Transcribe%202-39594D)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)

[English](README.md) / [한국어](README-ko.md) / [Docs](docs/README.md) / [Roadmap](ROADMAP.md)

</div>

## A goal of this pilot

Follow the [Cohere Transcribe 2 announcement](https://cohere.com/blog/transcribe-2) and its model
card in Python, with the small and the large model side by side, and record what works.

```mermaid
flowchart LR
  HF[(Hugging Face)] -- git lfs clone --> M[model/]
  A[audio] --> G[Transcriber gateway]
  M --> G
  G --> T[text]
  G --> W[word timestamps]
```

| Model | Parameters | Download | Short name |
| --- | --- | --- | --- |
| [cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 450M | 0.9 GB | `nano` (default) |
| [cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 2B | 4.3 GB | `2b` |

## Re-downloading and cleaning up models

Model weights are not kept in Git (and are removed when freeing disk space). To re-download them
later into `model/`, run from the repo root (requires [uv](https://docs.astral.sh/uv/) and
[Git LFS](https://git-lfs.com)):

```bash
cd model
# nano (default, ~0.9 GB weights; ~1.7 GB before dedup)
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano
git checkout 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
git lfs install --local && git lfs pull && git lfs dedup
cd ..

# 2b (~4.3 GB weights; ~8.0 GB before dedup, keep ~10 GB free)
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0
cd cohere-transcribe-2.0
git checkout 48365bd792a8542f8a833ee468c261106a9dc80d
git lfs install --local && git lfs pull && git lfs dedup
cd ../../src
```

Then sync the Python environment and verify:

```bash
uv sync
uv run python doctor.py
uv run python -m case01_quickstart.main
uv run python -m case01_quickstart.main --model 2b --audio path/to/file.wav --language ko
```

To free disk space again (removes ~9.8 GB without dedup; keeps `model/README.md` and `.gitkeep`):

```bash
rm -rf model/cohere-transcribe-2.0 model/cohere-transcribe-2.0-nano
```

Full setup notes (LFS pointers, revisions, disk usage): [docs/02-model.md](docs/02-model.md).

## Cases

| Case | What it shows | Notebook |
| --- | --- | --- |
| `case01_quickstart` | One clip at a time | [01](src/notebooks/01-quickstart.ipynb) |
| `case02_batch_language` | Mixed batch, auto language detection | [02](src/notebooks/02-language-and-modes.ipynb) |
| `case03_transcript_modes` | `verbatim` against `clean` | [02](src/notebooks/02-language-and-modes.ipynb) |
| `case04_word_timestamps` | Word level timestamps | [03](src/notebooks/03-timestamps-and-long-audio.ipynb) |
| `case05_cohere_api` | Hosted API (needs a key, not run) | none |
| `case06_long_audio` | Audio over 35 s | [03](src/notebooks/03-timestamps-and-long-audio.ipynb) |
| `case07_compare_models` | Both models, same clips | [04](src/notebooks/04-compare-models.ipynb) |
| `case08_eval_manifest` | Evaluate a JSON manifest (WER, Korean-spacing WER, CER) | none |
| `case09_forced_align` | Forced alignment of a known transcript | none |

## Results

Measured on an Apple M2 with 16 GB, MPS and `bfloat16`, on the two English and two Korean clips that
ship with each model. This is a behavior check, not a benchmark.

| | nano | 2b |
| --- | --- | --- |
| Speed, times real time (measured 2026-12-28) | 33 to 41 | 13 to 15 |
| Text matches the model's published output | 4 of 4 | 4 of 4 |
| Auto language detection equals explicit | 4 of 4 | 4 of 4 |
| Forced alignment start-time diff (4 model clips) | 0 ms | 0 ms |
| `clean` removed fillers (synthetic speech) | English yes, Korean no | English yes, Korean no |

Details and caveats: [examples and results](docs/03-examples.md),
[full comparison](docs/results/model-comparison.md),
[FLEURS manifest evaluation](docs/results/fleurs-manifest.md).

## References

- [Introducing Transcribe 2](https://cohere.com/blog/transcribe-2)
- [Model card](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Cohere transcription API](https://docs.cohere.com/docs/transcribe)
- [jyje Python pilot template](https://github.com/jyje/template-pilot-ai-python)
