# Getting started

English / [한국어](01-getting-started-ko.md)

## Requirements

- [uv](https://docs.astral.sh/uv/) (it installs Python 3.13 for you)
- [Git LFS](https://git-lfs.com) to download the weights (`brew install git-lfs` on macOS)
- About 4 GB of free disk: 0.9 GB of weights (twice while downloading) and the Python environment
- A GPU through CUDA or Apple MPS is recommended. CPU works but is slow and was not measured here.

## Setup

```bash
cd src
uv sync
```

Then clone the model: see [02-model.md](02-model.md).

No key is needed for the local cases. For the hosted API (case 05), copy `.env.sample` to `.env` at
the repo root and set `CO_API_KEY`.

## Check

```bash
cd src
uv run python doctor.py
uv run pytest
uv run ruff check --fix . && uv run ruff format . && uv run ty check .
```

The tests are offline. They need neither the model nor a key.

## Settings

| Variable | Default | Meaning |
| --- | --- | --- |
| `TRANSCRIBE_MODEL` | `cohere-transcribe-2.0-nano` | Folder under `model/`, or an absolute path |
| `TRANSCRIBE_DEVICE` | `cuda`, then `mps`, then `cpu` | torch device |
| `TRANSCRIBE_DTYPE` | `bfloat16` (`float32` on CPU) | torch dtype |
| `CO_API_KEY` | unset | Only for case 05 |
