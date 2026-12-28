"""One gateway to the local model, typed as a Protocol so tests can swap in a fake."""

import os
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from pilot_kit.model import require_model

# None asks the model to detect the language itself.
Language = str | None
MODES = ("verbatim", "clean")


@dataclass(frozen=True)
class Word:
    text: str
    start: float
    end: float


@dataclass(frozen=True)
class Alignment:
    text: str
    words: list[Word]
    unaligned_words: tuple[str, ...] = ()
    alignment_error: str | None = None


class Transcriber(Protocol):
    def transcribe(
        self,
        audio: Sequence[Path],
        language: Language | list[Language],
        mode: str = "verbatim",
    ) -> list[str]: ...

    def align(self, audio: Path, language: str, mode: str = "verbatim") -> Alignment: ...

    def force_align(
        self, audio: Path, text: str, language: str, mode: str = "verbatim"
    ) -> Alignment: ...


def pick_device(requested: str | None, *, cuda: bool, mps: bool) -> str:
    if requested:
        return requested
    if cuda:
        return "cuda"
    return "mps" if mps else "cpu"


def pick_dtype(requested: str | None, device: str) -> str:
    if requested:
        return requested
    return "float32" if device == "cpu" else "bfloat16"


class LocalTranscriber:
    """Loads processor and weights from model/ once. Never downloads anything."""

    def __init__(self, path: Path | None = None) -> None:
        import torch
        from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

        self.path = require_model(path)
        self.device = pick_device(
            os.getenv("TRANSCRIBE_DEVICE"),
            cuda=torch.cuda.is_available(),
            mps=torch.backends.mps.is_available(),
        )
        self.dtype = pick_dtype(os.getenv("TRANSCRIBE_DTYPE"), self.device)
        self.processor = AutoProcessor.from_pretrained(self.path, local_files_only=True)
        self.model = AutoModelForSpeechSeq2Seq.from_pretrained(
            self.path,
            local_files_only=True,
            device_map=self.device,
            dtype=getattr(torch, self.dtype),
        )

    def _inputs(self, audio: Sequence[Path], language, mode: str):
        return self.processor.apply_transcription_request(
            [str(path) for path in audio], language=language, transcript_mode=mode
        ).to(self.model.device, dtype=self.model.dtype)

    def _decode(self, sequences, inputs) -> list[str]:
        texts = self.processor.decode(
            sequences, skip_special_tokens=True, audio_chunk_index=inputs["audio_chunk_index"]
        )
        return [texts] if isinstance(texts, str) else list(texts)

    def transcribe(
        self,
        audio: Sequence[Path],
        language: Language | list[Language],
        mode: str = "verbatim",
    ) -> list[str]:
        inputs = self._inputs(audio, language, mode)
        return self._decode(self.model.generate(**inputs), inputs)

    def align(self, audio: Path, language: str, mode: str = "verbatim") -> Alignment:
        inputs = self._inputs([audio], language, mode)
        # The model returns a dict itself; passing return_dict_in_generate too raises TypeError.
        outputs = self.model.generate(**inputs, return_alignment_logits=True)
        texts = self._decode(outputs.sequences, inputs)
        result = self.processor.align_word_timestamps(
            texts,
            outputs.alignment_logits,
            inputs["attention_mask"],
            language=language,
            audio_chunk_index=inputs["audio_chunk_index"],
        )[0]
        words = [Word(c["text"], *c["timestamp"]) for c in result["chunks"]]
        return Alignment(
            texts[0],
            words,
            tuple(result.get("unaligned_words", ())),
            result.get("alignment_error"),
        )

    def force_align(
        self, audio: Path, text: str, language: str, mode: str = "verbatim"
    ) -> Alignment:
        """Align a known transcript to audio by running the encoder without decoding."""
        import torch

        inputs = self._inputs([audio], language, mode)
        with torch.inference_mode():
            encoder_outputs = self.model.model.encoder(
                inputs["input_features"],
                attention_mask=inputs["attention_mask"],
                output_hidden_states=True,
            )
            alignment_logits = self.model.get_alignment_logits(
                encoder_outputs, inputs["input_features"], inputs["attention_mask"]
            )
        result = self.processor.align_word_timestamps(
            text,
            alignment_logits,
            inputs["attention_mask"],
            language=language,
            audio_chunk_index=inputs["audio_chunk_index"],
        )
        words = [Word(c["text"], *c["timestamp"]) for c in result["chunks"]]
        return Alignment(
            text,
            words,
            tuple(result.get("unaligned_words", ())),
            result.get("alignment_error"),
        )
