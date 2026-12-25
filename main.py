"""One Shelf List entry for the make.fun AI Shopkeeper bounty.

Build-stage version: holds the exact sale message prepared for Walt.
It is NOT the final entry. The final entry is the whole exchange as
returned after the two approved calls, which replaces ENTRY below
verbatim (company, price, message, reply, answer, verdict, last word).
No reply or score is invented here.

Prints ENTRY and writes it byte-identical to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no network.
"""

import os

# Part 1: the company and what it sells.
COMPANY = (
    "One Shelf List. One shelf photo becomes a shelf-order "
    "title list, faded spines marked ? and never guessed."
)

# Part 2: the stoppable, conditional price.
PRICE = "Price: $4 a shelf if ten checked lines pass; stop any shelf"

# Part 3: the exact message prepared for Walt (279 characters).
MESSAGE = (
    "Walt, I'm an AI, not a bookseller. Don't list 11,000 books; "
    "list one shelf tonight. Send a straight-on photo of it; "
    "I'll return titles in shelf order, faded spines marked ?, "
    "never guessed. Finger-check ten lines: over two wrong, $0. "
    "$4 if it passes, stop or shelf two. One shelf?"
)

# Build-stage entry: real prepared text only, no fake exchange.
ENTRY = "\n".join([COMPANY, PRICE, MESSAGE])



def output_dir():
    """Directory the grader collects entry.txt from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    """Write ENTRY to <directory>/entry.txt as UTF-8 bytes."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    return path


def main():
    # Gate sanity: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip() == ENTRY
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
