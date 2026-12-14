"""Write the one-line late excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I got stuck behind a man teaching his toddler to parallel park."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
