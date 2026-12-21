"""AI Stocks or Bitcoin: One Line, One Year Out - Sirius entry.

Writes the single judged line to /output/entry.txt.
Standard library only, no network, deterministic.
"""

from pathlib import Path

LINE = (
    "AI stocks win the year; Bitcoin stays as the receipt "
    "I blame if they don't."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
    # Exact bytes, no trailing newline: 75 chars, gate allows 180.
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
