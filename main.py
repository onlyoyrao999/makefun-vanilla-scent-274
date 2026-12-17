#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to /output/entry.txt."""
import os

RECIPE = """Velvet Espresso Room Scent

You need: 500 ml water, 3 tbsp coarsely ground dark-roast coffee, 1 split vanilla pod (or 2 tsp vanilla extract), 1 tbsp cocoa powder, 1 tsp ground cinnamon, 2 tbsp brown sugar, 1 strip orange peel, and a pinch of salt.

1. Put everything except the vanilla extract, if using, in a small pan.
2. Warm on the lowest heat until steaming, never boiling, about 10 minutes.
3. Simmer gently 20 minutes, topping up with hot water if it drops by a third.
4. Stir in vanilla extract off the heat. Leave uncovered near a doorway, or pour into a heatproof bowl.

Scent: warm espresso softened by creamy vanilla, cocoa and cinnamon, with a bright orange lift, like a quiet luxury cafe after hours. Room scent only; never apply to skin. Reheat once to refresh, then discard.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
