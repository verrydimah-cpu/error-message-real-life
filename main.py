import os

ENTRY = (
    "Error 507 Insufficient Storage: Brain cannot save why you entered "
    "the kitchen, but one embarrassing moment from 2014 is backed up "
    "for 3am replays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
