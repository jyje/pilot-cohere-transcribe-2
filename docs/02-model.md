# Model

English / [한국어](02-model-ko.md)

This pilot uses the small model,
[CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano):
450M parameters, about 0.9 GB, Apache 2.0. The repository was not gated when this pilot cloned it,
so no Hugging Face token was needed.

## Clone into `model/`

Run this from the repo root:

```bash
cd model
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano
git lfs install --local
git lfs pull
git lfs dedup
```

| Step | Why |
| --- | --- |
| `GIT_LFS_SKIP_SMUDGE=1 git clone` | Clone the small files first, with pointers for the large ones |
| `git lfs install --local` | Enable LFS for this clone only, without touching your global Git config |
| `git lfs pull` | Download the weights (0.9 GB) and the sample audio |
| `git lfs dedup` | macOS APFS: share blocks between `.git/lfs` and the checkout, saving about 0.9 GB |

The result is `model/cohere-transcribe-2.0-nano/`, which the code uses by default. The folder itself is
kept by `.gitkeep`, while its contents are ignored, so weights are never committed.

## Check

```bash
cd src
uv run python doctor.py
```

A `model.safetensors` of about 130 bytes is an LFS pointer: run `git lfs pull` again.

## The larger model

[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) has 2B parameters
(about 4.3 GB, so keep about 10 GB free while downloading). Clone it the same way, then:

```bash
TRANSCRIBE_MODEL=cohere-transcribe-2.0 uv run python -m case01_quickstart.main
```

Both models were run in this pilot. Pass `--model 2b` to a case, or set `TRANSCRIBE_MODEL`. The 2B
results come from revision `48365bd792a8542f8a833ee468c261106a9dc80d`.

## Revision used

The results in [03-examples.md](03-examples.md) come from revision
`5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`. To reproduce them, run
`git checkout 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` inside the model folder.

## Sample audio

The model repository ships two [FLEURS](https://huggingface.co/datasets/google/fleurs) clips per
language under `tests/audio/`, with expected transcripts and word timestamps in
`tests/samples.json`. The cases use the English and Korean ones, so no extra audio is needed.
