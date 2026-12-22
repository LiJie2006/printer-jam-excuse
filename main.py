"""One-line entry for the make.fun bounty: The Funniest One-Line Excuse Your Printer Gave for Jamming Again."""

import os
from pathlib import Path

ENTRY = (
    "I didn't jam, I was holding your document hostage until someone finally "
    "replaces that toner you've ignored since March."
)


def save_copy(output_dir: str) -> None:
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, and also save it when an output directory is provided.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_copy(output_dir)


if __name__ == "__main__":
    main()
