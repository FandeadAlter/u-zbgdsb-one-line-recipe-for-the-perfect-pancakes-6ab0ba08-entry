#!/usr/bin/env python3
"""
Nut-Brown Butter Pancakes — a one-line recipe for the perfect pancakes.

The whole recipe must fit on a single line of at most 200 characters, so
every word has to earn its place. The choices packed into that line:

* The brown-butter trick comes first, because it is the whole point of
  this entry: 2 tablespoons of butter, cooked just until the milk solids
  toast to amber and smell nutty, gives a plain pancake a deep, hazelnut-like
  flavour for almost no extra effort. It replaces the usual melted
  butter/oil in the batter, so it adds flavour without adding an
  ingredient — ideal when characters are scarce.
* The ratio is the classic, forgiving 1:1 base — 1 cup flour to 1 cup
  milk — which pours thickly but still spreads in the pan. One egg binds
  and enriches without making the crumb custardy or rubbery.
* Leavening is 2 teaspoons of baking powder: a generous but not soapy
  amount for a cup of flour, and it works on its own (no buttermilk or
  soda needed), keeping the shopping list to pantry staples. A pinch of
  salt sharpens every other flavour, especially the brown butter.
* Resting the batter 10 minutes lets the flour hydrate and the baking
  powder start working, so the pancakes rise taller and cook more evenly
  instead of spreading thin. It also relaxes any gluten formed while
  stirring, keeping them tender.
* Medium-low heat is the quiet secret: pancakes scorch on the outside
  long before the middle sets on a hot pan. Gentler heat gives the
  leavening time to lift and the centre time to cook through.
* The flip cue — "flip when popped bubbles stay open" — is the most
  reliable doneness signal there is. Early bubbles fill back in with wet
  batter; once the holes stay open and the edges look set, the underside
  is golden and the pancake is ready to turn, exactly once.

Output contract (harness program/v1, no network):
write the recipe as one single line, with no trailing newline, to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (default ``/output``), creating parent directories
as needed, and set the file mode explicitly to 0o644.
"""

import os

# The recipe itself: exactly 195 characters, one line, no trailing newline.
RECIPE = (
    "Brown 2 tbsp butter until nutty, stir it into 1 cup flour, 1 cup milk, "
    "1 egg, 2 tsp baking powder and a pinch of salt, rest 10 min, then cook "
    "on medium-low and flip when popped bubbles stay open."
)

MAX_LENGTH = 200


def validate(recipe: str) -> None:
    """Enforce the competition rules before anything is written.

    The entry must be a single line (no newline or carriage-return
    characters anywhere) and at most 200 characters long. Failing loudly
    here is better than silently submitting an invalid entry.
    """
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must be a single line (no newline characters)")
    if len(recipe) > MAX_LENGTH:
        raise ValueError(
            f"recipe is {len(recipe)} characters; limit is {MAX_LENGTH}"
        )
    if not recipe.strip():
        raise ValueError("recipe must not be empty")


def main() -> None:
    validate(RECIPE)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Write exactly the recipe bytes: UTF-8, no trailing newline added.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

    # Explicit mode so the harness/grader can always read the entry,
    # regardless of the process umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
