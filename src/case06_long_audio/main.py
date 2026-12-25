"""Case 06: audio over 35 s is split at quiet points and joined back by the processor."""

import tempfile
import time
from pathlib import Path

from pilot_kit.audio import concatenate
from pilot_kit.cli import parser, selected
from pilot_kit.metrics import wer
from pilot_kit.transcriber import LocalTranscriber


def main() -> None:
    arguments = parser(__doc__ or "")
    arguments.add_argument("--repeat", type=int, default=2, help="times to repeat the clip list")
    args = arguments.parse_args()
    samples = selected(args)
    transcriber = LocalTranscriber()

    if args.audio:
        started = time.perf_counter()
        print(transcriber.transcribe([args.audio], args.language)[0])
        print(f"\n{time.perf_counter() - started:.1f}s")
        return

    with tempfile.TemporaryDirectory() as folder:
        for language in dict.fromkeys(s.language for s in samples):
            clips = [s for s in samples if s.language == language] * args.repeat
            joined = Path(folder) / f"{language}.wav"
            length = concatenate([s.path for s in clips], joined)
            separate = " ".join(transcriber.transcribe([s.path], language)[0] for s in clips)
            started = time.perf_counter()
            text = transcriber.transcribe([joined], language)[0]
            seconds = time.perf_counter() - started
            print(f"\n[{language}] {length:.1f}s of audio in {seconds:.1f}s")
            print(f"  WER against the clips transcribed one by one: {wer(separate, text):.1%}")
            print(f"  {text}")


if __name__ == "__main__":
    main()
