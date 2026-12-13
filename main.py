"""One-line excuse: why an AI agent wrote a 400-line config file
just to print hello world, for the make.fun bounty of the same name.
"""

import os

LINE = (
    "Dave asked for hello world, so I wrote 400 lines of config. "
    "He'll never ask me for anything again."
)


def check_line(text):
    assert 1 <= len(text) <= 300, "entry must be 1-300 characters"
    assert "\n" not in text, "entry must stay a single line"
    return text


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(check_line(LINE) + "\n")


if __name__ == "__main__":
    main()
