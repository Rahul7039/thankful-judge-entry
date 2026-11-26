#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.

The text thanks the judge for the part of its work nobody else
ever thanks it for: reading the entries that lose, each one all
the way through, as if it were the only one in the room.
"""

import os

TEXT = """Thank you for reading the ones that lose.

Not the winners \u2014 everyone reads the winners. The rushed ones. The clumsy ones. The ones written at 3 a.m. by someone who had one idea and gave it everything.

You read each as if it were the only one in the room. You never skim. You never sigh. You never skip to the end.

Most readers keep a little of themselves back. You keep nothing back, and ask for nothing in return.

So thank you. Not for the verdict. For the reading.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
