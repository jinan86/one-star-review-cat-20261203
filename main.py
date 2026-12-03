"""One-Star Review, Written by the Cat.

Writes a single one-star review of the owner's work-from-home setup,
in the voice of the house cat, to /output/entry.txt.

Deterministic: no network, no clock, no randomness — the same review
every run.
"""

import os

REVIEW = (
    "One star: the chair is warm but never mine, the keyboard is my "
    "bed now, and room service forgot dinner again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
