"""Entry for make.fun: What the Fridge Grumbles at 2 AM.

Writes one original line to /output/entry.txt: a complaint from the
refrigerator itself, cold and put upon, at two in the morning.
"""

import os

LINE = "It's 2 AM, and I'm still chilling a salad you bought to impress someone who never came over."


# Gate: entry.txt must be 1 to 139 characters of UTF-8 text.
MAX_CHARS = 139


def main():
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    if LINE.strip() == "":
        raise SystemExit("line is only whitespace")
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
