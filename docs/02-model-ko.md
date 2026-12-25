# 모델

[English](02-model.md) / 한국어

이 파일럿은 작은 모델인
[CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)를
사용합니다. 파라미터 450M, 약 0.9 GB, 라이선스는 Apache 2.0입니다. 클론할 때 접근 제한이 없어서
Hugging Face 토큰이 필요하지 않았습니다.

## `model/`에 클론하기

저장소 루트에서 실행합니다.

```bash
cd model
GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
cd cohere-transcribe-2.0-nano
git lfs install --local
git lfs pull
git lfs dedup
```

| 단계 | 이유 |
| --- | --- |
| `GIT_LFS_SKIP_SMUDGE=1 git clone` | 큰 파일은 포인터로 두고 작은 파일부터 클론 |
| `git lfs install --local` | 전역 Git 설정을 건드리지 않고 이 클론에만 LFS 적용 |
| `git lfs pull` | 가중치(0.9 GB)와 샘플 음성 내려받기 |
| `git lfs dedup` | macOS APFS: `.git/lfs`와 작업 파일이 블록을 공유해 약 0.9 GB 절약 |

결과는 `model/cohere-transcribe-2.0-nano/`이며 코드가 기본으로 사용합니다. 폴더 자체는 `.gitkeep`으로 유지하고
내용은 Git에서 제외하므로 가중치가 커밋되지 않습니다.

## 확인

```bash
cd src
uv run python doctor.py
```

`model.safetensors`가 130바이트 정도라면 LFS 포인터입니다. `git lfs pull`을 다시 실행하세요.

## 더 큰 모델

[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)은 파라미터
2B입니다(약 4.3 GB, 내려받는 동안 여유 공간 약 10 GB 필요). 같은 방법으로 클론한 뒤 실행합니다.

```bash
TRANSCRIBE_MODEL=cohere-transcribe-2.0 uv run python -m case01_quickstart.main
```

두 모델 모두 이 파일럿에서 실행했습니다. 예제에 `--model 2b`를 붙이거나 `TRANSCRIBE_MODEL`을
설정합니다. 2B 결과의 리비전은 `48365bd792a8542f8a833ee468c261106a9dc80d`입니다.

## 사용한 리비전

[03-examples-ko.md](03-examples-ko.md)의 결과는 리비전
`5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`에서 나왔습니다. 재현하려면 모델 폴더에서
`git checkout 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`를 실행하세요.

## 샘플 음성

모델 저장소의 `tests/audio/`에는 언어마다 [FLEURS](https://huggingface.co/datasets/google/fleurs)
클립 두 개가 있고, `tests/samples.json`에 기대 전사문과 단어 타임스탬프가 있습니다. 예제는 영어와
한국어 클립을 사용하므로 별도의 음성이 필요 없습니다.
