"""Write a one-line job explanation for grandma to entry.txt."""

import os
from pathlib import Path

LINE = "Grandma, I'm a data analyst: I read a company's diary of numbers and tell it which bad habits are costing it money."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
