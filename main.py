"""One-line excuse for eating the last Christmas cookie.

Writes the entry to /output/entry.txt and prints it.
"""

from pathlib import Path

ENTRY = (
    "I didn't eat the last cookie — I rescued it from going stale, "
    "and the crumbs are just its thank-you note."
)

MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Family-friendly, no brands, no links — just crumbs and gratitude.
    print(text)


if __name__ == "__main__":
    main()
