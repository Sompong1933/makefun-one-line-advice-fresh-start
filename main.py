"""One-line advice for a fresh start — make.fun entry.

Writes a single sentence of advice for someone starting over to
/output/entry.txt (1-120 characters, UTF-8).
"""

import os

LINE = (
    "Start over the way you repot a plant: keep the roots, "
    "change the soil, and water it like you believe it will grow."
)


def main() -> None:
    # The gate counts every character in entry.txt (1-120), so write
    # exactly the line and nothing else — no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
