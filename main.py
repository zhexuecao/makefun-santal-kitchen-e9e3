"""Write the beginner sandalwood perfume recipe to the entry file."""

import os

RECIPE = """Sandalwood at the Kitchen Table (100 g batch, inspired by Santal 33's notes)
Weigh into a clean glass bottle: perfumer's alcohol 80 g, sandalwood oil 6 g, cedarwood oil 4 g, cardamom oil 3 g, cypriol (papyrus-like) oil 2 g, leather accord 2 g, ambroxan 10% in alcohol 2 g, violet leaf absolute 1 g. For the iris note, stir in a pea-sized smear of iris butter and count it inside the sandalwood's 6 g.
Cap and shake 1 minute. Macerate 14 days in a dark cupboard, shaking daily; the cardamom sparkle settles into the dry sandalwood-leather base. Rest 3 more days, then decant into a spray bottle, leaving any sediment behind.
Wear: 2 sprays on skin or shirt; expect dry sandalwood first, soft leather after an hour. Too sharp? Add 5 g alcohol and rest a week.
Safety: patch-test on your inner arm and wait 24 hours before wearing; stop if it itches or reddens. Keep away from flame (alcohol), eyes, children and pets. Homemade, not the original perfume."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
