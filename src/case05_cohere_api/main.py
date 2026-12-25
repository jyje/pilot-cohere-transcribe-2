"""Case 05: the hosted Cohere API from the blog post. Needs CO_API_KEY and uploads the audio."""

import os

import httpx

from pilot_kit.cli import parser, selected
from pilot_kit.model import DEFAULT_MODEL, MODELS

URL = "https://api.cohere.com/v2/audio/transcriptions"
MAX_BYTES = 25 * 1024 * 1024  # documented limit per request


def build_fields(language: str | None, model: str = DEFAULT_MODEL) -> dict:
    """The language field is required by the API: 'auto' asks for detection."""
    return {
        "model": model,
        "language": language or "auto",
        "response_format": "verbose_json",
        "timestamp_granularities[]": "word",
    }


def main() -> None:
    args = parser(__doc__ or "").parse_args()
    key = os.getenv("CO_API_KEY")
    if not key:
        print("[SKIP] CO_API_KEY is not set. Local cases 01 to 04 need no key.")
        return
    with httpx.Client(timeout=120, headers={"Authorization": f"Bearer {key}"}) as client:
        for sample in selected(args):
            if sample.path.stat().st_size > MAX_BYTES:
                raise SystemExit(f"{sample.path} is larger than the 25 MB API limit")
            with sample.path.open("rb") as handle:
                response = client.post(
                    URL,
                    data=build_fields(sample.language, MODELS[args.model or "nano"]),
                    files={"file": (sample.path.name, handle)},
                )
            if response.is_error:
                raise SystemExit(f"HTTP {response.status_code}: {response.text[:500]}")
            body = response.json()
            print(f"\n[{sample.language}] {sample.sample_id}: {len(body.get('words', []))} words")
            print(f"  {body['text']}")


if __name__ == "__main__":
    main()
