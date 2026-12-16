#!/usr/bin/env python3
"""Shatter-Top Salted Caramel Toast: a 2 AM snack in one pan.

Three pantry staples only. Salted butter and brown sugar melt into a
quick caramel in the pan, one slice of bread drinks it up, and a short
rest sets the top into a thin shell that crackles over the soft,
buttery middle. No fourth ingredient hides anywhere: no extra salt,
no oil, no water.
"""

import os

ENTRY = (
    "Shatter-Top Salted Caramel Toast (4 minutes, one pan)\n"
    "Exactly 3 ingredients: 1) 1 thick slice white bread, "
    "2) 1 tablespoon salted butter, 3) 1 tablespoon brown sugar.\n"
    "Melt the butter in a small pan on medium-low. Sprinkle in the "
    "sugar; let it bubble into a glossy paste, about 1 minute. Lay "
    "the bread in it and press gently so every corner soaks. Cook "
    "90 seconds, until deep golden underneath, then flip and toast "
    "the plain side 30 seconds. Plate it caramel side up and wait "
    "1 full minute: the top sets into a thin shell that crackles "
    "like creme brulee over a soft, salty-sweet, buttery middle."
)

INGREDIENTS = ("white bread", "salted butter", "brown sugar")
LIMIT = 600


def check(text):
    if text != text.strip():
        raise SystemExit("no stray spaces around the recipe")
    if not text.isascii():
        raise SystemExit("plain ASCII keeps the recipe readable")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("the gate allows 1 to 600 characters")
    if "Exactly 3 ingredients:" not in text:
        raise SystemExit("the three-ingredient count must be explicit")
    for number, name in enumerate(INGREDIENTS, start=1):
        if f"{number})" not in text or name not in text:
            raise SystemExit(f"missing numbered ingredient: {name}")
    if "4)" in text:
        raise SystemExit("a fourth ingredient snuck in")
    for needed in ("medium-low", "90 seconds", "1 full minute",
                   "crackles"):
        if needed not in text:
            raise SystemExit(f"recipe is missing: {needed}")
    return text


def main():
    recipe = check(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as out:
        out.write(recipe + "\n")
    print(recipe)
    print("length:", len(recipe), "characters, exactly 3 ingredients")


if __name__ == "__main__":
    main()
