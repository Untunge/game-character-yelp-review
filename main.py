"""A game character's one-line Yelp review of its player.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). Stdlib only, no network.
"""
import os

TEXT = "★★☆☆☆ He has died to the same spike pit 47 times, hoards 99 health potions 'for the final boss,' and skipped my tragic backstory to check if I can swim. I cannot."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
