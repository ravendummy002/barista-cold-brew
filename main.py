"""Write one short cold brew concentrate recipe to entry.txt."""

import os
import sys

RECIPE = (
    "Whisk 87g coarse-as-beach-sand coffee into 696g cool water, "
    "lid, 14h fridge; paper-filter slowly, never squeeze grounds; "
    "serve 1 part concentrate to 2 parts water or milk."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
