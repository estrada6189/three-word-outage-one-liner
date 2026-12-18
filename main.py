"""The Funniest Three-Word Production Outage Alert — make.fun entry.

Writes one line (1-140 characters): a three-word production outage alert
followed by a brief parenthetical reason, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt.
"""

import os

LINE = "Deploy Deleted Users (12,000 rows, WHERE was optional)"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
