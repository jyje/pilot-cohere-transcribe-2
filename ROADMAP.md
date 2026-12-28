# Roadmap

English / [한국어](ROADMAP-ko.md)

Two models, always side by side: `nano` (450M, 0.9 GB) for quick iteration and `2b` (4.3 GB) for
comparison. Task level detail and commit titles live in [PLAN.md](PLAN.md).

```mermaid
flowchart LR
  P1[1. Local basics] --> P2[2. Compare nano and 2b]
  P2 --> R[v0.1.0]
  R --> P3[3. Your own audio]
  P3 --> P4[4. Alignment and hosted API]
  P4 --> P5[5. Faster runtimes and serving]
  P5 --> L[Later releases]
```

| Phase | Goal | Done when | Needs | Status |
| --- | --- | --- | --- | --- |
| 1. Local basics | Blog and model card examples run locally | Cases 01 to 04 and 06 run on English and Korean | Apple M2 or a GPU | done |
| 2. Compare | Same measurement on both models | Report and notebooks cover `nano` and `2b` | both models | done |
| 3. Your own audio | Meetings, noise, mixed Korean and English | A small labeled set with WER and CER per model | recordings you may use | in progress (tooling done) |
| 4. Alignment and API | Align known text, compare hosted and local | Forced alignment case, case 05 run with a key | `CO_API_KEY`, permission to upload | in progress (forced align done) |
| 5. Runtimes | Faster or lighter inference | mlx-audio or GGUF on the Mac; vLLM on an NVIDIA GPU | extra tools, a GPU for vLLM | planned |

## Out of scope for now

Fine-tuning and speaker diarization. The model does not do diarization.
