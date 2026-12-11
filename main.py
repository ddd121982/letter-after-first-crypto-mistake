"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short letter, 1 to 700 characters: one honest lesson and real
encouragement for a friend after their first crypto mistake. The lesson:
the mistake was not buying, it was buying more than you could afford to
lose — and a lesson only costs once if you let it. The letter ends with
a steady hand: take a breath, you are wiser now, and one day you will
laugh about this.
"""

import os

MESSAGE = (
    "Dear friend,\n\n"
    "I know how it feels — I bought my first coin at the top too, and "
    "watched it fall the same week. Here is the one thing I wish someone "
    "had told me then: the mistake was not buying, it was buying more "
    "than I could afford to lose. The money is gone, but the lesson is "
    "yours to keep, and it only costs once if you let it. You are not "
    "stupid for trying — you are early, and now you are wiser. Take a "
    "breath. We will laugh about this one day.\n\n"
    "— A friend who has been there"
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-700 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 700:
        raise ValueError(f"message must be 1-700 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
