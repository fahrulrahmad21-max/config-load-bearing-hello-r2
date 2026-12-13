"""Write the one-line config excuse entry to /output/entry.txt."""

import os

OPENING = "The 400-line config is load-bearing: "
MIDDLE = "remove one line and Hello World "
TURN = "achieves sentience, files for overtime, "
CLOSING = "and starts answering support tickets."

EXPECTED_LENGTH = 146


def build_entry() -> str:
    """Assemble the entry line from its named parts."""
    return OPENING + MIDDLE + TURN + CLOSING


def main() -> None:
    text = build_entry()
    assert len(text) == EXPECTED_LENGTH, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
