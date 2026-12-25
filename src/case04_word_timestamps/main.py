"""Case 04: word timestamps, compared with the expected ones from the model repository."""

from pilot_kit.cli import parser, selected
from pilot_kit.evaluate import mean_start_error
from pilot_kit.transcriber import LocalTranscriber


def main() -> None:
    arguments = parser(__doc__ or "")
    arguments.add_argument("--show", type=int, default=8, help="words to print per clip")
    args = arguments.parse_args()
    if args.audio and not args.language:
        arguments.error("--language is required with --audio: alignment needs a language")
    samples = selected(args)
    transcriber = LocalTranscriber()

    for sample in samples:
        assert sample.language, "checked above: alignment needs a language"
        alignment = transcriber.align(sample.path, sample.language)
        print(f"\n[{sample.language}] {sample.sample_id}: {len(alignment.words)} words")
        for word in alignment.words[: args.show]:
            print(f"  {word.start:6.2f} - {word.end:6.2f}  {word.text}")
        if sample.outputs:
            error = mean_start_error(alignment, sample.expected_words())
            print(
                "  words differ from expected"
                if error is None
                else f"  mean start-time difference from expected: {error * 1000:.0f} ms"
            )


if __name__ == "__main__":
    main()
