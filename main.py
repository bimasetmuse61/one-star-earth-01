"""One-Star Earth: An Alien's Verdict.

Writes a one-star review of planet Earth from the perspective of a
disappointed alien tourist to /output/entry.txt: at most two sentences,
closing on a verdict a real review site would publish.

Standard library only, fully deterministic, no network, no input,
no randomness: the review is a fixed string.
"""

import os

# The review. The complaint comes from a visitor's fresh eyes: humans
# queue for hours to stare at a glowing rectangle, then complain about
# the wifi on a planet with spaceships. Deadpan throughout, one vivid
# grievance, and the second sentence closes with the verdict a review
# site would publish. No exclamation marks, no stacked insults: the
# understatement is the joke.
LINE = (
    "One star: the locals queue for hours to stare at a glowing rectangle, "
    "then complain the wifi on their spaceship-grade planet is slow. "
    "Would not orbit again."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 250


def validate(line: str) -> None:
    """Check the review against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, must be 1-{MAX_CHARS}")
    if line.count(".") > 2 or "!" in line or "?" in line:
        raise ValueError("review must be at most two sentences")
    if line.strip() != line or "\n" in line:
        raise ValueError("review must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the review and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
