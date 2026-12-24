"""Funniest one-line excuse for being late to work."""
import os

TEXT = (
    "Sorry I'm late: my houseplant staged an intervention about my screen "
    "time, and walking out mid-speech felt rude."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
