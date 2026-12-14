"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

make.fun entry: writes one funny line, in the alarm clock's own voice,
to /output/entry.txt.
"""

import os

EXCUSE = (
    "I rang at 7:00; you hit snooze in your sleep, folded me into "
    "your dream as a fire truck, and slept on through the ambience."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace,
    # and a single line (no internal newlines).
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
