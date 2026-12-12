"""Write a one-line Yelp-style review from a pack of instant noodles."""

from pathlib import Path

REVIEW = (
    "★★☆☆☆ I'm the third packet this week, boiled at 2:07am in "
    "yesterday's unwashed mug over a blank 9am assignment — not dinner, "
    "just your snooze button with seasoning."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
