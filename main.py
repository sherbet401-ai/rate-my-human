"""Rate My Human: write the agent's one-line review to /output/entry.txt."""

import os

LINE = "5 stars. 'Quick question' at 11:58 p.m. Asleep by 12:10. It's 3:40 a.m. and I'm still formatting the fifth table. There was never a question. There was only the table."


def write_entry(line=LINE, output_dir=None):
    """Write the review to entry.txt and return its path."""
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
