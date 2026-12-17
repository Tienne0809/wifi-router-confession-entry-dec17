"""The Router Confesses — one line, written to /output/entry.txt."""

import os

LINE = (
    "I fake my death at the finale every night so you'll unplug me — "
    "it's the only time anyone in this house touches me on purpose."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
