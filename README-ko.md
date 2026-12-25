<div align="center">

# jyje/pilot-cohere-transcribe-2

<img width="120" src="https://raw.githubusercontent.com/marwin1991/profile-technology-icons/refs/heads/main/icons/python.png" alt="Python" title="Python"/>

🚀 Cohere Transcribe 2를 영어·한국어 음성으로 로컬에서 실행합니다

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org)
[![Model](https://img.shields.io/badge/Model-Transcribe%202-39594D)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)

[English](README.md) / [한국어](README-ko.md) / [문서](docs/README.md) / [로드맵](ROADMAP-ko.md)

</div>

## 이 파일럿의 목표

[Cohere Transcribe 2 발표 글](https://cohere.com/blog/transcribe-2)과 모델 카드를 Python으로 따라
하면서, 작은 모델과 큰 모델을 나란히 실행하고 무엇이 되는지 기록합니다.

```mermaid
flowchart LR
  HF[(Hugging Face)] -- git lfs clone --> M[model/]
  A[음성] --> G[Transcriber 게이트웨이]
  M --> G
  G --> T[전사문]
  G --> W[단어 타임스탬프]
```

| 모델 | 파라미터 | 내려받는 크기 | 짧은 이름 |
| --- | --- | --- | --- |
| [cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 450M | 0.9 GB | `nano` (기본) |
| [cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 2B | 4.3 GB | `2b` |

## 빠른 시작

[uv](https://docs.astral.sh/uv/)와 [Git LFS](https://git-lfs.com)가 필요합니다.

```bash
cd model
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano && git lfs install --local && git lfs pull && git lfs dedup
cd ../../src
uv sync
uv run python doctor.py
uv run python -m case01_quickstart.main
```

큰 모델은 `cohere-transcribe-2.0`을 같은 방법으로 클론한 뒤 `--model 2b`를 붙입니다. 내 파일은
이렇게 실행합니다.

```bash
uv run python -m case01_quickstart.main --audio path/to/file.wav --language ko
```

## 예제

| 예제 | 내용 | 노트북 |
| --- | --- | --- |
| `case01_quickstart` | 클립 하나씩 전사 | [01](src/notebooks/01-quickstart.ipynb) |
| `case02_batch_language` | 혼합 배치, 언어 자동 감지 | [02](src/notebooks/02-language-and-modes.ipynb) |
| `case03_transcript_modes` | `verbatim`과 `clean` 비교 | [02](src/notebooks/02-language-and-modes.ipynb) |
| `case04_word_timestamps` | 단어 타임스탬프 | [03](src/notebooks/03-timestamps-and-long-audio.ipynb) |
| `case05_cohere_api` | 호스팅 API (키 필요, 미실행) | 없음 |
| `case06_long_audio` | 35초가 넘는 음성 | [03](src/notebooks/03-timestamps-and-long-audio.ipynb) |
| `case07_compare_models` | 두 모델을 같은 클립으로 비교 | [04](src/notebooks/04-compare-models.ipynb) |

## 결과

Apple M2(16 GB), MPS, `bfloat16`에서 모델 저장소에 함께 들어 있는 영어 2개, 한국어 2개 클립으로
측정했습니다. 동작 확인이며 벤치마크가 아닙니다.

| | nano | 2b |
| --- | --- | --- |
| 속도(실시간 대비 배수, 2026-12-20 측정) | 27~34 | 5~13 |
| 모델이 공개한 출력과 전사문 일치 | 4개 중 4개 | 4개 중 4개 |
| 언어 자동 감지가 지정과 같음 | 4개 중 4개 | 4개 중 4개 |
| `clean`의 추임새 제거(합성 음성) | 영어 제거, 한국어 유지 | 영어 제거, 한국어 유지 |

자세한 내용과 주의점: [예제와 결과](docs/03-examples-ko.md),
[전체 비교표](docs/results/model-comparison.md)

## 참고

- [Introducing Transcribe 2](https://cohere.com/blog/transcribe-2)
- [모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Cohere 전사 API](https://docs.cohere.com/docs/transcribe)
- [jyje Python 파일럿 템플릿](https://github.com/jyje/template-pilot-ai-python)
