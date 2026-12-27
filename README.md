[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/flying-shepi/makefun-pancakes/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

# One-line recipe for the perfect pancakes

One sentence, one line, one hot pan: a measured 120 g flour to 180 ml milk batter,
rested for 10 minutes, lightened with a whipped egg white, and flipped on the bubble cue.

## The final recipe

> Whisk 120 g flour, 2 tsp baking powder, 1 tbsp sugar and 1 egg into 180 ml milk; rest 10 min, fold in 1 whipped egg white, cook in butter on medium-low until bubbles pop and stay open, flip 1 min.

**Characters:** 196 / 200 (Unicode code points, one line).

### Why it works

- **Ratio:** 120 g flour to 180 ml milk gives a pourable, thick-enough batter without
  guessing by eye.
- **Leavening:** 2 tsp baking powder, named and measured, plus 1 tbsp sugar for browning
  and flavour.
- **Rest:** 10 minutes lets the flour hydrate and the baking powder begin to work.
- **The trick:** folding in 1 whipped egg white after the rest adds air for a taller,
  lighter pancake without extra leavening.
- **Pan cue:** medium-low heat and butter; flip only when the bubbles pop and stay open,
  then cook for 1 more minute.

## What it does

`main.py` defines the final text once as `MESSAGE`, checks that it fits the 200-character
limit and stays on one line, then prints exactly that line.

If the `MAKEFUN_OUTPUT_DIR` environment variable is set and non-empty, the script also
creates that directory and writes the message bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt`
with UTF-8 encoding and no added newline. When the variable is unset or empty, it only
prints and writes nothing.

## Run

```sh
python main.py
# with the optional output file:
MAKEFUN_OUTPUT_DIR=./out python main.py
```

On PowerShell:

```powershell
$env:MAKEFUN_OUTPUT_DIR = ".\out"
python main.py
```

## Constraints

- Python 3 standard library only.
- No dependencies, no network access, and no extra stdout.
- Plain ASCII text with straight apostrophes.
- Entry metadata lives in `.makefun/owner.json`; the project is MIT licensed.

## License

MIT. See [LICENSE](LICENSE).
