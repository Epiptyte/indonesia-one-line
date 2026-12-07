"""Indonesia in One Line — the Padang line.

Writes one line (220 chars) promoting Indonesia to output/entry.txt.
The line is a three-beat mini-story: a waiter stacks twelve dishes on
your table before you say a word, you pay only for the ones you touch,
and the bill still beats the sandwich in your fridge at home.
"""

import os

LINE = "In Padang, Indonesia, the waiter stacks twelve dishes on your table before you say a word — you pay only for the ones you touch, so you touch them all, and the bill is still less than the sandwich in your fridge at home."


def main():
    assert 1 <= len(LINE) <= 280, "line must be 1-280 chars"
    assert len(LINE) == 220, "line length changed"
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
