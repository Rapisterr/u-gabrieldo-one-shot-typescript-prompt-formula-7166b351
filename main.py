"""One-Shot TypeScript Prompt Formula entry for make.fun.

Prints the prompt formula stored in entry.txt beside this file.
Print-only: no file writes, no working-directory reads. The grader
captures stdout as the entry text, which the gate checks is 1-1000
characters of non-whitespace UTF-8.
"""

from pathlib import Path


def main() -> None:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8"
    )
    assert 1 <= len(text.strip()) <= 1000, "formula outside the 1-1000 char gate"
    print(text, end="")


if __name__ == "__main__":
    main()
