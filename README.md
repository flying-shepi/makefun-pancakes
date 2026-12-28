[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

# One-line pancake recipe

> Mix 120 g flour, 1 tbsp sugar, 1/2 tsp soda, pinch salt, 1 egg, 2 tbsp melted butter, 180 ml buttermilk in 10 strokes, lumpy; rest 10 min; cook at 170 C; bubbles pop and stay open; flip once, 1 min.
>
> 198/200 characters

## What it does

`main.py` validates that the one-line recipe is between 1 and 200 characters with no newline, prints it, and—when `MAKEFUN_OUTPUT_DIR` is set and non-empty—writes the recipe without an added trailing newline to `entry.txt` inside that directory.

## Why the line works

The compact ratios balance flour, liquid, egg, butter, sugar, and leavening for a tender pancake. Mixing in just 10 strokes keeps gluten low, the 10-minute rest hydrates the flour and activates the soda, and the 170 C pan with open bubbles signals the right time for a single flip.

## How to run

```sh
python3 main.py
```
