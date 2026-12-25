"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt."""

import os

# (ingredient, grams) for one 100 g batch. Sandalwood leads, iris gives the
# powder, leather stays a dry shadow, cardamom only lifts the opening.
INGREDIENTS = [
    ("Perfumer's alcohol", 81.5),
    ("Sandalwood oil", 7.0),
    ("Cedarwood oil", 3.0),
    ("Ambroxan, 10% in alcohol", 3.0),
    ("Leather accord", 1.5),
    ("Iris butter (orris)", 1.5),
    ("Papyrus (cypriol) oil", 1.0),
    ("Violet leaf absolute, 10% in alcohol", 1.0),
    ("Cardamom oil", 0.5),
]

NOTES = ["sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar"]


def build_recipe():
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, total
    lines = [
        "Santal 33 at the Kitchen Table (beginner, 100 g batch)",
        "Need: 0.01 g scale, clean 150 ml glass bottle, funnel.",
        "",
        "Weigh into the bottle:",
    ]
    lines += [f"- {name}: {grams:.1f} g" for name, grams in INGREDIENTS]
    lines += [
        f"Total: {total:.1f} g. Sandalwood leads, iris powders it, "
        "leather shadows it, cardamom lifts the opening.",
        "",
        "1. Add all but the alcohol; swirl 1 minute to melt the iris.",
        "2. Add the alcohol, cap, shake 30 seconds.",
        "3. Macerate 14 days in a dark cupboard; shake 10 seconds daily "
        "in week one.",
        "4. Cure 7 more days untouched (3 weeks total), then bottle and "
        "label it. Harsh before then - wait, don't add oil.",
        "",
        "Patch-test warning: spray your inner elbow once, wait 24 hours, "
        "wear it only with no itching, redness or burning. Keep from "
        "flames and eyes; do not swallow. Any reaction: wash off, stop.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
