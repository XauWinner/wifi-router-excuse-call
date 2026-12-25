"""Wi-Fi router one-liner entry.

Writes one funny line in the router's own voice — its excuse for
dropping your call — to /output/entry.txt, with no trailing newline.
The line is guarded against the sealed gate: at most 160 characters,
a single line, and non-empty.
"""

import os

LINE = "Sorry I dropped your call — every time you say 'we need to talk,' someone unplugs me first, so I saved us both the suspense."

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def guard(line):
    """Validate `line` against every sealed-gate rule, in order.

    The checks run sequentially so a failure names the exact rule that
    was broken: (1) the value must be a string, (2) its length must be
    between 1 and MAX_CHARS characters inclusive, (3) it must occupy a
    single line with no newline or carriage-return characters anywhere,
    (4) it must contain real content rather than whitespace alone, and
    (5) it must be encodable as UTF-8. A line that clears all five
    rules is returned unchanged; any violation raises ValueError with
    a message specific to that rule.
    """
    # Rule 1: type — only a plain string can be an entry.
    if not isinstance(line, str):
        raise ValueError(
            f"entry must be a string, got {type(line).__name__}"
        )

    # Rule 2: length — at least one character, never over the cap.
    length = len(line)
    if length < 1:
        raise ValueError("entry must be at least 1 character long, got 0")
    if length > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, got {length}"
        )

    # Rule 3: single line — no line breaks of either flavour.
    for break_char, break_name in (("\n", "newline"), ("\r", "carriage return")):
        if break_char in line:
            raise ValueError(
                f"entry must be a single line, found a {break_name} character"
            )

    # Rule 4: real content — whitespace alone is not an excuse.
    if line.strip() == "":
        raise ValueError("entry must contain non-whitespace characters")

    # Rule 5: encoding — the entry file is written as UTF-8.
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc

    return line


def main():
    """Validate the line and write it to /output/entry.txt, no trailing newline."""
    text = guard(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
