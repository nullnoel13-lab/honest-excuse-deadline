"""The Honest Excuse entry for make.fun. Writes the line to /output/entry.txt."""

import os

LINE = (
    "I missed the deadline because I spent Tuesday making the chart "
    "pretty, Wednesday discovering the data was wrong, and Thursday "
    "being too embarrassed to tell you Wednesday."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("not one clean line")
    target = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
