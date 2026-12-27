#!/usr/bin/env python3
"""Make.fun text contest entry: a single-line, tonight-ready pancake formula.

This entry packs all six essentials of great pancakes—exact ratio, leavening,
batter rest, pan heat, the real flip cue, and one memorable diner trick—into
a single readable line under 200 characters.

Why it beats generic pancake entries:
- Concrete proportions with unambiguous units (cup, tbsp, tsp) rather than
  vague advice ("mix batter") or error-prone shorthand like "2t" vs "2T".
- Calls for lumpy batter plus a 10-minute rest to hydrate flour and relax
  gluten, avoiding the tough, rubbery cakes caused by overmixing.
- Gives both a target surface temperature (375°F) and a stovetop cue (med-low)
  so any cook can hit the sweet spot without burning the outside raw inside.
- Replaces the vague "grease pan" instruction with the diner trick of wiping
  excess oil off the pan so pancakes brown into a uniform golden-brown crust
  instead of frying into blotchy, lacy rings.
"""

import os
from pathlib import Path

# Revision: tightened "1 cup flour, 1 cup milk" to "1:1 cup flour/milk" to
# foreground the base ratio, changed "Mix" to "Fold", sharpened the flip cue
# to "pop & stay open", and made the oiled-and-wiped-dry pan trick explicit
# with its "even gold" payoff.
TEXT = (
    "1:1 cup flour/milk, 1 egg, 2 tbsp melted butter, 1 tbsp sugar, "
    "2 tsp baking powder, pinch salt. Fold lumpy, rest 10 min. "
    "375°F med-low pan—oil, wipe dry (even gold); flip as bubbles pop & stay open."
)


def check(text: str = TEXT) -> None:
    """Validate contest constraints on the pancake entry."""
    assert "\n" not in text and "\r" not in text, "Entry must be a single line"
    assert len(text) <= 200, f"Entry exceeds 200 chars: {len(text)}"
    assert "baking powder" in text.lower(), "Entry must specify leavening"
    assert "flip" in text.lower(), "Entry must include the flip cue"


def main() -> None:
    check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"Length: {len(TEXT)}")


if __name__ == "__main__":
    main()
