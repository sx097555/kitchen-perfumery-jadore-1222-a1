"""Kitchen perfumery entry: writes the recipe to /output/entry.txt."""

import os

# Three candidates compared: all-essential-oil (pear/melon/musk have no true
# EO, so unfaithful), a 9-note shortcut (incomplete heart), and this hybrid:
# fragrance oils where no true EO exists, EOs for citrus/cedar. 30 drops
# (~1.5 ml) in 8.5 ml alcohol = a ~15% eau de parfum in a 10 ml bottle.
RECIPE = """Golden Pear Bouquet - inspired by J'adore, not the original (10 ml spray)
Fruit, lily, orchid and musk have no true essential oil: use cosmetic-grade fragrance oils unless marked EO (1 ml samplers suffice).
Base: vanilla 3 drops, white musk 2, blackberry 1, cedarwood EO 1.
Heart: jasmine 3 drops, lily-of-the-valley 2, tuberose 2, rose 2, freesia 1, orchid 1, plum 1, violet 1.
Top: pear 2 drops, peach 2, mandarin EO 2, bergamot FCF (bergaptene-free) EO 2, melon 1, magnolia 1.
Plus 8.5 ml perfumer's alcohol (30 drops is about 1.5 ml, so roughly 15%).
Drip in the base and swirl, add the heart, then the top and alcohol; cap and shake 30 seconds. Label, date, and rest dark and cool for 14 days, shaking daily in week one; harsh after that, wait another week.
Patch-test one spray inside your elbow and wait 24 hours; stop if it itches or reddens, and keep it away from eyes."""
assert 1 <= len(RECIPE) <= 900


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    main()
