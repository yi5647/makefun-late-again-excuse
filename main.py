"""Late again: the one-line excuse.

Writes the excuse to /output/entry.txt, at most 160
characters. The alarm clock is treated as a negotiating
partner, so the lateness reads as a failed deal, not laziness.
Revised: both sides lose, which keeps the excuse sympathetic.
"""
import os

ENTRY = (
    "Sorry, my alarm and I had a disagreement: it rang at "
    "seven, I negotiated snooze, and somehow we both lost "
    "track of the meeting."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
