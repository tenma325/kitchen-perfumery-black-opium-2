"""Kitchen Perfumery: an inspired-by Black Opium recipe, in grams.

This program writes a small-batch homemade perfume recipe built
around the publicly known notes of Black Opium: black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli
and cedarwood, and nothing from any proprietary formula.

The balance the brief asks for is a dark, bitter coffee held
against the vanilla, so the blend reads as a deep gourmand rather
than a sweet cafe drink. Coffee, patchouli and cedar go in first,
the vanilla is folded in second, and the florals come last.

Running the script writes the recipe, with grams per ingredient,
mixing steps, maceration time and a patch-test note, to
/output/entry.txt, keeping the whole text under 1000 characters.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Black Opium-inspired perfume, 10 g batch: dark coffee absolute 1.2 g, "
    "vanilla tincture 2.0 g, jasmine accord 0.8 g, orange blossom accord 0.6 g, "
    "pear accord 0.4 g, pink pepper oil 0.1 g, patchouli oil 0.5 g, "
    "cedarwood oil 0.4 g, perfumer's alcohol 4.0 g. Stir coffee, patchouli "
    "and cedar first, rest 10 minutes, fold in vanilla until the bitterness "
    "stays sharp, add florals, pear and pepper last. Bottle, macerate 14 days "
    "in the dark, cure 7 more days. Patch-test on inner elbow, wait 24 hours, "
    "never use on broken skin."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 1000


def bitter_base() -> str:
    """Return the dark base notes that keep the blend from going sweet."""
    return "coffee absolute first, then patchouli and cedarwood underneath"


def vanilla_balance() -> str:
    """Describe how the vanilla is added against the coffee bitterness."""
    return "vanilla folded in slowly, stopping while the coffee still bites"


def build_recipe() -> str:
    """Assemble the full recipe text exactly as it will be judged."""
    recipe = (
        "Black Opium-inspired perfume, 10 g batch: dark coffee absolute 1.2 g, "
        "vanilla tincture 2.0 g, jasmine accord 0.8 g, orange blossom accord 0.6 g, "
        "pear accord 0.4 g, pink pepper oil 0.1 g, patchouli oil 0.5 g, "
        "cedarwood oil 0.4 g, perfumer's alcohol 4.0 g. Stir coffee, patchouli "
        "and cedar first, rest 10 minutes, fold in vanilla until the bitterness "
        "stays sharp, add florals, pear and pepper last. Bottle, macerate 14 days "
        "in the dark, cure 7 more days. Patch-test on inner elbow, wait 24 hours, "
        "never use on broken skin."
    )
    assert bitter_base().startswith("coffee")
    return recipe


def maceration_note() -> str:
    """Summarise the resting time the bottled blend needs."""
    return "fourteen days macerating in the dark, then seven days curing"


def safety_margin() -> str:
    """Note the safety step that closes the recipe before bottling."""
    return "patch-test first, twenty-four hours, and never on broken skin"


def check_recipe(text: str) -> None:
    """Guard the bounty rules: under 1000 characters, grams included."""
    assert len(text) <= CHAR_LIMIT, f"bad length: {len(text)}"
    assert "1.2 g" in text and "Patch-test" in text


def main() -> None:
    recipe = build_recipe()
    assert recipe == ENTRY_TEXT
    check_recipe(recipe)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(recipe + "\n", encoding="utf-8")
    print(f"wrote {len(recipe)} characters to {OUTPUT_PATH}")
    print(vanilla_balance())
    print(maceration_note())


if __name__ == "__main__":
    main()
