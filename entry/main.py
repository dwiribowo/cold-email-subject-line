import os

ENTRY = (
    "Formula: [specific trigger] + [measurable promise] + [yes/no question]. "
    "E.g. 'Saw Acme hiring 3 SDRs — want the script that booked 41 demos last quarter?' "
    "Short, lowercase, no fake 'Re:' or hype: curiosity from relevance, not tricks, "
    "and a question anyone can answer in one word."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
