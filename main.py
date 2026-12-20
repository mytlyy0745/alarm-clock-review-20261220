"""Funniest One-Line Alarm Clock Review — judged-artifact entry.

Writes the one-line review to /output/entry.txt (falling back to
./entry.txt when /output is not writable) and prints it.
Standard library only.
"""

import os

ENTRY_TEXT = (
    "★☆☆☆☆ 6:30 shriek: flawless. Glow: interrogation lamp. "
    "Snooze: decorative. It doesn't wake me — it evicts me "
    "daily, deposit kept."
)


def main() -> None:
    text = ENTRY_TEXT + "\n"
    assert 1 <= len(text) <= 140, f"entry.txt must be 1-140 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
