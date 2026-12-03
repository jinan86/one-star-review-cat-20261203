"""One-star review, written by the cat.

Writes the cat's review of its owner's work-from-home setup to
/output/entry.txt. Deterministic: no network, no clock, no randomness.

The review is built from three grievances, one per clause, joined in
order: the stolen chair, the occupied keyboard, and the forgotten dinner.
"""

import os

# Three clauses of the cat's complaint, in reading order.
OPENING = "One star: the chair is warm but never mine,"
MIDDLE = "the keyboard is my bed now,"
CLOSING = "and room service forgot dinner again."

ENTRY = " ".join((OPENING, MIDDLE, CLOSING))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
