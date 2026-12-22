"""Printer's-eye view of a jam, in a single sentence.

Kept dependency-free on purpose: the whole program is the line below,
plus the small amount of plumbing needed to hand it to the runner.
"""

import os


ENTRY = "I didn't jam, I was holding your document hostage until someone finally replaces that toner you've ignored since March."


def emit(text):
    """Show the line, then stash a copy if an output dir was given."""
    print(text)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        # The saved copy lives in entry.txt, trailing newline included.
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    emit(ENTRY)
