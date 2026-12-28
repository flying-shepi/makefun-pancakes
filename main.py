import os
from pathlib import Path

MESSAGE = "Mix 1 cup each flour and buttermilk, ½ tsp baking soda and 1 egg; rest 10 min; griddle ¼-cup rounds at 175°C; when bubbles leave holes, dust each with ½ tsp sugar, then flip for 1 min to caramelize."


def main() -> None:
    if not (1 <= len(MESSAGE) <= 200) or "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must be a single line of 1 to 200 characters")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target_dir = Path(output_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
