"""Sweet Iris Praline: a 20 g kitchen-table perfume.

An original inspired-by blend built only from La Vie Est Belle's public
notes. The angle is sweetness first: praline leads the base, iris keeps
it powdery rather than syrupy, and every amount is a round tenth of a
gram so a basic 0.1 g kitchen scale can weigh it without guessing.
"""

import os

RECIPE = (
    "Sweet Iris Praline - inspired by La Vie Est Belle (original, public "
    "notes only), 20g.\n"
    "Top: blackcurrant oil 0.4g, pear oil 0.4g. Heart: iris accord 0.6g, "
    "jasmine oil 0.5g, orange blossom oil 0.3g. Base: praline accord "
    "0.7g, vanilla oil 0.5g, patchouli oil 0.2g, tonka bean oil 0.4g. "
    "Perfumer's alcohol 16.0g. Total 20.0g.\n"
    "1) Tare a clean amber bottle on a 0.1g scale and label it with the "
    "date. Add base, then heart, then top oils. 2) Pour in the alcohol, "
    "cap, and shake 30 seconds "
    "until clear. 3) Rest in a dark cupboard 14 days, shaking gently "
    "daily; smell on paper at day 7 and day 14. 4) Rest 2 more days, "
    "then spray.\n"
    "Patch test: dab a little on your inner elbow, wait 24 hours, and "
    "do not use it if it irritates."
)

GRAMS = [0.4, 0.4, 0.6, 0.5, 0.3, 0.7, 0.5, 0.2, 0.4, 16.0]
NOTES = [
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka bean",
]


def check(text):
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if abs(sum(GRAMS) - 20.0) > 1e-9:
        raise ValueError("ingredient grams do not add up to 20.0g")
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing public notes: {missing}")
    if "patch test" not in lowered.splitlines()[-1]:
        raise ValueError("entry must end with the patch-test note")
    text.encode("utf-8")
    return text


def main():
    entry = check(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
