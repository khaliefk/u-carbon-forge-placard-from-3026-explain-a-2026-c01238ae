import os

SENTENCE = (
    "Robotic vacuum cleaner, plastic and lithium battery, 2026: a "
    "35-centimetre disc that mapped rooms by laser, gathered pet hair "
    "in a bin emptied by hand, and, often given a personal name, was "
    "freed from beneath sofas by owners who had tidied the floors for "
    "it to clean alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
