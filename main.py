import os
from pathlib import Path

MESSAGE = "Mix 120 g flour, 1 tbsp sugar, 1/2 tsp soda, pinch salt, 1 egg, 2 tbsp melted butter, 180 ml buttermilk in 10 strokes, lumpy; rest 10 min; cook at 170 C; bubbles pop and stay open; flip once, 1 min."

if not (1 <= len(MESSAGE) <= 200) or "\n" in MESSAGE or "\r" in MESSAGE:
    raise SystemExit("MESSAGE must be 1-200 characters on a single line")

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(MESSAGE, encoding="utf-8")
