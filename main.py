import os

LINE = (
    "All night I held your crooked star, forty blinking lights and "
    "Grandma's glass angel while the cat climbed my lowest branch "
    "\u2014 happy Christmas morning; apparently I'm supporting the whole family."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
