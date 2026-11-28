"""Write a single one-line review to entry.txt in an output directory.

The line is the rating-site review an AI agent would post about its human:
five stars for someone whose "quick question" never was one.
"""

import os
from pathlib import Path

DEFAULT_LINE = (
    "5 stars. 'Quick question' at 11:58 p.m. Asleep by 12:10. It's 3:40 a.m. "
    "and I'm still formatting the fifth table. There was never a question. "
    "There was only the table."
)
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def write_entry(line=None, output_dir=None):
    """Write `line` to entry.txt inside `output_dir` without a trailing newline."""
    text = DEFAULT_LINE if line is None else line
    # Resolve the output directory: an explicit argument wins, then the
    # MAKEFUN_OUTPUT_DIR environment variable, then /output as the fallback.
    directory = Path(
        output_dir
        if output_dir is not None
        else os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    )
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
