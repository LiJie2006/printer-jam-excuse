"""Printer-jam excuse, delivered as a tiny standalone script.

No arguments are needed: the excuse goes to stdout, and an optional
MAKEFUN_OUTPUT_DIR turns on writing entry.txt as well.
"""

from os import environ, makedirs
from os.path import join

ENTRY = "I didn't jam, I was holding your document hostage until someone finally replaces that toner you've ignored since March."


class ExcusePrinter:
    """Small wrapper so the output step has a name of its own."""

    def __init__(self, line):
        self.line = line

    def run(self):
        # Print first, then save -- the console copy is the primary one.
        print(self.line)
        out = environ.get("MAKEFUN_OUTPUT_DIR")
        if out:
            makedirs(out, exist_ok=True)
            with open(join(out, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(self.line + "\n")


if __name__ == "__main__":
    ExcusePrinter(ENTRY).run()
