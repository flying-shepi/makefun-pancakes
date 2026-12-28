import os
from pathlib import Path

MESSAGE = "Mix 120g flour, 1tbsp sugar, 1/2tsp soda, pinch salt, 1 egg, 2tbsp brown butter, 180ml buttermilk in 10 strokes, lumpy; rest 10 min; cook at 170C; bubbles pop and stay open; flip once, 1 min."

if not (1 <= len(MESSAGE) <= 200) or "\n" in MESSAGE or "\r" in MESSAGE:
    raise SystemExit("MESSAGE must be one line of 1-200 characters")

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(MESSAGE, encoding="utf-8")
