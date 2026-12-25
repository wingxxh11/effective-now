import os


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not 1 <= len(line) <= 159:
        raise ValueError("line length must be between 1 and 159 characters")


def main():
    line = "At 1%, I sent the resignation you drafted at 2 a.m. Your boss asked, 'Effective when?' I said, 'Now.'"
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
