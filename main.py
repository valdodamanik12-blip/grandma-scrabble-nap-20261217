import os

ENTRY = "Honey, I beat Grandpa at Scrabble with 'nap': he challenged it, fell asleep, and proved my point. Love, Grandma"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
