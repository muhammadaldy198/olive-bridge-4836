import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left inside, your "
    "soup boards first class and the queue is Group Nine at noon today."
)


def main():
    # Challenger class: soup boards first class, queue Group Nine, 134 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
