"""Write the one-line excuse for being late to work to entry.txt.

The line was chosen by a pairwise tournament against the judge brief:
a straight-faced excuse, a premise the field is unlikely to use, and a
final clause that is one sharp reversal (birthday cake -> pancake).
"""

import os

LINE = (
    "The lift was shut at 8:05 for a smell investigation, so I carried "
    "my birthday cake up 11 floors, and the cake is now a pancake."
)


def main() -> None:
    # Gate: the entry must be 1-159 characters of UTF-8 text.
    count = len(LINE)
    assert 1 <= count <= 159, f"entry is {count} characters, must be 1-159"
    print(f"entry: {count} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
