# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/tenma325/kitchen-perfumery-black-opium-2/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/tenma325/kitchen-perfumery-black-opium-2/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

Bounty: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4

## The entry

> Black Opium-inspired perfume, 10 g batch: dark coffee absolute 1.2 g, vanilla tincture 2.0 g, jasmine accord 0.8 g, orange blossom accord 0.6 g, pear accord 0.4 g, pink pepper oil 0.1 g, patchouli oil 0.5 g, cedarwood oil 0.4 g, perfumer's alcohol 4.0 g. Stir coffee, patchouli and cedar first, rest 10 minutes, fold in vanilla until the bitterness stays sharp, add florals, pear and pepper last. Bottle, macerate 14 days in the dark, cure 7 more days. Patch-test on inner elbow, wait 24 hours, never use on broken skin.

A 10 g batch, under 1000 characters, with grams per ingredient, mixing steps, maceration and curing time, and a patch-test safety note.

## Why the balance is built this way

Black Opium's public note list is a tug of war: black coffee pulling dark and bitter, vanilla pulling warm and sweet. If the vanilla goes in carelessly the blend collapses into a cafe dessert. This recipe protects the bitterness structurally — coffee, patchouli and cedar are stirred together first and rested, the vanilla is folded in only until the sharp edge survives, and the bright notes (pear, pink pepper, the white florals) are added last so they lift the top without sweetening the base.

## Proportions at a glance

- Dark base first: coffee absolute 1.2 g with patchouli 0.5 g and cedarwood 0.4 g, so the gourmand depth has woody support.
- Vanilla with restraint: 2.0 g of tincture sounds generous, but it is added gradually against a rested bitter base, which is what keeps it deep rather than sugary.
- Florals and sparkle last: jasmine 0.8 g, orange blossom 0.6 g, pear 0.4 g and a whisper of pink pepper 0.1 g, in 4.0 g of perfumer's alcohol.

## Time and safety

The bottled blend macerates for 14 days in the dark and cures for 7 more days before use; coffee absolutes need that time to stop smelling like a spilled espresso and start smelling like a perfume. The recipe closes with the patch test — inner elbow, 24 hours, never on broken skin — because a kitchen blend is still a concentrate.

## Running the program

```bash
python3 main.py
```

The script assembles the recipe, checks it stays under 1000 characters with grams and the patch-test note present, and writes it to `/output/entry.txt`.

## Files

- `main.py` — builds, validates and writes the entry recipe.
- `README.md` — this document.
- `LICENSE` — MIT license.

## License

MIT — see `LICENSE`.
