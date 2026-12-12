# SPDX-License-Identifier: MIT
"""Self-check for the compost notice."""

from main import notice_text


def main() -> None:
    text = notice_text()
    assert text == "SESSION_EXPIRED: paragraph's been composted."
    assert 1 <= len(text) <= 46
    assert "\n" not in text
    assert text.endswith("composted.")
    print("compost checks passed:", text)


if __name__ == "__main__":
    main()
