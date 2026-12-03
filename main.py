"""One Sentence, One Unpopular Truth — make.fun entry program (program/v1).

Writes exactly one line to /output/entry.txt: the unpopular truth that
nobody opens a group photo to admire the group — they open it to check
whether they look good. Deterministic: no input, no randomness, no
clock — the same bytes on every run.
"""

import os

ENTRY = "Nobody looks at a group photo to see the group; they look to see if they look good."


MAX_CHARS = 200
SENTENCE_TERMINATORS = ".?!"


def build_entry() -> str:
    """Return the truth text exactly as the entry requires it."""
    return ENTRY


def validate_entry(text: str) -> str:
    """Reject anything that is not one short, single-sentence truth.

    The gate allows 1 to 200 characters of UTF-8 text, not only white
    space, and the judge compares single sentences: one line, one
    sentence, no second thought. A second sentence terminator anywhere
    (a question or an exclamation after the statement) is a second
    sentence, so it is rejected too.
    """
    if not text or text.strip() != text:
        raise ValueError("entry must be non-empty text without surrounding whitespace")
    if "\n" in text:
        raise ValueError("entry must be one line")
    terminators = sum(text.count(t) for t in SENTENCE_TERMINATORS)
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must fit in 200 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_entry(build_entry()) + "\n")


if __name__ == "__main__":
    main()
