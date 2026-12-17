"""Write a short vanilla-coffee room-scent recipe to /output/entry.txt."""

import os

RECIPE = """Amber Counter Room Scent

You need: 500 ml water; 30 g cracked coffee beans; 1 split, scraped vanilla pod (3 g); 12 g dark brown sugar; 8 g cocoa nibs; 6 g skimmed milk powder; 4 g dried orange peel; 2 crushed cardamom pods; 0.5 g salt.

Method:
1. Toast beans, cocoa, milk powder dry on medium heat 90 seconds, stirring, until nutty.
2. Add water, sugar, peel, cardamom, salt; simmer uncovered 85-90 C, 18 minutes, no hard boil.
3. Off heat add vanilla; cover 5 minutes, uncover where you sit. Add 100 ml hot water hourly, 5 g beans after 2 hours; discard after a day.

Scent: espresso softened by vanilla cream and toasted-milk caramel, lifted by orange-cardamom, dark cocoa finish: a hotel lounge by a pastry counter. Room only: never on skin or drunk; never leave simmering unattended.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
