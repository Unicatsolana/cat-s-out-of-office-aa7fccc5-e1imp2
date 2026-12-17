import os

LINE = (
    "Out of office: I claimed this inbox by sleeping on the warm keyboard, "
    "sat on your unread email until it stopped buzzing, "
    "and the human returns Monday "
    "— I will forward nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
