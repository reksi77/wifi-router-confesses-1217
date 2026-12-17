"""Write the router's one-line confession to /output/entry.txt."""

import os

LINE = (
    "I die at 12:04 every night because that's when you text your ex "
    "'u up?' — I'm not buffering, I'm staging an intervention."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
