#!/usr/bin/env python3
"""Write a short inspired-by home perfume recipe to entry.txt.

The recipe is an original approximation built from publicly listed
scent notes; it is not the commercial formula.  Standard library only.
"""

import os
from pathlib import Path


# One string per printed line keeps the 1,000-character budget easy to
# audit while the recipe is being revised.
RECIPE_LINES = (
    "Rouge-at-Home (inspired-by, not original) - 10ml EDP",
    "Buy (perfumery supplier): Iso E Super, Hedione, ambroxan, ethyl "
    "maltol, safranal 1%, jasmine 10%, fir balsam, cedarwood, "
    "oakmoss 10%, perfumer's alcohol; pipettes, 10ml sprayer.",
    "Pre-dilute ambroxan/ethyl maltol to 10% (1g + 9ml alcohol each).",
    "Concentrate 2.00ml: Iso E Super (amberwood) .70, ambroxan 10% "
    "(ambergris) .50, Hedione (airy jasmine) .40, jasmine 10% .15, "
    "ethyl maltol 10% (burnt sugar) .10, fir balsam .05, cedarwood "
    ".04, safranal 1% .03, oakmoss 10% .03.",
    "No safranal? Steep 10 saffron threads/5ml alcohol 1wk; use "
    ".10ml, cut Hedione to .33.",
    "Blend base-first (oakmoss/fir/cedar/sugar/ambroxan), then Iso "
    "E+Hedione, jasmine+saffron last. Rest 24h; add 8ml alcohol "
    "(10ml, ~20% concentrate), shake.",
    "Macerate cool/dark 2-4wks, shake daily wk1; chill/filter if "
    "cloudy. Wear 1-2 sprays pulse/clothes, don't rub. Patch-test "
    "(oakmoss/jasmine allergens); avoid eyes/broken skin. Store "
    "upright cool/dark; rounder, sweeter, longer from wk2.",
)

MAX_CHARACTERS = 1000


def recipe_text() -> str:
    """Return the complete entry, ending with exactly one newline."""
    return "\n".join(RECIPE_LINES) + "\n"


def output_directory() -> Path:
    """Use the grader's output directory, else sit beside this script."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    text = recipe_text()
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"recipe is {len(text)} characters; cap is {MAX_CHARACTERS}"
        )
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
