# Examples and results

English / [한국어](03-examples-ko.md)

All commands run in `src/`. Every case except 07 accepts `--model nano|2b`, `--audio FILE` and
`--language CODE`. The examples also take `--samples model|fleurs|all` (default `model`).

## Sample clips

- `model`: the clips shipped in each model repository, with the repository's expected outputs.
- `fleurs`: 3 English and 3 Korean test clips of [FLEURS](https://huggingface.co/datasets/google/fleurs)
  (Google, CC BY 4.0), 4 to 10 s each, 2.7 MB in total, kept unmodified in `src/samples/fleurs/`.
  Source, license and the reference text of every clip are in `src/samples/fleurs/samples.json`.
  They have reference text only, so expected-output and word-time checks are skipped.

```bash
uv run python -m case01_quickstart.main
uv run python -m case02_batch_language.main --model 2b
uv run python -m case03_transcript_modes.main
uv run python -m case04_word_timestamps.main
uv run python -m case05_cohere_api.main
uv run python -m case06_long_audio.main
uv run python -m case07_compare_models.main --write
uv run python -m case08_eval_manifest.main --manifest samples/fleurs/samples.json --all-models
uv run python -m case09_forced_align.main --model nano --samples all
```

## Notebooks

```bash
uv sync --extra notebook
uv run jupyter lab notebooks/
```

The committed notebooks keep their outputs. To run them again and replace the outputs:

```bash
cd notebooks
uv run jupyter nbconvert --to notebook --execute --inplace 01-quickstart.ipynb
```

Notebooks 01, 02 and 04 use every model you downloaded. Notebook 03 uses `TRANSCRIBE_MODEL`.
Run `uv run pytest` afterwards: it checks that every published cell ran without an error.

## What was measured

Apple M2, 16 GB, MPS, `bfloat16`, torch 2.15.0, transformers 5.27.0. Speed and FLEURS rows were measured on 2026-12-20, the rest on
2026-12-09. Full table:
[results/model-comparison.md](results/model-comparison.md).

| Topic | Finding |
| --- | --- |
| Reproducibility | Both models give the published text for all four clips (case, punctuation and spacing ignored) |
| Speed, model clips | nano 27 to 34 times real time, 2b 5 to 13 times. One 2b clip varied from 1.1 to 2.6 s between runs. On 2026-12-09 it was 35 to 42 and 13 to 15 |
| Speed, FLEURS clips | nano 10 to 29 times, 2b 7 to 10 times |
| FLEURS accuracy | CER 0 to 3.4%, WER 0 to 27.3%, the same for both models on all six clips |
| Word timestamps | Where the words match the published ones, start times differ by 0 ms |
| Language detection | `language=None` gave the same text as explicit codes for the 4 clip batch |
| Long audio | 73 s of joined clips differs from clip by clip transcripts by 0 to 2.8% WER |
| Clean mode | Removed "um", "uh" and "you know" from synthetic English. Left the Korean fillers as they were |

## Reading the error rates

WER and CER compare with the FLEURS reference text, after removing case and punctuation.

- The short Korean clip shows 50% (`2b`) to 83.3% (`nano`) WER, but only 16.7% `WER (no ko space)`
  and 4.0% CER for both models. That difference came purely from Korean spacing.
- `fleurs-ko-1` drops from 27.3% WER to 9.1% `WER (no ko space)` (3.0% CER) for both models.
- The long Korean clip shows 28.9% CER for both models. Its reference writes English names next to
  the Korean ones, which neither transcript contains.
- Forced alignment (`case09_forced_align`) matched the published word start times with 0 ms mean
  difference on all four model clips for both `nano` and `2b`.

## Not verified

- Case 05 (hosted API): no `CO_API_KEY`. It follows the API documentation and was not called.
- CUDA was not run. CPU speed is not recorded here.
- Real recordings, noise, or code switching. The clips are read speech and the filler test uses
  text to speech.
