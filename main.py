"""Cat's Out-of-Office entry: one line, at most 200 characters."""

import os
from pathlib import Path

ENTRY = (
    "Out of office until my human returns: I have knocked every urgent "
    "matter off the counter, and will ignore the rest from inside this box."
)


def main() -> None:
    """Write the entry line to the output directory the judge reads."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
