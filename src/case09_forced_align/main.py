"""Case 09: forced alignment of a known transcript without running the decoder."""

from pilot_kit.cli import parser, selected
from pilot_kit.evaluate import mean_start_error
from pilot_kit.transcriber import LocalTranscriber


def main() -> None:
    arguments = parser(__doc__ or "")
    arguments.add_argument("--text", help="known transcript to align (required with --audio)")
    arguments.add_argument("--show", type=int, default=8, help="words to print per clip")
    args = arguments.parse_args()
    if args.audio and (not args.language or not args.text):
        arguments.error("--language and --text are required with --audio")
    samples = selected(args)
    transcriber = LocalTranscriber()

    for sample in samples:
        assert sample.language, "checked above: forced alignment needs a language"
        text = args.text if args.audio else sample.expected()
        alignment = transcriber.force_align(sample.path, text, sample.language)
        print(f"\n[{sample.language}] {sample.sample_id}: {len(alignment.words)} words")
        for word in alignment.words[: args.show]:
            print(f"  {word.start:6.2f} - {word.end:6.2f}  {word.text}")
        if alignment.unaligned_words:
            print(f"  unaligned ({len(alignment.unaligned_words)}): {alignment.unaligned_words}")
        if alignment.alignment_error:
            print(f"  alignment error: {alignment.alignment_error}")
        if not args.audio and sample.outputs:
            error = mean_start_error(alignment, sample.expected_words())
            print(
                "  words differ from expected"
                if error is None
                else f"  mean start-time difference from expected: {error * 1000:.0f} ms"
            )


if __name__ == "__main__":
    main()
