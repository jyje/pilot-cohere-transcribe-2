"""Case 01: the model card quick start, one clip at a time, English then Korean."""

import time

from pilot_kit.cli import parser, selected
from pilot_kit.metrics import cer, wer
from pilot_kit.transcriber import LocalTranscriber


def main() -> None:
    args = parser(__doc__ or "").parse_args()
    samples = selected(args)
    started = time.perf_counter()
    transcriber = LocalTranscriber()
    load_s = time.perf_counter() - started
    print(f"device={transcriber.device} dtype={transcriber.dtype} load={load_s:.1f}s")

    for sample in samples:
        started = time.perf_counter()
        text = transcriber.transcribe([sample.path], sample.language)[0]
        seconds = time.perf_counter() - started
        print(f"\n[{sample.language}] {sample.sample_id}  {seconds:.1f}s")
        print(f"  output   : {text}")
        if sample.reference:
            speed = sample.duration_s / seconds
            print(f"  audio    : {sample.duration_s:.1f}s ({speed:.1f}x real time)")
            if sample.outputs:
                print(f"  expected : {'same' if text == sample.expected() else sample.expected()}")
            print(f"  WER {wer(sample.reference, text):.1%}  CER {cer(sample.reference, text):.1%}")


if __name__ == "__main__":
    main()
