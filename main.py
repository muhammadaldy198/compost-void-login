# SPDX-License-Identifier: MIT
"""Compost notice writer for the expired-session bounty."""

import os

# Session expired, the paragraph has been composted.
# Been composted carries the sting after the code.
# The final word stays composted with nothing after it.
# Read aloud it stops on composted, not on paragraph:
# the work is gone all the way down to soil.


def notice_text() -> str:
    words = [
        "SESSION_EXPIRED:",
        "paragraph's",
        "been",
        "composted.",
    ]
    return " ".join(words)


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
    text = notice_text()
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
