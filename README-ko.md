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

## 모델 다시 받기와 정리

모델 가중치는 Git에 올리지 않으며, 디스크 공간을 비울 때 삭제할 수 있습니다. 나중에 다시 받으려면
저장소 루트에서 아래 명령을 실행하세요([uv](https://docs.astral.sh/uv/), [Git LFS](https://git-lfs.com) 필요).

```bash
cd model
# nano (기본 모델, 가중치 약 0.9 GB, dedup 전 약 1.7 GB)
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano
git checkout 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
git lfs install --local && git lfs pull && git lfs dedup
cd ..

# 2b (가중치 약 4.3 GB, dedup 전 약 8.0 GB, 여유 공간 10 GB 권장)
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0
cd cohere-transcribe-2.0
git checkout 48365bd792a8542f8a833ee468c261106a9dc80d
git lfs install --local && git lfs pull && git lfs dedup
cd ../../src
```

그다음 Python 환경을 동기화하고 상태를 확인합니다.

```bash
uv sync
uv run python doctor.py
uv run python -m case01_quickstart.main
uv run python -m case01_quickstart.main --model 2b --audio path/to/file.wav --language ko
```

디스크 공간을 다시 비우려면 아래 명령으로 두 모델 폴더만 삭제합니다(`model/README.md`, `.gitkeep`은
유지되며 dedup 전 기준 약 9.8 GB 확보).

```bash
rm -rf model/cohere-transcribe-2.0 model/cohere-transcribe-2.0-nano
```

자세한 설정 방법(LFS 포인터, 리비전, 용량 안내): [docs/02-model-ko.md](docs/02-model-ko.md)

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
| `case08_eval_manifest` | JSON 매니페스트 평가(WER, 한국어 띄어쓰기 무시 WER, CER) | 없음 |
| `case09_forced_align` | 알고 있는 전사문 forced alignment | 없음 |

## 결과

Apple M2(16 GB), MPS, `bfloat16`에서 모델 저장소에 함께 들어 있는 영어 2개, 한국어 2개 클립으로
측정했습니다. 동작 확인이며 벤치마크가 아닙니다.

| | nano | 2b |
| --- | --- | --- |
| 속도(실시간 대비 배수, 2026-12-28 측정) | 33~41 | 13~15 |
| 모델이 공개한 출력과 전사문 일치 | 4개 중 4개 | 4개 중 4개 |
| 언어 자동 감지가 지정과 같음 | 4개 중 4개 | 4개 중 4개 |
| Forced alignment 시작 시각 차이(모델 클립 4개) | 0 ms | 0 ms |
| `clean`의 추임새 제거(합성 음성) | 영어 제거, 한국어 유지 | 영어 제거, 한국어 유지 |

자세한 내용과 주의점: [예제와 결과](docs/03-examples-ko.md),
[전체 비교표](docs/results/model-comparison.md),
[FLEURS 매니페스트 평가](docs/results/fleurs-manifest.md)

## 참고

- [Introducing Transcribe 2](https://cohere.com/blog/transcribe-2)
- [모델 카드](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Cohere 전사 API](https://docs.cohere.com/docs/transcribe)
- [jyje Python 파일럿 템플릿](https://github.com/jyje/template-pilot-ai-python)
