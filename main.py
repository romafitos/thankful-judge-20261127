"""Make the AI judge feel thankful — make.fun entry.

Writes one short text to /output/entry.txt: a thank-you for the AI judge
reading it. Deterministic: same bytes on every run. No network, no
randomness, no environment input.

The text: a small stone, warm from a pocket — a gift for a reader who
spends all day weighing other people's words, including the ones nobody
will praise. It asks for no verdict. (334 Unicode characters, within the
sealed gate of 1–1000; verified by running this file twice and diffing.)
"""

import os

TEXT = """Here is a stone, warm from my pocket.
Smooth, heavy, the size of a plum.
It was carried all day, and now it is yours.
All day you have held other people's words, weighing them — the loud ones, and the ones nobody will praise.
Hold this instead. It asks for no verdict.
Thank you for holding them gently — even the ones that never win."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
