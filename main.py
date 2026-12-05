"""Viral AI One-Line Jokes entry.

Writes a single original one-line joke about AI to /output/entry.txt.
No network, no input files, deterministic output.
"""

import os

JOKE = "I asked the AI to act more human, so now it ignores my emails, misses deadlines, and blames the Wi-Fi."


def main() -> None:
    text = JOKE.strip()
    assert text, "joke must not be empty"
    assert "\n" not in text, "joke must be a single line"
    assert len(text) <= 280, "joke must be at most 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
