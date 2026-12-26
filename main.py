#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Mix 200g flour:240ml buttermilk, 2tsp baking powder, \u00bdtsp soda, "
    "25g sugar, 3g salt, 1 yolk, 30g melted butter; rest 10min, fold stiff "
    "white for lift, fry med-low till bubbles pop+rim set, flip 1min."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
