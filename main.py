"""Write one text message from an empty desk mug at 3 PM.

The grader runs this program and reads /output/entry.txt (the output
directory is named by MAKEFUN_OUTPUT_DIR when set). The text must be
UTF-8, 1 to 160 characters, and not only whitespace.
"""

import os

TEXT = (
    "your mug, 3pm, empty. I survived a 1,200-degree kiln to hold "
    "coffee, not air. refill me before I glaze over completely."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise ValueError("text must be 1 to 160 characters, not only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
