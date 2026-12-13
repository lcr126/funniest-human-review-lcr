import os

# One-line product review of being a human: a disappointed customer's
# verdict on a product shipped with no manual and no returns.
REVIEW = (
    "Arrived with no manual, leaks at both ends, and the warranty "
    "expired the day I learned to read \u2014 one star."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
