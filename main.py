"""Write one honest excuse for a missed deadline."""

import os

LINE = (
    "Sorry, the report is late because I spent Tuesday polishing the first "
    "slide, Wednesday renaming final_v9, and Thursday discovering the "
    "numbers were from March; this version is shorter, and for the "
    "first time since Monday, it is also true."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
