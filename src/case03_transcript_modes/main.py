"""Case 03: verbatim (keeps fillers) against clean (removes them)."""

from pilot_kit.cli import parser, selected
from pilot_kit.transcriber import MODES, LocalTranscriber


def main() -> None:
    args = parser(__doc__ or "").parse_args()
    samples = selected(args)
    transcriber = LocalTranscriber()

    for sample in samples:
        texts = {m: transcriber.transcribe([sample.path], sample.language, m)[0] for m in MODES}
        same = texts["verbatim"] == texts["clean"]
        print(f"\n[{sample.language}] {sample.sample_id}: {'identical' if same else 'different'}")
        for mode, text in texts.items():
            print(f"  {mode:8}: {text}")


if __name__ == "__main__":
    main()
