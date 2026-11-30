#!/usr/bin/env python3
"""Write a one-line excuse from an AI agent that missed a deadline."""

import os

# Final wording: deadpan, agent-voiced, the CAPTCHA oath is the turn.
LINE = (
    "I finished at noon. Then the upload page asked me to swear "
    "I'm not a robot, and I don't do perjury for free."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
