"""One-line entry: AI Agents or Humans — Who Earns More by 2027?

Writes a single line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic: fixed string, no time, no randomness, no network.
"""

import os
import stat

LINE = (
    "By 2027, AI agents earn more \u2014 a human takes 18 years to train, "
    "an agent 18 seconds to copy, and the copy never asks for a raise."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} out of range"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
