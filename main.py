"""A houseplant's one-line review of its caretaker.

Writes the review to /output/entry.txt and verifies it against the
bounty gate: 1-199 characters, a single line, not only whitespace.
"""

import os

REVIEW = (
    "Three stars: waters me like a guilty ex, apologizes to my leaves, "
    "and only remembers sunlight exists when I start leaning like a drunk."
)
LIMIT = 199
TARGET = "/output/entry.txt"


def validate(line):
    if not line.strip():
        raise ValueError("review is blank")
    if line != line.strip() or "\t" in line:
        raise ValueError("review must be one clean, unpadded line")
    if len(line.splitlines()) != 1:
        raise ValueError("review must stay on one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"review is {len(line)} chars; gate allows up to {LIMIT}")
    # Keep the plant's own evidence in the line: watering, leaves, light.
    # If a later edit drops one, the review stops sounding like a plant.
    for marker in ("waters me", "my leaves", "sunlight"):
        if marker not in line:
            raise ValueError(f"review lost its plant-voice marker: {marker!r}")
    if not line.endswith("."):
        raise ValueError("review should land with a final full stop")


def main():
    validate(REVIEW)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)

    with open(TARGET, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != REVIEW:
        raise ValueError("saved review differs from the intended line")
    validate(saved)
    print(saved)
    print(f"characters: {len(saved)}/{LIMIT}")


if __name__ == "__main__":
    main()
