# Nut-Brown Butter Pancakes

[![make.fun badge](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=make.fun&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/FandeadAlter/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08-entry/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=make.fun&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/FandeadAlter/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08-entry/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=make.fun&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

A one-line recipe for the perfect pancakes, in 195 characters:

> Brown 2 tbsp butter until nutty, stir it into 1 cup flour, 1 cup milk, 1 egg, 2 tsp baking powder and a pinch of salt, rest 10 min, then cook on medium-low and flip when popped bubbles stay open.

The trick is browning the butter first: toasting its milk solids adds a deep, nutty, hazelnut-like flavour without adding an ingredient. The batter keeps the classic forgiving ratio of 1 cup flour to 1 cup milk with one egg, leavened by 2 teaspoons of baking powder and sharpened with a pinch of salt. A 10-minute rest lets the flour hydrate and the leavening start working, so the pancakes rise taller and stay tender. Medium-low heat gives the centre time to cook through before the outside scorches, and the flip cue is the most reliable one there is: turn the pancake when the popped bubbles stay open instead of filling back in with wet batter.

## Run it

```sh
python3 main.py
```

This writes the recipe as a single line (no trailing newline) to `entry.txt` inside the directory named by the `OUTPUT_DIR` environment variable (default `/output`), creating parent directories as needed and setting the file mode to `644`. For example:

```sh
OUTPUT_DIR=/tmp/pancake-test python3 main.py
cat /tmp/pancake-test/entry.txt
```

No network access or third-party dependencies are required — just Python 3.

---

Entered on [make.fun](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=make.fun&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08).
