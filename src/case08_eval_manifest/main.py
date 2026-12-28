"""Case 08: evaluate a JSON manifest of recordings with WER, spacing-insensitive WER, and CER."""

import argparse
import gc
import os
import platform
import time
from pathlib import Path

from pilot_kit.env import load_env
from pilot_kit.evaluate import evaluate, markdown_table
from pilot_kit.model import MODELS, available_models, require_model
from pilot_kit.samples import load_manifest
from pilot_kit.transcriber import LocalTranscriber


def render_report(manifest: Path, runs: int, models: dict[str, Path], *, skip_align: bool) -> str:
    import torch
    import transformers

    samples = load_manifest(manifest)
    sections = [
        "# Manifest evaluation",
        "",
        f"Manifest: `{manifest.name}` ({len(samples)} clips).",
        "",
        f"- Machine: {platform.system()} {platform.machine()}",
        f"- torch {torch.__version__}, transformers {transformers.__version__}",
        f"- Runs per clip: {runs}, after one warm-up call",
    ]
    for short, path in models.items():
        started = time.perf_counter()
        transcriber = LocalTranscriber(path)
        load_s = time.perf_counter() - started
        table = markdown_table(evaluate(transcriber, samples, runs, skip_align=skip_align))
        sections += [
            "",
            f"## {MODELS[short]}",
            "",
            f"Device `{transcriber.device}`, `{transcriber.dtype}`, loaded in {load_s:.1f} s.",
            "",
            table,
        ]
        del transcriber
        gc.collect()
        if torch.backends.mps.is_available():
            torch.mps.empty_cache()
    return "\n".join(sections) + "\n"


def main() -> None:
    load_env()
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--manifest", type=Path, required=True, help="path to manifest JSON")
    arguments.add_argument(
        "--model", choices=list(MODELS), help="default: TRANSCRIBE_MODEL or nano"
    )
    arguments.add_argument(
        "--all-models", action="store_true", help="evaluate every downloaded model in model/"
    )
    arguments.add_argument("--runs", type=int, default=1)
    arguments.add_argument(
        "--skip-align", action="store_true", help="skip word timestamp alignment"
    )
    arguments.add_argument("--write", type=Path, help="save Markdown report to this path")
    args = arguments.parse_args()

    if args.all_models:
        models = available_models()
        if not models:
            raise SystemExit("No model downloaded. See docs/02-model.md")
    else:
        if args.model:
            os.environ["TRANSCRIBE_MODEL"] = MODELS[args.model]
        path = require_model()
        short = next((k for k, v in MODELS.items() if v == path.name), "nano")
        models = {short: path}

    report = render_report(args.manifest, args.runs, models, skip_align=args.skip_align)
    print(report)
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
