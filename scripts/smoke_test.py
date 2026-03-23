"""Basic smoke test for local tutor pipeline.

Run:
    python scripts/smoke_test.py
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from ai_tutor_core import AITutorCore


def main() -> None:
    core = AITutorCore()
    samples = [
        ("What is photosynthesis?", "en"),
        ("ஒளிச்சேர்க்கை என்றால் என்ன?", "ta"),
    ]

    for q, lang in samples:
        result = core.ask(q, lang=lang, use_tts=False, use_cloud=False)
        print("-" * 60)
        print(f"Q ({lang}): {q}")
        print(f"Mode: {result['mode']}")
        print(f"A: {result['answer']}")


if __name__ == "__main__":
    main()
