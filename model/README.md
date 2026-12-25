# model/

Clone Hugging Face model repositories directly into this folder. Everything here except this file,
`.gitignore` and `.gitkeep` stays out of Git.

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano
git lfs install --local
git lfs pull
git lfs dedup
```

Full guide: [English](../docs/02-model.md) / [한국어](../docs/02-model-ko.md)
