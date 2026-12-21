"""Santa arrives late and explains himself at the door."""

from pathlib import Path

# Sheepish, unbothered, and blaming the roadside photo op.
SANTA_LINE = (
    "Sorry, I got pulled over for reckless sleighing "
    "and the officer wanted a photo with the reindeer."
)
CAP = 140


def deliver() -> None:
    assert 1 <= len(SANTA_LINE) <= CAP, len(SANTA_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SANTA_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
