# model/

Clone Hugging Face model repositories directly into this folder. Everything here except this file,
`.gitignore` and `.gitkeep` stays out of Git.

To save disk space, downloaded model folders can be deleted and re-downloaded at any time:

```bash
# nano (~0.9 GB weights; ~1.7 GB before dedup)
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
cd ..
```

To free disk space again:

```bash
rm -rf cohere-transcribe-2.0 cohere-transcribe-2.0-nano
```

Full guide: [English](../docs/02-model.md) / [한국어](../docs/02-model-ko.md)
