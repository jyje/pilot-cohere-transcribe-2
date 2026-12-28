# Plan

The single source of truth for scope and progress. One checklist item is one meaningful piece of
work and one commit. Nothing is committed or pushed without the user's approval. Phases match
[ROADMAP.md](ROADMAP.md).

## Decisions

| Topic | Decision |
| --- | --- |
| Models | `cohere-transcribe-2.0-nano` (default) and `cohere-transcribe-2.0`, Git LFS clones in `model/` |
| Library | `transformers` 5.27 or newer. The model card still says to install from git; the release has the model |
| Python | 3.13, uv project in `src/` |
| Languages | English first, then Korean |
| Test audio | The FLEURS clips and expected outputs inside each model repository, plus six FLEURS test clips (CC BY 4.0) in `src/samples/fleurs/` with reference text |
| Release | `v0.1.0` covers phases 1 and 2. Later phases ship as later releases |

## Verification strategy

| Tier | What | Needs |
| --- | --- | --- |
| 1. Unit | Paths, samples, metrics, evaluation with a fake transcriber, notebook contract | nothing |
| 2. Script | `doctor.py` and the cases against the local models | downloaded models |
| 3. Notebook | Executed notebooks with kept outputs, both models | downloaded models, macOS for filler speech |

## Checklist

### Phase 1: local basics

- [x] Scaffold the uv project, skills, `.agents` link, CI and docs | `🎉 init: set up pilot-cohere-transcribe-2`
- [x] Model folder, clone guide and `doctor.py` | `✨ feat(model): clone models into model/`
- [x] Transcriber gateway with offline tests | `✨ feat(transcriber): add local gateway`
- [x] Cases 01 to 04: quick start, batch, modes, word timestamps | `✨ feat(cases): add model card examples`
- [x] Case 06: long audio | `✨ feat(long-audio): add chunked transcription case`

### Phase 2: compare both models

- [x] `--model` option and case 07 report | `✨ feat(compare): compare nano and 2b`
- [x] Executed notebooks | `✅ test(notebooks): record results for both models`
- [x] README, roadmap and guides in English and Korean | `📄 docs(readme): publish guides and results`

### Release v0.1.0

- [x] CI passes on `main`
- [x] Code review, then `🚀 release: v0.1.0` (tag `v0.1.0` published)

### Phase 3: your own audio

- [ ] Choose recordings that may be used and write references; keep them out of Git
- [x] WER that ignores Korean spacing, next to the current WER and CER
- [x] Manifest based evaluation (audio, language, reference) | `✨ feat(eval): evaluate a manifest of recordings`
- [ ] Report WER and CER per model, with Korean spacing and number formats discussed | `✅ test(eval): record own-audio results`

### Phase 4: alignment and hosted API

- [x] Forced alignment of known text | `✨ feat(align): align a given transcript`
- [ ] Run case 05 with `CO_API_KEY`, only with permission to upload | `✅ test(api): record hosted results`

### Phase 5: runtimes

- [ ] Try mlx-audio or GGUF on Apple Silicon and compare speed and memory | `✅ test(runtime): compare Apple Silicon runtimes`
- [ ] vLLM serving on an NVIDIA GPU | `✨ feat(vllm): add serving guide`

## Not verified yet

- Own-audio recordings (Phase 3): manifest evaluation ran on the public FLEURS manifest (`src/samples/fleurs/samples.json`); personal recordings were not added.
- Case 05 (hosted API): no key was provided.
- CUDA was not run. CPU ran once on the FLEURS clips and its speed is not recorded.
- Phase 5 runtimes (mlx-audio / GGUF / vLLM) were not run.
