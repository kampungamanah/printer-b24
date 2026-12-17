"""The Printer's Defence — one line, in the printer's own voice."""

import os

LINE = (
    "In my defence, I jammed five minutes before your deadline "
    "because you promised 'just one page,' sent 47, "
    "and I stopped at 31 to save us both."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts only 1-200 characters of
    # non-whitespace UTF-8 text, so fail loudly here rather than
    # silently shipping a line that could never be judged.
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
