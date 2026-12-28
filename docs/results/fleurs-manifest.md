# Manifest evaluation

Manifest: `samples.json` (6 clips).

- Machine: Darwin arm64
- torch 2.15.0, transformers 5.27.0
- Runs per clip: 1, after one warm-up call

## cohere-transcribe-2.0-nano

Device `mps`, `bfloat16`, loaded in 2.2 s.

| clip | audio | seconds, mean (min to max) | speed | WER | WER (no ko space) | CER | matches expected | word start difference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fleurs-en-1 | 8.8 s | 0.28 (0.28 to 0.28) | 31.6x | 9.5% | 9.5% | 3.4% | no | n/a |
| fleurs-en-2 | 5.8 s | 0.26 (0.26 to 0.26) | 22.1x | 6.7% | 6.7% | 2.7% | no | n/a |
| fleurs-en-3 | 4.3 s | 0.22 (0.22 to 0.22) | 19.9x | 0.0% | 0.0% | 0.0% | yes | n/a |
| fleurs-ko-1 | 8.9 s | 0.29 (0.29 to 0.29) | 30.3x | 27.3% | 9.1% | 3.0% | no | n/a |
| fleurs-ko-2 | 9.9 s | 0.34 (0.34 to 0.34) | 29.4x | 13.3% | 13.3% | 2.5% | no | n/a |
| fleurs-ko-3 | 7.0 s | 0.29 (0.29 to 0.29) | 23.8x | 0.0% | 0.0% | 0.0% | yes | n/a |

## cohere-transcribe-2.0

Device `mps`, `bfloat16`, loaded in 2.5 s.

| clip | audio | seconds, mean (min to max) | speed | WER | WER (no ko space) | CER | matches expected | word start difference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fleurs-en-1 | 8.8 s | 0.74 (0.74 to 0.74) | 11.8x | 9.5% | 9.5% | 3.4% | no | n/a |
| fleurs-en-2 | 5.8 s | 0.62 (0.62 to 0.62) | 9.3x | 6.7% | 6.7% | 2.7% | no | n/a |
| fleurs-en-3 | 4.3 s | 0.51 (0.51 to 0.51) | 8.5x | 0.0% | 0.0% | 0.0% | yes | n/a |
| fleurs-ko-1 | 8.9 s | 0.76 (0.76 to 0.76) | 11.8x | 27.3% | 9.1% | 3.0% | no | n/a |
| fleurs-ko-2 | 9.9 s | 0.82 (0.82 to 0.82) | 12.1x | 13.3% | 13.3% | 2.5% | no | n/a |
| fleurs-ko-3 | 7.0 s | 0.72 (0.72 to 0.72) | 9.8x | 0.0% | 0.0% | 0.0% | yes | n/a |
