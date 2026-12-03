"""One-Line Laugh-Off entry.

Writes a single funny line of text to /output/entry.txt.
The line is the whole entry: short enough to read in a breath,
whole enough to land on its own.
"""

import os

LINE = "I asked the hotel for a wake-up call and they sent a priest, a lawyer, and a man with a clipboard who just sighed."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
