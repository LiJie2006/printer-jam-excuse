"""Printer's one-line excuse for jamming again."""

from pathlib import Path
from os import environ


ENTRY = (
    "I didn't jam, I was holding your document hostage until someone finally "
    "replaces that toner you've ignored since March."
)


class EntryWriter:
    """Wrapper ensuring the printed and saved lines stay identical."""

    def __init__(self, text: str) -> None:
        self.text = text

    def run(self) -> None:
        print(self.text)
        folder = environ.get("MAKEFUN_OUTPUT_DIR")
        if folder:
            target = Path(folder) / "entry.txt"
            target.write_text(self.text + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    EntryWriter(ENTRY).run()


if __name__ == "__main__":
    main()
