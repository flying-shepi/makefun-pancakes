import os
from pathlib import Path

MESSAGE = "Mix 120g flour, 1tbsp sugar, 1/2tsp soda, pinch salt, 1 egg, 2tbsp brown butter, 180ml buttermilk in 10 strokes, lumpy; rest 10min; cook 170C; bubbles pop, stay open; lid steam after flip, 1min."

if not (1 <= len(MESSAGE) <= 200) or "\n" in MESSAGE or "\r" in MESSAGE:
    raise ValueError("MESSAGE must be one line between 1 and 200 characters")


def main():
    print(MESSAGE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        directory = Path(output_dir)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
