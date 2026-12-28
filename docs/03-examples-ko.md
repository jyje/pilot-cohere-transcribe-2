# 예제와 결과

[English](03-examples.md) / 한국어

모든 명령은 `src/`에서 실행합니다. case 07을 뺀 예제는 `--model nano|2b`, `--audio 파일`,
`--language 코드`를 받습니다. 예제는 `--samples model|fleurs|all`(기본 `model`)도 받습니다.

## 샘플 음성

- `model`: 각 모델 저장소에 들어 있는 클립과 저장소가 공개한 기대 출력.
- `fleurs`: [FLEURS](https://huggingface.co/datasets/google/fleurs)(Google, CC BY 4.0) 테스트
  클립 중 영어 3개와 한국어 3개. 각 4~10초, 합계 2.7MB이며 `src/samples/fleurs/`에 원본 그대로 둡니다.
  출처, 라이선스, 클립별 참조 전사문은 `src/samples/fleurs/samples.json`에 있습니다.
  참조 전사문만 있어서 기대 출력과 단어 시각 비교는 건너뜁니다.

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

## 노트북

```bash
uv sync --extra notebook
uv run jupyter lab notebooks/
```

커밋하는 노트북에는 출력이 남아 있습니다. 다시 실행해 출력을 바꾸려면 다음과 같이 합니다.

```bash
cd notebooks
uv run jupyter nbconvert --to notebook --execute --inplace 01-quickstart.ipynb
```

노트북 01, 02, 04는 내려받은 모든 모델을 사용하고, 03은 `TRANSCRIBE_MODEL`을 따릅니다. 실행 후
`uv run pytest`를 돌리면 공개하는 셀이 모두 오류 없이 실행됐는지 확인합니다.

## 측정한 것

2026-12-09, Apple M2 16 GB, MPS, `bfloat16`, torch 2.15.0, transformers 5.27.0. 속도와 FLEURS 항목은 2026-12-20, 나머지는
2026-12-09에 측정했습니다. 전체 표:
[results/model-comparison.md](results/model-comparison.md)

| 항목 | 결과 |
| --- | --- |
| 재현성 | 두 모델 모두 클립 4개에서 공개된 전사문과 같음(대소문자, 문장부호, 띄어쓰기 정리 후) |
| 속도(모델 포함 클립) | nano는 실시간의 27~34배, 2b는 5~13배. 2b의 한 클립은 실행마다 1.1~2.6초로 흔들렸습니다. 2026-12-09에는 35~42배, 13~15배였습니다 |
| 속도(FLEURS 클립) | nano 10~29배, 2b 7~10배 |
| FLEURS 정확도 | 6개 클립에서 CER 0~3.4%, WER 0~27.3%, 두 모델이 같음 |
| 단어 타임스탬프 | 단어가 공개 값과 같은 경우 시작 시각 차이 0 ms |
| 언어 감지 | 4개 클립 배치에서 `language=None`이 언어 지정과 같은 결과 |
| 긴 음성 | 이어 붙인 73초 음성은 클립별 전사와 WER 0~2.8% 차이 |
| Clean 모드 | 합성 영어에서는 "um", "uh", "you know" 제거. 한국어 추임새는 그대로 |

## 오류율 읽는 법

WER과 CER은 대소문자와 문장부호를 뺀 뒤 FLEURS 정답 문장과 비교한 값입니다.

- 짧은 한국어 클립은 WER이 `2b` 50.0%, `nano` 83.3%지만, `WER (no ko space)`는 두 모델 모두
  16.7%(CER 4.0%)로 같습니다. 차이는 순수하게 띄어쓰기 때문입니다.
- `fleurs-ko-1`은 두 모델 모두 WER 27.3%에서 `WER (no ko space)` 9.1%(CER 3.0%)로 줄어듭니다.
- 긴 한국어 클립은 두 모델 모두 CER 28.9%입니다. 정답 문장에 한국어 이름 옆에 영어 이름이 함께 적혀
  있는데, 전사문에는 영어 이름이 없습니다.
- Forced alignment(`case09_forced_align`)은 두 모델 모두 모델 내장 클립 4개에서 공개된 단어 시작
  시각과 평균 차이 0 ms를 보였습니다.

## 확인하지 않은 것

- case 05(호스팅 API): `CO_API_KEY`가 없어 호출하지 않았습니다. API 문서에 맞춰 작성만 했습니다.
- CUDA는 실행하지 않았습니다. CPU 속도는 여기에 기록하지 않았습니다.
- 실제 녹음, 소음, 한영 혼용. 클립은 낭독 음성이고 추임새 시험은 TTS 합성 음성입니다.
