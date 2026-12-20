import os

LINE = (
    "Sorry, I can't come in: I put both legs in one trouser leg, "
    "fell into the laundry basket, and my fever has declared it "
    "my office for today."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
