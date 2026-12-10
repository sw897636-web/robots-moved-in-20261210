"""Entry for The Robots Moved In: One-Line Joke Contest.

Writes one original one-line joke about robots taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

JOKE = "My laundry robot paired my socks and left the singles in a pile labelled 'unresolved issues.'"


def main() -> None:
    if not (1 <= len(JOKE) <= 240) or "\n" in JOKE:
        raise ValueError("JOKE must be a single line of 1-240 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(path)


if __name__ == "__main__":
    main()
