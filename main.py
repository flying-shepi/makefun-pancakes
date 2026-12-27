"""make.fun pancakes contest entry: one concrete, cookable recipe in a single line."""

import os

MAX_CHARS = 200

# Final: measured batter, named leavening, rest, whipped-white fold, heat and bubble cue.
MESSAGE = (
    "Whisk 120 g flour, 2 tsp baking powder, 1 tbsp sugar and 1 egg into 180 ml milk; "
    "rest 10 min, fold in 1 whipped egg white, cook in butter on medium-low until "
    "bubbles pop and stay open, flip 1 min."
)


def main():
    length = len(MESSAGE)
    if length > MAX_CHARS:
        raise ValueError(f"MESSAGE is {length} characters; limit is {MAX_CHARS}")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must stay on one line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(MESSAGE)


if __name__ == "__main__":
    main()
