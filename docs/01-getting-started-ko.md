# 시작하기

[English](01-getting-started.md) / 한국어

## 준비물

- [uv](https://docs.astral.sh/uv/) (Python 3.13은 uv가 설치해 줍니다)
- 가중치를 받기 위한 [Git LFS](https://git-lfs.com) (macOS: `brew install git-lfs`)
- 여유 디스크 약 4 GB: 가중치 0.9 GB(내려받는 동안에는 두 배)와 Python 환경
- CUDA 또는 Apple MPS GPU 권장. CPU도 동작하지만 느리며, 이 저장소에서는 측정하지 않았습니다.

## 설정

```bash
cd src
uv sync
```

그다음 모델을 클론합니다: [02-model-ko.md](02-model-ko.md)

로컬 예제에는 키가 필요 없습니다. 호스팅 API(case 05)를 쓰려면 저장소 루트에서 `.env.sample`을
`.env`로 복사하고 `CO_API_KEY`를 넣습니다.

## 점검

```bash
cd src
uv run python doctor.py
uv run pytest
uv run ruff check --fix . && uv run ruff format . && uv run ty check .
```

테스트는 오프라인입니다. 모델도 키도 필요 없습니다.

## 설정값

| 변수 | 기본값 | 의미 |
| --- | --- | --- |
| `TRANSCRIBE_MODEL` | `cohere-transcribe-2.0-nano` | `model/` 아래 폴더 이름 또는 절대 경로 |
| `TRANSCRIBE_DEVICE` | `cuda`, `mps`, `cpu` 순 | torch 장치 |
| `TRANSCRIBE_DTYPE` | `bfloat16` (CPU는 `float32`) | torch dtype |
| `CO_API_KEY` | 없음 | case 05에서만 사용 |
