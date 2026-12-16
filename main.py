import os

ENTRY = """2 AM Crispy Gyoza with Soy-Vinegar Dip
Ingredients: 8 frozen gyoza, 2 teaspoons soy sauce, 1 teaspoon rice vinegar.
1. Air-fry the gyoza straight from the freezer at 200°C (400°F) for 8 minutes, shaking the basket halfway, until deep golden and crisp. No thawing, no pan.
2. Stir the soy sauce and vinegar in a small bowl; that 2-to-1 dip is the whole sauce.
3. Eat from the basket while still crackling, dipping each one deep.
Hot, juicy dumplings, crisp edges, salty-sour dip: the savoury hit 2 AM asks for, in 10 minutes, one basket and one bowl to wash.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
