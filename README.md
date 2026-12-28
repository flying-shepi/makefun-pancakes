[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

# One-line recipe for the perfect pancakes

> Mix 1 cup each flour and buttermilk, ½ tsp baking soda and 1 egg; rest 10 min; griddle ¼-cup rounds at 175°C; when bubbles leave holes, dust each with ½ tsp sugar, then flip for 1 min to caramelize. (198/200)

## What it does

`main.py` validates and prints the one-line pancake recipe above. When `MAKEFUN_OUTPUT_DIR` is set and non-empty, it creates that directory and writes the same text to `entry.txt` as UTF-8 with no added newline.

## How to run

```sh
python3 main.py
```

To also write `entry.txt`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pancakes-r4-out python3 main.py
```

## Why the line works

Each clause earns its place: buttermilk and baking soda provide acid and lift, the 10-minute rest hydrates the flour for tenderness, 175°C gives even browning, surface bubbles signal the flip, and the final sugar dusting caramelizes during the last minute for crisp edges and deeper flavor.
