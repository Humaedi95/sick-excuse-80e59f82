#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single-line excuse (1-160 characters) to /output/entry.txt.
"""

from pathlib import Path

# The whole entry: one absurd mishap, escalating to a clean punchline.
# The specific "four minutes" lands harder than a vague "really fast" —
# it makes HR's enthusiasm feel measured, official, and deeply personal.
EXCUSE = (
    "I can't come in — my cat walked across my laptop, emailed my "
    "resignation, and HR accepted it in four minutes, a new company record."
)


def main() -> None:
    """Write the excuse as a single line to the output file."""
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} characters"

    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not be able to write to /output; fall back nearby.
        output_path = Path(__file__).resolve().parent / "output" / "entry.txt"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(EXCUSE + "\n", encoding="utf-8")

    print(EXCUSE)


if __name__ == "__main__":
    main()
