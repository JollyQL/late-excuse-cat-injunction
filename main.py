"""Write the funniest excuse for being late to /output/entry.txt.

Gate: exactly one line, at most 120 characters. The judge compares
excuses in pairs and keeps the funnier, more human, more original one.
"""

import os

LINE = "I left on time; my cat filed an injunction by sitting on both my shoes."


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
