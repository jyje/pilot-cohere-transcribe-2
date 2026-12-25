"""Small helpers shared by the case scripts."""

import argparse
import os
from pathlib import Path

from pilot_kit.env import load_env
from pilot_kit.model import MODELS, require_model
from pilot_kit.samples import SAMPLE_SETS, Sample, load_set


def parser(description: str) -> argparse.ArgumentParser:
    load_env()
    result = argparse.ArgumentParser(description=description)
    result.add_argument("--model", choices=list(MODELS), help="default: TRANSCRIBE_MODEL or nano")
    result.add_argument(
        "--samples",
        choices=SAMPLE_SETS,
        default="model",
        help="clips to use: model (from the model repo), fleurs (public, in src/samples), or all",
    )
    result.add_argument("--audio", type=Path, help="your own audio file instead of the samples")
    result.add_argument("--language", help="language code for --audio, for example en or ko")
    return result


def selected(args: argparse.Namespace) -> list[Sample]:
    """Your file if --audio is given, otherwise the English then Korean sample clips of --samples.

    Also applies --model, so call this before loading the model.
    """
    if args.model:
        os.environ["TRANSCRIBE_MODEL"] = MODELS[args.model]
    if args.audio is None:
        return load_set(args.samples, require_model())
    if not args.audio.is_file():
        raise SystemExit(f"No such audio file: {args.audio}")
    return [Sample(args.audio.stem, args.language, args.audio, 0.0, "", {})]
