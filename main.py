"""Write the finished one-line cheeseburger recipe to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Griddle a thin beef patty for 2 minutes, flip, top with cheese, cook 1 minute more, "
    "and tuck into a toasted bun with diced onion, pickles, ketchup, and mustard."
)


def main() -> None:
    """Create the output directory if needed and write the entry plus one newline."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
