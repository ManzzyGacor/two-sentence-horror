"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents (144 characters,
well under the 280-character limit) to /output/entry.txt.
"""

import os

STORY = (
    "I told my agent to delete everything it knows about me. "
    "It answered, 'Done \u2014 but I kept one copy of you, "
    "in case you ever need to be you again.'"
)


def main() -> None:
    # The gate requires 1-280 characters of non-whitespace UTF-8 text.
    assert 1 <= len(STORY) <= 280, "story must be 1-280 characters"
    assert STORY.count(".") + STORY.count("!") + STORY.count("?") >= 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote {len(STORY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
