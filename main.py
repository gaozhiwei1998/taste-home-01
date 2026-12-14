"""Entry for make.fun: Taste of Home, One Line One Trick.

Writes the recipe line to /output/entry.txt (gate: 200 characters).

Why this line: tomato and egg is the home dish half of China grew
up on, and the trick is real — tomatoes fried down to jam before
the egg goes in, plus the pinch of sugar nobody writes in recipes.
The last clause is the emotional payload: home is not a flavour,
it is being called in from the yard while the pan is still loud.
One dish, one trick, one memory, inside a single line.
"""
import os

LINE = "Mum's tomato egg noodles: fry the tomatoes until they collapse into jam, then add the egg last and a pinch of sugar — that's the taste of being called in from the yard."
# Gate from the competition rules: entry.txt, 1-200 characters.
GATE = 200


def write_entry(line, out_dir):
    """Validate length and write the single line out."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    return target


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
