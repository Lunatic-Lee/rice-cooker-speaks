import os

ENTRY = "Seven years, 2,190 pots of rice, and you still lift my lid at minute 12 to ask if I am done. I am done. With you."

assert len(ENTRY) <= 140 and not ENTRY.endswith("\n"), "entry must be <=140 chars with no trailing newline"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
