"""One-line joke entry for the make.fun bounty
"The Robots Moved In: One-Line Joke Contest".

Writes a single fixed line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os

LINE = "My laundry robot paired my socks and sent the singles to the orphanage."

# The sealed gate wants one line of 1-240 characters; fail loudly
# here instead of shipping a bad entry.
assert "\n" not in LINE and 1 <= len(LINE) <= 240, "entry line out of bounds"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
