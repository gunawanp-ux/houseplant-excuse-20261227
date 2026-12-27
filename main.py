"""One sentence: a houseplant explains itself after the holiday."""

import os

ENTRY = (
    "While you were on holiday I survived three days on your neighbour's "
    "ice cubes, then she started telling me about her divorce in "
    "detail, and I simply chose peace."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
