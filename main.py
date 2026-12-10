#!/usr/bin/env python3
"""Write a single short letter to /output/entry.txt.

The letter speaks to a friend after their first crypto mistake:
one honest lesson, real encouragement, kept under 700 characters.
"""

import os


LINES = [
    "I know how that feels — I've been the person refreshing a dead chart at 3 a.m., doing the sums as if the numbers would change.",
    "My first mistake cost me a month's savings and a lot of sleep, and the one lesson worth keeping was this: if you can't explain why you bought it in one plain sentence, don't buy it.",
    "Hype isn't a reason.",
    "Your cousin's friend swearing by a coin is not a reason.",
    "Now I write the sentence down before I buy, and if I can't, I close the app.",
    "You learned that now, cheaply, while you're still young enough for it to be a story instead of a scar.",
    "That money is gone.",
    "You're still here, and wiser than yesterday.",
    "That is the trade that actually matters.",
]


def main():
    text = " ".join(LINES)
    assert 1 <= len(text) <= 700, f"entry is {len(text)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
