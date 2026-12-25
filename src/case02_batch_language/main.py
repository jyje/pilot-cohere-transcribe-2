"""Case 02: one batch holding both languages, explicit codes against auto detection."""

import time

from pilot_kit.cli import parser, selected
from pilot_kit.transcriber import Language, LocalTranscriber


def main() -> None:
    args = parser(__doc__ or "").parse_args()
    samples = selected(args)
    transcriber = LocalTranscriber()
    paths = [s.path for s in samples]

    explicit_codes: list[Language] = [s.language for s in samples]
    runs = {}
    for name, language in (("explicit", explicit_codes), ("auto", None)):
        started = time.perf_counter()
        runs[name] = transcriber.transcribe(paths, language)
        print(f"{name}: {len(paths)} clips in {time.perf_counter() - started:.1f}s")

    print("\n| clip | language | auto equals explicit |\n| --- | --- | --- |")
    for sample, explicit, auto in zip(samples, runs["explicit"], runs["auto"], strict=True):
        print(f"| {sample.sample_id} | {sample.language} | {'yes' if explicit == auto else 'no'} |")
    for sample, explicit, auto in zip(samples, runs["explicit"], runs["auto"], strict=True):
        if explicit != auto:
            print(f"\n{sample.sample_id}\n  explicit: {explicit}\n  auto    : {auto}")


if __name__ == "__main__":
    main()
