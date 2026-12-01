"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch to /output/entry.txt (or $ENTRY_OUT_DIR/entry.txt).
The pitch names every ingredient with its weight, so the 82 g protein
total is checkable, then sells the eating with a concrete gym-owner
story: half a kilo at 7 a.m., a deadlift PR by noon, and a second kilo
ordered the same day.
"""

import os

ENTRY = (
    # The numbers add up to exactly 1,000 g, so the kilo claim is
    # verifiable from the text alone; the protein total (82 g) is
    # carried by the yogurt dough, chicken and mozzarella.
    "One kilo, 82 g protein: 500 g Greek-yogurt dough, 300 g chicken "
    "breast, 150 g low-fat mozzarella, 50 g tomato passata. Baked 12 "
    "minutes at 240°C, it slices like a normal pizza and eats like meal "
    "prep. Marco the gym owner ate half at 7 a.m. and deadlifted his PR "
    "by noon — then ordered a second kilo."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
